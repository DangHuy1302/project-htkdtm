"""Evaluate a single price against a threshold without creating an alert."""

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Context, Decimal, DecimalException, ROUND_HALF_EVEN
from enum import StrEnum
from operator import ge, gt, le, lt
from zoneinfo import ZoneInfo

from django.utils import timezone

from cafeflow.price_conversion import PriceConversionError, validate_price_metadata
from market.models import CollectionRun, PriceObservation


_OPERATORS = {"gt": gt, "gte": ge, "lt": lt, "lte": le}
_VIETNAM = ZoneInfo("Asia/Ho_Chi_Minh")
_MAX_BIGINT = 2**63 - 1


class ThresholdStatus(StrEnum):
    MET = "met"
    NOT_MET = "not_met"
    UNAVAILABLE = "unavailable"


@dataclass(frozen=True)
class PriceThresholdRule:
    rule_id: str
    series_id: int
    threshold: Decimal
    operator: str
    currency: str
    unit: str
    price_type: str
    rule_version: str | None = None


@dataclass(frozen=True)
class PriceThresholdEvidence:
    observation_id: int
    revision: int
    series_id: int
    series_code: str
    commodity: str
    market: str
    contract_code: str
    currency: str
    unit: str
    price_type: str
    price: Decimal
    effective_date: date
    source_code: str
    source_name: str
    source_url: str
    collected_at: datetime | None
    run_id: int
    raw_document_id: int | None
    content_hash: str | None


@dataclass(frozen=True)
class PriceThresholdResult:
    rule: PriceThresholdRule
    evaluated_at: datetime
    status: ThresholdStatus
    reason_code: str
    observation_id: int | None = None
    evidence: PriceThresholdEvidence | None = None
    delta: Decimal | None = None
    alert_type: str = "market_price_threshold"


def _is_positive_decimal(value):
    return isinstance(value, Decimal) and value.is_finite() and value > 0


def _is_id(value):
    return type(value) is int and 0 < value <= _MAX_BIGINT


def evaluate_price_threshold(
    rule: PriceThresholdRule, observation: PriceObservation | None, *, evaluated_at: datetime,
) -> PriceThresholdResult:
    """Evaluate an already selected observation; no writes or observation fallback."""
    observation_id = observation.pk if observation is not None else None

    def unavailable(reason):
        return PriceThresholdResult(rule, evaluated_at, ThresholdStatus.UNAVAILABLE, reason, observation_id)

    if not isinstance(evaluated_at, datetime) or timezone.is_naive(evaluated_at):
        return unavailable("invalid_evaluation_time")
    if not isinstance(rule.rule_id, str) or not rule.rule_id.strip() or not _is_id(rule.series_id):
        return unavailable("invalid_rule")
    if not isinstance(rule.operator, str) or rule.operator not in _OPERATORS:
        return unavailable("unsupported_operator")
    if not _is_positive_decimal(rule.threshold):
        return unavailable("invalid_threshold")
    try:
        validate_price_metadata(currency=rule.currency, unit=rule.unit, price_type=rule.price_type)
        evaluation_date = evaluated_at.astimezone(_VIETNAM).date()
    except PriceConversionError as error:
        return unavailable(error.code)
    except (ValueError, OverflowError):
        return unavailable("invalid_evaluation_time")

    if observation is None:
        return unavailable("observation_not_found")
    if not _is_id(observation_id) or not _is_positive_decimal(observation.value):
        return unavailable("invalid_observation")
    if not observation.is_current:
        return unavailable("observation_not_current")
    if observation.series_id != rule.series_id:
        return unavailable("series_mismatch")

    series = observation.series
    if series.currency != rule.currency:
        return unavailable("currency_mismatch")
    if series.unit != rule.unit:
        return unavailable("unit_mismatch")
    if series.price_type != rule.price_type:
        return unavailable("price_type_mismatch")

    run = observation.run
    if run.status != CollectionRun.Status.SUCCEEDED or run.source_id != series.source_id:
        return unavailable("invalid_collection_run")
    if observation.effective_date > evaluation_date or (run.collected_at and run.collected_at > evaluated_at):
        return unavailable("future_observation")

    price = observation.value
    matched = _OPERATORS[rule.operator](price, rule.threshold)
    try:
        delta = Context(prec=34, rounding=ROUND_HALF_EVEN).subtract(price, rule.threshold)
    except DecimalException:
        # A threshold can be compared even when its distance exceeds the Decimal context.
        delta = None
    raw = run.raw_document
    evidence = PriceThresholdEvidence(
        observation_id=observation_id, revision=observation.revision, series_id=series.pk,
        series_code=series.code, commodity=series.commodity, market=series.market, contract_code=series.contract_code,
        currency=series.currency, unit=series.unit, price_type=series.price_type,
        price=price, effective_date=observation.effective_date,
        source_code=series.source.code, source_name=series.source.name, source_url=run.source_url,
        collected_at=run.collected_at, run_id=run.pk, raw_document_id=run.raw_document_id,
        content_hash=raw.content_hash if raw is not None else None,
    )
    return PriceThresholdResult(
        rule, evaluated_at, ThresholdStatus.MET if matched else ThresholdStatus.NOT_MET,
        "condition_met" if matched else "condition_not_met", observation_id, evidence, delta,
    )


def evaluate_price_threshold_by_id(
    rule: PriceThresholdRule, observation_id: int | None, *, evaluated_at: datetime,
) -> PriceThresholdResult:
    """Load a specific database observation without fetching the raw payload."""
    if observation_id is not None and not _is_id(observation_id):
        return PriceThresholdResult(rule, evaluated_at, ThresholdStatus.UNAVAILABLE, "invalid_observation_id")
    if observation_id is None:
        return evaluate_price_threshold(rule, None, evaluated_at=evaluated_at)
    observation = (
        PriceObservation.objects.select_related("series__source", "run__raw_document")
        .defer("run__raw_document__payload", "run__error")
        .filter(pk=observation_id).first()
    )
    if observation is None:
        result = evaluate_price_threshold(rule, None, evaluated_at=evaluated_at)
        return PriceThresholdResult(rule, evaluated_at, result.status, result.reason_code, observation_id)
    return evaluate_price_threshold(rule, observation, evaluated_at=evaluated_at)
