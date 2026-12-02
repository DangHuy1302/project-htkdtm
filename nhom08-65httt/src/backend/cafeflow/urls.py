
from django.contrib.auth.views import LoginView
from django.urls import include, path, reverse_lazy
from wagtail.admin import urls as wagtailadmin_urls

from cafeflow.news_api import NewsDetail, NewsList
from cafeflow.procurement_views import procurement_page
from cafeflow.views import news_detail, news_list, overview
from market.internal_views import InternalIcoCollectView
from market.views import ExchangeRateList, PriceList, exchange_rate_page, price_page

urlpatterns = [
    path("", overview, name="overview"),
    path("news/", news_list, name="news-list"),
    path("news/<int:news_id>/", news_detail, name="news-detail"),
    path("procurement/", procurement_page, name="procurement-page"),
    path(
        "procurement/login/",
        LoginView.as_view(template_name="cafeflow/procurement_access.html", next_page=reverse_lazy("procurement-page")),
        name="procurement-login",
    ),
    path("market/", price_page, name="price-page"),
    path("market/exchange-rates/", exchange_rate_page, name="exchange-rate-page"),
    path("api/v1/news/", NewsList.as_view(), name="news-api-list"),
    path("api/v1/news/<int:pk>/", NewsDetail.as_view(), name="news-api-detail"),
    path("api/v1/plans/", include("procurement.urls")),
    path("api/v1/alerts/", include("alerts.urls")),
    path("api/v1/prices/", PriceList.as_view(), name="price-list"),
    path("api/v1/exchange-rates/", ExchangeRateList.as_view(), name="exchange-rate-list"),
    path("api/v1/internal/collectors/ico/", InternalIcoCollectView.as_view(), name="internal-collect-ico"),
    path("cms/", include(wagtailadmin_urls)),
]
