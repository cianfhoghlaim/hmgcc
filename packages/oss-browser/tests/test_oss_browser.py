"""Offline unit tests for `hmgcc_platform.oss_browser` (Crawl4AI/Playwright/httpx router)."""

from __future__ import annotations

from pathlib import Path

import httpx
import pytest

from cianfhoghlaim.oss_browser import OssBrowserRouter as CompatOssBrowserRouter
from hmgcc_platform.oss_browser import FirecrawlCompatClient, OssBrowserRouter


def _mock_client() -> httpx.Client:
    pages = {
        "https://hmgcc.gov.uk/sitemap.xml": (
            200,
            "application/xml",
            "<urlset><url><loc>https://hmgcc.gov.uk/co-creation/challenges</loc></url></urlset>",
        ),
        "https://hmgcc.gov.uk/": (
            200,
            "text/html",
            "<html><head><title>HMGCC</title></head><body><h1>Co-Creation</h1>"
            "<a href='/co-creation/faq'>FAQ</a><script>evil()</script></body></html>",
        ),
        "https://hmgcc.gov.uk/co-creation/faq": (
            200,
            "text/html",
            "<html><head><title>FAQ</title></head><body><p>Royalty-free licence</p></body></html>",
        ),
    }

    def handler(req: httpx.Request) -> httpx.Response:
        code, ctype, body = pages.get(str(req.url), (404, "text/plain", "not found"))
        return httpx.Response(code, text=body, headers={"content-type": ctype})

    return httpx.Client(transport=httpx.MockTransport(handler))


def test_scrape_cache_and_allowlist(tmp_path: Path) -> None:
    assert CompatOssBrowserRouter is OssBrowserRouter
    router = OssBrowserRouter(
        cache_dir=tmp_path / "cache",
        allow_domains={"hmgcc.gov.uk"},
        client=_mock_client(),
    )
    r1 = router.scrape("https://hmgcc.gov.uk/", prefer_crawl4ai=False)
    assert r1.title == "HMGCC"
    assert "evil()" not in r1.markdown
    assert "# Co-Creation" in r1.markdown
    assert "https://hmgcc.gov.uk/co-creation/faq" in r1.links

    r2 = router.scrape("https://hmgcc.gov.uk/", prefer_crawl4ai=False)
    assert r2.backend == "local_cache"

    with pytest.raises(PermissionError):
        router.scrape("https://blocked.example.com/", prefer_crawl4ai=False)


def test_map_crawl_and_firecrawl_compat() -> None:
    router = OssBrowserRouter(allow_domains={"hmgcc.gov.uk"}, client=_mock_client())
    mapped = router.map_urls("https://hmgcc.gov.uk/")
    assert "https://hmgcc.gov.uk/co-creation/challenges" in mapped.urls
    assert "https://hmgcc.gov.uk/co-creation/faq" in mapped.urls

    compat = FirecrawlCompatClient(router=router)
    crawled = compat.crawl_url("https://hmgcc.gov.uk/", {"maxDepth": 1, "limit": 5})
    assert crawled["total"] == 2
    assert any("Royalty-free licence" in d["markdown"] for d in crawled["data"])
