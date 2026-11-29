from dataclasses import FrozenInstanceError, replace
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal, localcontext

from django.test import SimpleTestCase, TestCase

from cafeflow.price_alerts import (
    PriceThresholdRule,
    ThresholdStatus,
    evaluate_price_threshold,
    evaluate_price_threshold_by_id,
)
from market.models import CollectionRun, PriceObservation, PriceSeries, RawDocument, Source


AT = datetime(2026, 11, 26, 17, tzinfo=UTC)
DAY = date(2026, 11, 27)  # Midnight at the start of this day in Vietnam.
PRICE = Decimal("140.2700")
RULE = PriceThresholdRule("robustas-alert", 5, PRICE, "gte", "USD", "usd_cent_per_lb", "indicator", "v2")


class PriceThresholdTests(SimpleTestCase):
    def setUp(self):
        source = Source(pk=1, code="ico", name="ICO")
        raw = RawDocument(pk=11, source=source, content_hash="b" * 64)
        run = CollectionRun(
            pk=7, source=source, source_url="https://example.org/ico", raw_document=raw,
            status=CollectionRun.Status.SUCCEEDED, collected_at=AT,
        )
        series = PriceSeries(
            pk=5, source=source, code="robustas", commodity="coffee", market="global",
            currency="USD", unit="usd_cent_per_lb", price_type="indicator",
        )
        self.price = PriceObservation(pk=205, series=series, run=run, effective_date=DAY, revision=2, value=PRICE)

    def test_supported_operators_and_equality_boundary(self):
        for threshold, expected in (
            ("140.2699", (True, True, False, False)),
            ("140.2700", (False, True, False, True)),
            ("140.2701", (False, False, True, True)),
        ):
            for operator, matches in zip(("gt", "gte", "lt", "lte"), expected):
                with self.subTest(threshold=threshold, operator=operator):
                    rule = replace(RULE, threshold=Decimal(threshold), operator=operator)
                    result = evaluate_price_threshold(rule, self.price, evaluated_at=AT)
                    self.assertEqual(result.status, ThresholdStatus.MET if matches else ThresholdStatus.NOT_MET)

    def test_decimal_comparison_and_signed_delta_ignore_ambient_precision(self):
        rule = replace(RULE, threshold=Decimal("140.26999999"), operator="gt")
        with localcontext() as context:
            context.prec = 2
            result = evaluate_price_threshold(rule, self.price, evaluated_at=AT)
        self.assertEqual(result.status, ThresholdStatus.MET)
        self.assertEqual(result.delta, Decimal("0.00000001"))
        result = evaluate_price_threshold(replace(RULE, threshold=Decimal("145")), self.price, evaluated_at=AT)
        self.assertEqual(result.delta, Decimal("-4.7300"))

    def test_invalid_rules_have_structured_reasons(self):
        for args, reason in (
            ({"operator": "=="}, "unsupported_operator"),
            ({"rule_id": ""}, "invalid_rule"),
            ({"series_id": True}, "invalid_rule"),
            ({"currency": "VND"}, "unsupported_currency"),
            ({"unit": "unknown"}, "unsupported_unit"),
            ({"price_type": "futures_republished"}, "unsupported_price_type"),
        ):
            with self.subTest(args=args):
                result = evaluate_price_threshold(replace(RULE, **args), self.price, evaluated_at=AT)
                self.assertEqual((result.status, result.reason_code), (ThresholdStatus.UNAVAILABLE, reason))

    def test_invalid_values_for_price_and_threshold(self):
        for value in (Decimal("0"), Decimal("-1"), Decimal("NaN"), Decimal("Infinity"), 2.0, "140"):
            with self.subTest(value=value):
                self.price.value = PRICE
                result = evaluate_price_threshold(replace(RULE, threshold=value), self.price, evaluated_at=AT)
                self.assertEqual(result.reason_code, "invalid_threshold")
                self.price.value = value
                result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT)
                self.assertEqual(result.reason_code, "invalid_observation")

    def test_rejects_series_and_metadata_mismatches_without_conversion(self):
        for rule, reason in (
            (replace(RULE, series_id=6), "series_mismatch"),
            (replace(RULE, currency="VND", unit="vnd_per_kg", price_type="domestic"), "currency_mismatch"),
            (replace(RULE, unit="usd_per_tonne", price_type="futures_republished"), "unit_mismatch"),
        ):
            with self.subTest(reason=reason):
                result = evaluate_price_threshold(rule, self.price, evaluated_at=AT)
                self.assertEqual(result.reason_code, reason)
        self.price.series.price_type = "futures_republished"
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT)
        self.assertEqual(result.reason_code, "price_type_mismatch")

    def test_giacaphe_native_units_follow_series_category(self):
        cases = (
            ("VND", "vnd_per_kg", "domestic", ""),
            ("USD", "usd_per_tonne", "futures_republished", "contract-1"),
            ("USD", "usd_cent_per_lb_futures", "futures_republished", "contract-2"),
        )
        self.price.series.source.code = "giacaphe"
        for currency, unit, kind, contract in cases:
            with self.subTest(unit=unit):
                series = self.price.series
                series.currency, series.unit, series.price_type, series.contract_code = currency, unit, kind, contract
                rule = replace(RULE, currency=currency, unit=unit, price_type=kind)
                result = evaluate_price_threshold(rule, self.price, evaluated_at=AT)
                self.assertEqual(result.status, ThresholdStatus.MET)
                self.assertEqual(result.evidence.contract_code, contract)
                self.assertEqual(result.evidence.unit, unit)

    def test_missing_and_superseded_are_distinct_from_not_met(self):
        missing = evaluate_price_threshold(RULE, None, evaluated_at=AT)
        self.assertEqual((missing.status, missing.reason_code), (ThresholdStatus.UNAVAILABLE, "observation_not_found"))
        self.price.is_current = False
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT)
        self.assertEqual(result.reason_code, "observation_not_current")
        self.assertEqual(result.observation_id, 205)
        self.assertIsNone(result.evidence)

    def test_collection_run_must_succeed_and_match_source(self):
        self.price.run.status = CollectionRun.Status.FAILED
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT)
        self.assertEqual(result.reason_code, "invalid_collection_run")
        self.price.run.status = CollectionRun.Status.SUCCEEDED
        self.price.run.source_id = 30
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT)
        self.assertEqual(result.reason_code, "invalid_collection_run")

    def test_evaluation_requires_aware_time_and_rejects_future_price_or_collection(self):
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT.replace(tzinfo=None))
        self.assertEqual(result.reason_code, "invalid_evaluation_time")
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT - timedelta(seconds=1))
        self.assertEqual(result.reason_code, "future_observation")
        self.assertEqual(evaluate_price_threshold(RULE, self.price, evaluated_at=AT).status, ThresholdStatus.MET)
        self.price.run.collected_at = AT + timedelta(seconds=1)
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT)
        self.assertEqual(result.reason_code, "future_observation")

    def test_evidence_snapshots_trace_without_mutating_inputs(self):
        result = evaluate_price_threshold(RULE, self.price, evaluated_at=AT)
        self.assertEqual((result.alert_type, result.rule.rule_version), ("market_price_threshold", "v2"))
        self.assertEqual((result.reason_code, result.evaluated_at), ("condition_met", AT))
        self.assertEqual((result.evidence.observation_id, result.evidence.revision), (205, 2))
        self.assertEqual((result.evidence.price, result.evidence.effective_date), (PRICE, DAY))
        self.assertEqual((result.evidence.source_code, result.evidence.source_name), ("ico", "ICO"))
        self.assertEqual((result.evidence.source_url, result.evidence.collected_at), ("https://example.org/ico", AT))
        self.assertEqual((result.evidence.run_id, result.evidence.raw_document_id), (7, 11))
        self.assertEqual(result.evidence.content_hash, "b" * 64)
        self.assertEqual((self.price.value, RULE.threshold), (PRICE, PRICE))
        with self.assertRaises(FrozenInstanceError):
            result.evidence.price = Decimal("1")


class PriceThresholdLookupTests(TestCase):
    def test_lookup_reads_one_observation_with_optional_trace_and_performs_no_writes(self):
        source = Source.objects.create(code="ico", name="ICO")
        series = PriceSeries.objects.create(
            source=source, code="robustas", currency="USD", unit="usd_cent_per_lb", price_type="indicator",
        )
        run = CollectionRun.objects.create(source=source, status=CollectionRun.Status.SUCCEEDED)
        price = PriceObservation.objects.create(series=series, run=run, value=PRICE, effective_date=DAY)
        rule = replace(RULE, series_id=series.pk)
        with self.assertNumQueries(1):
            result = evaluate_price_threshold_by_id(rule, price.pk, evaluated_at=AT)
        self.assertEqual(result.status, ThresholdStatus.MET)
        self.assertEqual(result.evidence.run_id, run.pk)
        self.assertIsNone(result.evidence.raw_document_id)
        self.assertIsNone(result.evidence.collected_at)
        price.refresh_from_db()
        self.assertEqual((price.value, price.revision, price.is_current), (PRICE, 1, True))

    def test_lookup_distinguishes_missing_and_invalid_ids(self):
        with self.assertNumQueries(1):
            missing = evaluate_price_threshold_by_id(RULE, 205, evaluated_at=AT)
        self.assertEqual((missing.reason_code, missing.observation_id), ("observation_not_found", 205))
        with self.assertNumQueries(0):
            invalid = evaluate_price_threshold_by_id(RULE, -1, evaluated_at=AT)
            omitted = evaluate_price_threshold_by_id(RULE, None, evaluated_at=AT)
        self.assertEqual(invalid.reason_code, "invalid_observation_id")
        self.assertEqual(omitted.reason_code, "observation_not_found")
