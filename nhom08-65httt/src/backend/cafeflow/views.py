from decimal import Decimal, ROUND_HALF_UP

from django.db.models import F
from django.shortcuts import render
from django.utils import timezone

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
    # The current-revision constraint guarantees one row per series and effective date.
    ico_prices = list(
        current_prices()
        .filter(
            series__source__code="ico",
            series__code="robustas",
            series__price_type=PriceSeries.PriceType.INDICATOR,
            value__gt=0,
        )
        .order_by("-effective_date", "-pk")
        .values(
            "value", "effective_date",
            unit=F("series__unit"),
            source_name=F("series__source__name"),
            source_url=F("run__source_url"),
            collected_at=F("run__collected_at"),
        )
        [:2]
    )
    latest = ico_prices[0] if ico_prices else None
    previous = ico_prices[1] if len(ico_prices) == 2 else None
    reference = timezone.now()
    return render(request, "cafeflow/overview.html", {
        "ico_price": latest,
        "ico_previous_price": previous,
        "ico_change": _price_change(latest["value"], previous["value"]) if previous else None,
        "source_statuses": source_statuses(latest, reference),
        "source_status_reference": reference,
    })
