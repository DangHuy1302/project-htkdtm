
from django.urls import include, path
from wagtail.admin import urls as wagtailadmin_urls

from cafeflow.views import news_list, overview
from market.internal_views import InternalIcoCollectView
from market.views import ExchangeRateList, PriceList, exchange_rate_page, price_page

urlpatterns = [
    path("", overview, name="overview"),
    path("news/", news_list, name="news-list"),
    path("market/", price_page, name="price-page"),
    path("market/exchange-rates/", exchange_rate_page, name="exchange-rate-page"),
    path("api/v1/prices/", PriceList.as_view(), name="price-list"),
    path("api/v1/exchange-rates/", ExchangeRateList.as_view(), name="exchange-rate-list"),
    path("api/v1/internal/collectors/ico/", InternalIcoCollectView.as_view(), name="internal-collect-ico"),
    path("cms/", include(wagtailadmin_urls)),
]

