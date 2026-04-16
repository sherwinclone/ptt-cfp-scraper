import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from ptt_cfp_scraper.models import Article

_SCHEMA = """\
CREATE TABLE IF NOT EXISTS articles (
    id TEXT PRIMARY KEY,
    board TEXT NOT NULL,
    title TEXT NOT NULL,
    category TEXT,
    author TEXT NOT NULL,
    date TEXT NOT NULL,
    content TEXT NOT NULL,
    url TEXT NOT NULL,
    scraped_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    article_id TEXT NOT NULL REFERENCES articles(id),
    tag TEXT NOT NULL,
    author TEXT NOT NULL,
    content TEXT NOT NULL,
    date_str TEXT
);

CREATE INDEX IF NOT EXISTS idx_comments_article ON comments(article_id);
CREATE INDEX IF NOT EXISTS idx_articles_category ON articles(category);
CREATE INDEX IF NOT EXISTS idx_articles_date ON articles(date);
"""


class Store:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, timeout=30)
        conn.execute("PRAGMA journal_mode=WAL")
        return conn

    def _init_db(self):
        conn = self._connect()
        conn.executescript(_SCHEMA)
        conn.close()

    def article_exists(self, article_id: str) -> bool:
        conn = self._connect()
        row = conn.execute(
            "SELECT 1 FROM articles WHERE id = ?", (article_id,)
        ).fetchone()
        conn.close()
        return row is not None

    def save_article(self, article: Article):
        if self.article_exists(article.id):
            return
        now = datetime.now(timezone.utc).isoformat()
        conn = self._connect()
        conn.execute(
            "INSERT INTO articles (id, board, title, category, author, date, content, url, scraped_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (article.id, article.board, article.title, article.category,
             article.author, article.date, article.content, article.url, now),
        )
        for comment in article.comments:
            conn.execute(
                "INSERT INTO comments (article_id, tag, author, content, date_str) "
                "VALUES (?, ?, ?, ?, ?)",
                (article.id, comment.tag, comment.author, comment.content, comment.date_str),
            )
        conn.commit()
        conn.close()

    def get_stats(self) -> dict:
        conn = self._connect()
        total_articles = conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
        total_comments = conn.execute("SELECT COUNT(*) FROM comments").fetchone()[0]
        category_rows = conn.execute(
            "SELECT category, COUNT(*) FROM articles GROUP BY category ORDER BY COUNT(*) DESC"
        ).fetchall()
        category_counts = {row[0] or "(無分類)": row[1] for row in category_rows}
        date_range = conn.execute(
            "SELECT MIN(date), MAX(date) FROM articles"
        ).fetchone()
        top_discussed = conn.execute(
            "SELECT a.title, COUNT(c.id) as cnt FROM articles a "
            "LEFT JOIN comments c ON a.id = c.article_id "
            "GROUP BY a.id ORDER BY cnt DESC LIMIT 10"
        ).fetchall()
        conn.close()
        return {
            "total_articles": total_articles,
            "total_comments": total_comments,
            "category_counts": category_counts,
            "date_range": (date_range[0], date_range[1]) if date_range[0] else None,
            "top_discussed": [(row[0], row[1]) for row in top_discussed],
        }
