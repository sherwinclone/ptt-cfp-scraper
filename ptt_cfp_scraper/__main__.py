import multiprocessing
from pathlib import Path

import typer

from ptt_cfp_scraper.scraper import PttScraper
from ptt_cfp_scraper.store import Store

app = typer.Typer(help="PTT CFP board scraper")

DEFAULT_DB = Path(__file__).parent.parent / "data" / "cfp.db"


@app.command()
def scrape(
    pages: str = typer.Option("all", help="Number of index pages to scrape, or 'all'"),
    db: Path = typer.Option(DEFAULT_DB, help="SQLite database path"),
    workers: int = typer.Option(1, help="Number of parallel workers (splits page range)"),
    max_page: int = typer.Option(946, help="Highest numbered index page"),
):
    """Scrape articles from PTT CFP board."""
    if workers > 1:
        from ptt_cfp_scraper.worker import scrape_worker

        pages_per_worker = max_page // workers
        processes = []
        for i in range(workers):
            from_pg = max_page - i * pages_per_worker
            to_pg = max_page - (i + 1) * pages_per_worker + 1 if i < workers - 1 else 1
            label = f"W{i+1}"
            p = multiprocessing.Process(
                target=scrape_worker, args=(from_pg, to_pg, db, label)
            )
            processes.append(p)
            p.start()
            typer.echo(f"Started {label}: pages {from_pg} → {to_pg}")

        for p in processes:
            p.join()

        typer.echo("\nAll workers finished.")
    else:
        max_pages = None if pages == "all" else int(pages)
        store = Store(db)
        scraper = PttScraper()
        try:
            scraper.scrape(store, max_pages=max_pages)
        finally:
            scraper.close()


@app.command()
def stats(
    db: Path = typer.Option(DEFAULT_DB, help="SQLite database path"),
):
    """Show database statistics."""
    store = Store(db)
    s = store.get_stats()

    typer.echo(f"Total articles: {s['total_articles']}")
    typer.echo(f"Total comments: {s['total_comments']}")

    if s["date_range"]:
        typer.echo(f"Date range: {s['date_range'][0]} ~ {s['date_range'][1]}")

    if s["category_counts"]:
        typer.echo("\nBy category:")
        for cat, count in s["category_counts"].items():
            typer.echo(f"  {cat}: {count}")

    if s["top_discussed"]:
        typer.echo("\nTop 10 most discussed:")
        for i, (title, count) in enumerate(s["top_discussed"], 1):
            typer.echo(f"  {i}. [{count} comments] {title}")


if __name__ == "__main__":
    app()
