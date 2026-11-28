from decimal import Decimal, ROUND_HALF_UP

from django.db.models import Count, F, Min, Window
from django.shortcuts import render
from django.utils import timezone

from cafeflow.price_history import HISTORY_LIMIT, HISTORY_RANGES, history_chart
from cafeflow.source_status import source_statuses
from market.models import PriceSeries
from market.views import current_prices


def _price_change(latest, previous):
    if not latest.is_finite() or not previous.is_finite() or latest <= 0 or previous <= 0:
        return None

    difference = latest - previous
    # SQL KPI-02 uses PostgreSQL numeric ROUND(..., 4), including away-from-zero ties.
    percentage = (difference / previous * 100).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    if difference > 0:
        direction = "increase"
    elif difference < 0:
        direction = "decrease"
    else:
        direction = "flat"
    return {"difference": difference, "percentage": percentage, "direction": direction}


def overview(request):
    selected_range = request.GET.get("range", "30")
    if selected_range not in HISTORY_RANGES:
        selected_range = "30"

    ico_query = (
        current_prices()
        .filter(
            series__source__code="ico",
            series__code="robustas",
            series__price_type=PriceSeries.PriceType.INDICATOR,
            value__gt=0,
            value__lt=Decimal("10000000000"),  # numeric(14,4) bounds also exclude PostgreSQL NaN.
        )
        .order_by("-effective_date", "-pk")
        .values(
            "value", "effective_date",
            unit=F("series__unit"),
            currency=F("series__currency"),
            contract_code=F("series__contract_code"),
            source_name=F("series__source__name"),
            source_url=F("run__source_url"),
            collected_at=F("run__collected_at"),
        )
    )
    if selected_range == "all":
        ico_query = ico_query.annotate(
            history_total=Window(Count("pk")), history_start=Window(Min("effective_date")),
        )
        limit = HISTORY_LIMIT
    else:
        # At most one current observation exists per series and day.
        limit = int(selected_range)
    ico_prices = list(ico_query[:limit])
    latest = ico_prices[0] if ico_prices else None
    previous = ico_prices[1] if len(ico_prices) > 1 else None
    reference = timezone.now()
    return render(request, "cafeflow/overview.html", {
        "ico_price": latest,
        "ico_previous_price": previous,
        "ico_change": _price_change(latest["value"], previous["value"]) if previous else None,
        "history_chart": history_chart(ico_prices, selected_range),
        "history_ranges": HISTORY_RANGES.items(),
        "history_range": selected_range,
        "source_statuses": source_statuses(latest, reference),
        "source_status_reference": reference,
    })
