"""Worker function for parallel scraping (must be importable for multiprocessing spawn)."""
from pathlib import Path

from ptt_cfp_scraper.scraper import PttScraper
from ptt_cfp_scraper.store import Store


def scrape_worker(from_page: int, to_page: int, db_path: Path, label: str):
    store = Store(db_path)
    scraper = PttScraper()
    try:
        scraper.scrape_range(store, from_page, to_page, label=label)
    finally:
        scraper.close()
