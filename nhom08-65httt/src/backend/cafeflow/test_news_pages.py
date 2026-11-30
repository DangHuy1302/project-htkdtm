from datetime import UTC, datetime

from django.test import TestCase
from django.urls import reverse

from market.models import NewsArticle, Source


class NewsPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.giacaphe = Source.objects.create(code="giacaphe", name="Giacaphe.com")
        cls.other_source = Source.objects.create(code="partner", name="Partner")

    def article(self, url, **fields):
        defaults = {
            "source": self.giacaphe,
            "title": "Bản tin cà phê",
            "topic": "Thị trường",
            "content_excerpt": "Trích đoạn kiểm thử",
            "published_at": datetime(2026, 11, 26, 18, tzinfo=UTC),
            "collected_at": datetime(2026, 11, 27, 1, tzinfo=UTC),
            "content_hash": "a" * 64,
            "quality_status": NewsArticle.QualityStatus.VALID,
        }
        return NewsArticle.objects.create(original_url=url, **(defaults | fields))

    def detail(self, article):
        return self.client.get(reverse("news-detail", args=[article.pk]))

    def test_public_list_and_detail_show_metadata_and_separate_ai_status(self):
        article = self.article("https://giacaphe.com/fixture/")
        listing = self.client.get(reverse("news-list"))
        self.assertContains(listing, reverse("news-detail", args=[article.pk]))
        detail = self.detail(article)
        for response in (listing, detail):
            for value in ("Giacaphe.com", "Thị trường", "Đủ metadata", "Chưa phân tích AI"):
                self.assertContains(response, value)
        self.assertContains(detail, article.content_excerpt)
        self.assertContains(detail, "27/11/2026 01:00")
        self.assertContains(detail, "27/11/2026 08:00")

    def test_safe_web_urls_render_with_protected_target(self):
        for url, source in (
            ("https://giacaphe.com/fixture/?a=1&b=2", self.giacaphe),
            ("https://www.giacaphe.com/fixture/", self.giacaphe),
            ("http://example.org/fixture/", self.other_source),
        ):
            with self.subTest(url=url):
                response = self.detail(self.article(url, source=source))
                self.assertContains(response, f'href="{url.replace("&", "&amp;")}"')
                self.assertContains(response, 'target="_blank"')
                self.assertContains(response, 'rel="noopener noreferrer"')

    def test_unsafe_urls_have_no_source_link_on_either_page(self):
        for url in (
            "javascript:void(0)", "data:text/plain,example", "file:///tmp/example",
            "//giacaphe.com/fixture/", "/fixture/", "https:///fixture/",
            "https://bad_host.example/fixture/", "https://giacaphe.com:99999/fixture/",
            "https://user:password@giacaphe.com/fixture/", "https://@giacaphe.com/fixture/", "",
            "http://giacaphe.com/fixture/", "https://giacaphe.com.example.org/fixture/",
        ):
            with self.subTest(url=url):
                article = self.article(url)
                detail = self.detail(article)
                self.assertContains(detail, "Không có liên kết nguồn an toàn.")
                self.assertNotContains(detail, "Xem bài viết gốc")
                self.assertNotContains(detail, f'href="{url}"')
                listing = self.client.get(reverse("news-list"))
                self.assertContains(listing, reverse("news-detail", args=[article.pk]))
                self.assertNotContains(listing, f'href="{url}"')

    def test_article_text_stays_autoescaped(self):
        markup = "<script>fixture</script>"
        article = self.article("https://giacaphe.com/escaped/", title=markup, content_excerpt=markup)
        for response in (self.client.get(reverse("news-list")), self.detail(article)):
            self.assertNotContains(response, markup)
            self.assertContains(response, "&lt;script&gt;fixture&lt;/script&gt;")

    def test_empty_list_and_missing_detail(self):
        response = self.client.get(reverse("news-list"))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["news_items"])
        self.assertEqual(self.client.get(reverse("news-detail", args=[999999])).status_code, 404)
