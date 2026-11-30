
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from urllib.parse import urlsplit

from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.core.validators import URLValidator
from django.db.models import Count, F, Min, Q, Window
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from cafeflow.price_history import HISTORY_LIMIT, HISTORY_RANGES, history_chart
from cafeflow.source_status import source_statuses
from market.giacaphe_news import ALLOWED_ARTICLE_HOST, SOURCE_CODE
from market.models import NewsArticle, PriceSeries, Source
from market.views import current_prices


def _price_change(latest, previous):
    if not latest.is_finite() or not previous.is_finite() or latest <= 0 or previous <= 0:
        return None

    difference = latest - previous
    # SQL KPI-02 uses PostgreSQL numeric ROUND(..., 4), including away-from-zero ties.
    percentage = (difference / previous * 100).quantize(
        Decimal("0.0001"), rounding=ROUND_HALF_UP
    )

    if difference > 0:
        direction = "increase"
    elif difference < 0:
        direction = "decrease"
    else:
        direction = "flat"

    return {
        "difference": difference,
        "percentage": percentage,
        "direction": direction,
    }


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
            value__lt=Decimal("10000000000"),
        )
        .order_by("-effective_date", "-pk")
        .values(
            "value",
            "effective_date",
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
            history_total=Window(Count("pk")),
            history_start=Window(Min("effective_date")),
        )
        limit = HISTORY_LIMIT
    else:
        limit = int(selected_range)

    ico_prices = list(ico_query[:limit])
    latest = ico_prices[0] if ico_prices else None
    previous = ico_prices[1] if len(ico_prices) > 1 else None

    reference = timezone.now()

    return render(request, "cafeflow/overview.html", {
        "ico_price": latest,
        "ico_previous_price": previous,
        "ico_change": _price_change(
            latest["value"], previous["value"]
        ) if previous else None,
        "history_chart": history_chart(ico_prices, selected_range),
        "history_ranges": HISTORY_RANGES.items(),
        "history_range": selected_range,
        "source_statuses": source_statuses(latest, reference),
        "source_status_reference": reference,
    })


def news_list(request):
    published_from = request.GET.get("published_from", "").strip()
    published_to = request.GET.get("published_to", "").strip()

    filters = {
        "q": request.GET.get("q", "").strip(),
        "source": request.GET.get("source", "").strip(),
        "topic": request.GET.get("topic", "").strip(),
        "published_from": published_from,
        "published_to": published_to,
    }

    date_error = ""
    start_date = None
    end_date = None

    try:
        start_date = date.fromisoformat(published_from) if published_from else None
        end_date = date.fromisoformat(published_to) if published_to else None

        if start_date and end_date and start_date > end_date:
            date_error = "Ngày bắt đầu không được lớn hơn ngày kết thúc."

    except ValueError:
        date_error = "Ngày tìm kiếm không hợp lệ."

    news_query = (
        NewsArticle.objects.filter(
            quality_status__in=(
                NewsArticle.QualityStatus.VALID,
                NewsArticle.QualityStatus.PARTIAL,
            )
        )
        .select_related("source")
        .order_by(
            F("published_at").desc(nulls_last=True),
            "-collected_at",
            "-pk",
        )
    )

    if filters["q"]:
        news_query = news_query.filter(
            Q(title__icontains=filters["q"])
            | Q(content_excerpt__icontains=filters["q"])
        )

    if filters["source"]:
        news_query = news_query.filter(source__code=filters["source"])

    if filters["topic"]:
        news_query = news_query.filter(topic=filters["topic"])

    if start_date:
        news_query = news_query.filter(published_at__date__gte=start_date)

    if end_date:
        news_query = news_query.filter(published_at__date__lte=end_date)

    page_obj = Paginator(news_query, 15).get_page(
        request.GET.get("page")
    )

    sources = (
        Source.objects.filter(news_articles__isnull=False)
        .order_by("name", "code")
        .distinct()
    )

    topics = (
        NewsArticle.objects.exclude(topic="")
        .values_list("topic", flat=True)
        .order_by("topic")
        .distinct()
    )

    return render(request, "cafeflow/news_list.html", {
        "filters": filters,
        "sources": [
            {"value": source.code, "label": source.name}
            for source in sources
        ],
        "topics": [
            {"value": topic, "label": topic}
            for topic in topics
        ],
        "news_items": page_obj.object_list,
        "page_obj": page_obj,
        "date_error": date_error,
        "load_error": "",
        "is_sample_data": False,
    })


_NEWS_SOURCE_URL = URLValidator(schemes=["http", "https"])


def _news_source_url(news):
    url = news.original_url
    try:
        _NEWS_SOURCE_URL(url)
        parsed = urlsplit(url)
        hostname = parsed.hostname
        port = parsed.port
    except (ValidationError, ValueError):
        return None
    if not hostname or parsed.username is not None or port == 0:
        return None
    if news.source.code == SOURCE_CODE and (
        parsed.scheme != "https"
        or not parsed.path
        or not (hostname == ALLOWED_ARTICLE_HOST or hostname.endswith(f".{ALLOWED_ARTICLE_HOST}"))
    ):
        return None
    return url


def news_detail(request, news_id):
    news = get_object_or_404(
        NewsArticle.objects.select_related("source"),
        pk=news_id,
        quality_status__in=(
            NewsArticle.QualityStatus.VALID,
            NewsArticle.QualityStatus.PARTIAL,
        ),
    )

    return render(request, "cafeflow/news_detail.html", {
        "news": news,
        "source_url": _news_source_url(news),
    })
