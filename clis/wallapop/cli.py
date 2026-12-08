"""Build Wallapop links for manual browsing."""

from contextlib import closing
import math
from pathlib import Path
import sqlite3
from urllib.parse import urlsplit

import click

from duck_core import emit, json_option, open_link, open_option, search_url

SEARCH = "https://es.wallapop.com/search"


@click.group()
def cli():
    """Open Wallapop searches and item pages."""


@cli.command()
@click.option("--query", required=True, help="Search terms.")
@click.option("--min-price", type=click.FloatRange(min=0))
@click.option("--max-price", type=click.FloatRange(min=0))
@open_option
@json_option
def search(query, min_price, max_price, open_browser, as_json):
    """Build a public link with price filters in euros."""
    url = listing_url(query, min_price, max_price)
    open_link(url, as_json, open_browser, query=query.strip())


def listing_url(query, min_price, max_price):
    query = query.strip()
    if not query:
        raise click.BadParameter("provide at least one search term", param_hint="--query")
    if any(value is not None and not math.isfinite(value) for value in (min_price, max_price)):
        raise click.UsageError("Use finite prices.")
    if min_price is not None and max_price is not None and min_price > max_price:
        raise click.UsageError("--min-price must be less than or equal to --max-price.")
    return search_url(SEARCH, keywords=query, min_sale_price=min_price, max_sale_price=max_price)


@cli.group()
@click.option("--db", type=click.Path(path_type=Path, dir_okay=False), envvar="WALLAPOP_WATCH_DB",
              default=lambda: Path.home() / ".ultimate-sauvageduck" / "wallapop.sqlite3")
@click.pass_context
def watch(ctx, db):
    """Manage user-created searches stored locally."""
    ctx.obj = db


@watch.command()
@click.argument("name")
@click.option("--query", required=True)
@click.option("--min-price", type=click.FloatRange(min=0))
@click.option("--max-price", type=click.FloatRange(min=0))
@json_option
@click.pass_obj
def save(db, name, query, min_price, max_price, as_json):
    """Create or update a local search."""
    url = listing_url(query, min_price, max_price)
    try:
        db.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(db)) as conn, conn:
            conn.execute("CREATE TABLE IF NOT EXISTS searches (name TEXT PRIMARY KEY, url TEXT NOT NULL)")
            conn.execute("INSERT OR REPLACE INTO searches VALUES (?, ?)", (name, url))
    except (OSError, sqlite3.Error) as exc:
        raise click.ClickException("Could not save the local search.") from exc
    emit({"name": name, "url": url}, as_json)


@watch.command("list")
@json_option
@click.pass_obj
def watch_list(db, as_json):
    """List local searches without making network requests."""
    rows = []
    if db.exists():
        try:
            with closing(sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
                rows = [{"name": name, "url": url} for name, url in conn.execute(
                    "SELECT name, url FROM searches ORDER BY name"
                )]
        except sqlite3.Error as exc:
            raise click.ClickException("Could not read the local search database.") from exc
    emit(rows, as_json)


@watch.command("alert")
@click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path))
@json_option
@click.pass_obj
def alert_matches(db, file, as_json):
    """Match a locally supplied authorized listing snapshot against saved searches."""
    import csv
    from urllib.parse import parse_qs
    try:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if not {"id", "title", "price_eur", "url"}.issubset(reader.fieldnames or []):
                raise click.ClickException("CSV requires id,title,price_eur,url columns.")
            listings = list(reader)
    except click.ClickException:
        raise
    except (OSError, UnicodeError, csv.Error) as exc:
        raise click.ClickException("Could not read UTF-8 listing snapshot.") from exc
    matches = []
    try:
        db.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(db)) as conn, conn:
            conn.execute("CREATE TABLE IF NOT EXISTS searches (name TEXT PRIMARY KEY, url TEXT NOT NULL)")
            conn.execute("CREATE TABLE IF NOT EXISTS listing_matches (watch TEXT NOT NULL, item_id TEXT NOT NULL, title TEXT NOT NULL, price_eur REAL NOT NULL, url TEXT NOT NULL, PRIMARY KEY (watch, item_id))")
            searches = list(conn.execute("SELECT name, url FROM searches ORDER BY name"))
            for name, search in searches:
                params = parse_qs(urlsplit(search).query)
                terms = params.get("keywords", [""])[0].casefold().split()
                minimum = float(params.get("min_sale_price", ["0"])[0] or 0)
                maximum = float(params.get("max_sale_price", ["inf"])[0] or "inf")
                for row in listings:
                    try:
                        price = float(row["price_eur"])
                    except (ValueError, TypeError) as exc:
                        raise click.ClickException("Listing prices must be numeric.") from exc
                    if not all(term in row["title"].casefold() for term in terms) or not minimum <= price <= maximum:
                        continue
                    parsed = urlsplit(row["url"])
                    if parsed.scheme != "https" or parsed.hostname not in {"es.wallapop.com", "www.wallapop.com", "wallapop.com"}:
                        continue
                    previous = conn.execute("SELECT title, price_eur, url FROM listing_matches WHERE watch=? AND item_id=?", (name, row["id"])).fetchone()
                    state = "new" if previous is None else "modified" if previous != (row["title"], price, row["url"]) else "unchanged"
                    conn.execute("INSERT OR REPLACE INTO listing_matches VALUES (?, ?, ?, ?, ?)", (name, row["id"], row["title"], price, row["url"]))
                    if state != "unchanged":
                        matches.append({"watch": name, "id": row["id"], "title": row["title"], "price_eur": price, "url": row["url"], "change": state})
    except (sqlite3.Error, OSError, ValueError) as exc:
        raise click.ClickException("Could not read saved searches or listing prices.") from exc
    emit({"matches": matches, "count": len(matches), "new_count": sum(row["change"] == "new" for row in matches), "modified_count": sum(row["change"] == "modified" for row in matches), "source": "user-supplied listing snapshot", "note": "Compares local snapshots; no website is polled. Supply an authorized export or manually collected snapshot."}, as_json)


@cli.command()
@click.argument("url")
@open_option
@json_option
def item(url, open_browser, as_json):
    """Validate a public listing link and optionally open it."""
    try:
        parsed = urlsplit(url)
        valid = (
            parsed.scheme == "https" and parsed.hostname in {"es.wallapop.com", "www.wallapop.com", "wallapop.com"}
            and parsed.port in (None, 443) and parsed.username is None and parsed.password is None
            and parsed.path.startswith("/item/") and bool(parsed.path[6:].strip("/"))
        )
    except ValueError:
        valid = False
    if not valid:
        raise click.BadParameter("use an HTTPS Wallapop listing URL", param_hint="URL")
    open_link(parsed._replace(query="", fragment="").geturl(), as_json, open_browser)
