import sqlite3
from pathlib import Path

from ptt_cfp_scraper.models import Article, Comment
from ptt_cfp_scraper.store import Store


def _make_article(id: str = "M.123.A.001", comments: list[Comment] | None = None) -> Article:
    return Article(
        id=id,
        board="CFP",
        title="[討論] Test",
        category="討論",
        author="testuser",
        date="Thu Apr  9 15:18:10 2026",
        content="test content",
        url=f"https://www.ptt.cc/bbs/CFP/{id}.html",
        comments=comments or [],
    )


class TestStore:
    def test_init_creates_tables(self, tmp_path):
        db_path = tmp_path / "test.db"
        store = Store(db_path)
        conn = sqlite3.connect(db_path)
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
        table_names = {t[0] for t in tables}
        assert "articles" in table_names
        assert "comments" in table_names
        conn.close()

    def test_save_article(self, tmp_path):
        store = Store(tmp_path / "test.db")
        article = _make_article()
        store.save_article(article)
        assert store.article_exists("M.123.A.001")

    def test_save_article_with_comments(self, tmp_path):
        store = Store(tmp_path / "test.db")
        comments = [
            Comment(tag="推", author="u1", content="good", date_str="04/09 15:38"),
            Comment(tag="噓", author="u2", content="bad", date_str="04/09 16:00"),
        ]
        article = _make_article(comments=comments)
        store.save_article(article)
        stats = store.get_stats()
        assert stats["total_articles"] == 1
        assert stats["total_comments"] == 2

    def test_skip_duplicate_article(self, tmp_path):
        store = Store(tmp_path / "test.db")
        article = _make_article()
        store.save_article(article)
        store.save_article(article)
        stats = store.get_stats()
        assert stats["total_articles"] == 1

    def test_article_exists(self, tmp_path):
        store = Store(tmp_path / "test.db")
        assert not store.article_exists("M.123.A.001")
        store.save_article(_make_article())
        assert store.article_exists("M.123.A.001")

    def test_get_stats(self, tmp_path):
        store = Store(tmp_path / "test.db")
        store.save_article(_make_article("M.1.A.001"))
        store.save_article(_make_article("M.2.A.002"))
        stats = store.get_stats()
        assert stats["total_articles"] == 2
        assert "category_counts" in stats
