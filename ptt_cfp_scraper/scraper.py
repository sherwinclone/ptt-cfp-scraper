import random
import re
import sys
import time

import httpx

from ptt_cfp_scraper.models import Article
from ptt_cfp_scraper.parser import parse_article_page, parse_index_page, parse_prev_page_url
from ptt_cfp_scraper.store import Store

BASE_URL = "https://www.ptt.cc"


class PttScraper:
    def __init__(self):
        self.client = httpx.Client(
            cookies={"over18": "1"},
            headers={"User-Agent": "ptt-cfp-scraper/0.1"},
            timeout=30.0,
            follow_redirects=True,
        )

    def _full_url(self, path: str) -> str:
        return f"{BASE_URL}{path}"

    def _extract_article_id(self, href: str) -> str:
        m = re.search(r"(M\.\d+\.A\.\w+)", href)
        return m.group(1) if m else href

    def _fetch(self, url: str) -> str:
        for attempt in range(3):
            try:
                resp = self.client.get(url)
                resp.raise_for_status()
                return resp.text
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 404:
                    raise
                if attempt < 2:
                    time.sleep(2 ** attempt)
                else:
                    raise
            except httpx.RequestError:
                if attempt < 2:
                    time.sleep(2 ** attempt)
                else:
                    raise
        return ""

    def _delay(self):
        time.sleep(random.uniform(1.0, 2.0))

    def _scrape_page(self, page_url: str, store: Store) -> tuple[int, int]:
        """Scrape all articles from a single index page. Returns (scraped, skipped)."""
        html = self._fetch(page_url)
        entries = parse_index_page(html)
        scraped = 0
        skipped = 0

        for entry in entries:
            article_id = self._extract_article_id(entry["href"])
            if store.article_exists(article_id):
                skipped += 1
                continue

            article_url = self._full_url(entry["href"])
            try:
                article_html = self._fetch(article_url)
            except httpx.HTTPStatusError:
                print(f"  Skip (HTTP error): {article_id}", file=sys.stderr)
                continue

            article = parse_article_page(article_html, article_id)
            store.save_article(article)
            scraped += 1
            print(
                f"  [{scraped}] {article.title} ({len(article.comments)} comments)",
                file=sys.stderr,
            )
            self._delay()

        return scraped, skipped

    def scrape(self, store: Store, max_pages: int | None = None):
        current_url = self._full_url("/bbs/CFP/index.html")
        pages_scraped = 0
        articles_scraped = 0
        skipped = 0

        while current_url:
            if max_pages and pages_scraped >= max_pages:
                break

            pages_scraped += 1
            print(f"[Page {pages_scraped}] {current_url}", file=sys.stderr)

            html = self._fetch(current_url)
            prev_url = parse_prev_page_url(html)

            s, sk = self._scrape_page(current_url, store)
            articles_scraped += s
            skipped += sk

            current_url = self._full_url(prev_url) if prev_url else None
            if current_url:
                self._delay()

        print(
            f"\nDone: {articles_scraped} articles scraped, {skipped} skipped (already in DB)",
            file=sys.stderr,
        )

    def scrape_range(self, store: Store, from_page: int, to_page: int, label: str = ""):
        """Scrape a specific range of index pages (from_page down to to_page, inclusive)."""
        prefix = f"[{label}] " if label else ""
        articles_scraped = 0
        skipped = 0

        for page_num in range(from_page, to_page - 1, -1):
            page_url = self._full_url(f"/bbs/CFP/index{page_num}.html")
            print(f"{prefix}[Page {page_num}] {page_url}", file=sys.stderr)

            try:
                s, sk = self._scrape_page(page_url, store)
            except Exception as e:
                print(f"{prefix}  Error on page {page_num}: {e}", file=sys.stderr)
                continue

            articles_scraped += s
            skipped += sk
            self._delay()

        print(
            f"\n{prefix}Done: {articles_scraped} articles scraped, {skipped} skipped",
            file=sys.stderr,
        )

    def close(self):
        self.client.close()
