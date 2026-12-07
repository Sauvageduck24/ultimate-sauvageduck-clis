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
    """Abre búsquedas y fichas de Wallapop."""


@cli.command()
@click.option("--query", required=True, help="Términos de búsqueda.")
@click.option("--min-price", type=click.FloatRange(min=0))
@click.option("--max-price", type=click.FloatRange(min=0))
@open_option
@json_option
def search(query, min_price, max_price, open_browser, as_json):
    """Genera un enlace público con filtros de precio en euros."""
    url = listing_url(query, min_price, max_price)
    open_link(url, as_json, open_browser, query=query.strip())


def listing_url(query, min_price, max_price):
    query = query.strip()
    if not query:
        raise click.BadParameter("indica al menos una palabra", param_hint="--query")
    if any(value is not None and not math.isfinite(value) for value in (min_price, max_price)):
        raise click.UsageError("Usa precios finitos.")
    if min_price is not None and max_price is not None and min_price > max_price:
        raise click.UsageError("--min-price debe ser menor o igual que --max-price.")
    return search_url(SEARCH, keywords=query, min_sale_price=min_price, max_sale_price=max_price)


@cli.group()
@click.option("--db", type=click.Path(path_type=Path, dir_okay=False), envvar="WALLAPOP_WATCH_DB",
              default=lambda: Path.home() / ".ultimate-sauvageduck" / "wallapop.sqlite3")
@click.pass_context
def watch(ctx, db):
    """Gestiona búsquedas propias almacenadas en el equipo."""
    ctx.obj = db


@watch.command()
@click.argument("name")
@click.option("--query", required=True)
@click.option("--min-price", type=click.FloatRange(min=0))
@click.option("--max-price", type=click.FloatRange(min=0))
@json_option
@click.pass_obj
def save(db, name, query, min_price, max_price, as_json):
    """Crea o actualiza una búsqueda local."""
    url = listing_url(query, min_price, max_price)
    try:
        db.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(db)) as conn, conn:
            conn.execute("CREATE TABLE IF NOT EXISTS searches (name TEXT PRIMARY KEY, url TEXT NOT NULL)")
            conn.execute("INSERT OR REPLACE INTO searches VALUES (?, ?)", (name, url))
    except (OSError, sqlite3.Error) as exc:
        raise click.ClickException("No se pudo guardar la búsqueda local.") from exc
    emit({"name": name, "url": url}, as_json)


@watch.command("list")
@json_option
@click.pass_obj
def watch_list(db, as_json):
    """Lista las búsquedas locales sin hacer peticiones."""
    rows = []
    if db.exists():
        try:
            with closing(sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
                rows = [{"name": name, "url": url} for name, url in conn.execute(
                    "SELECT name, url FROM searches ORDER BY name"
                )]
        except sqlite3.Error as exc:
            raise click.ClickException("No se pudo leer la base de búsquedas local.") from exc
    emit(rows, as_json)


@cli.command()
@click.argument("url")
@open_option
@json_option
def item(url, open_browser, as_json):
    """Valida un enlace público a un anuncio y permite abrirlo."""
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
        raise click.BadParameter("usa un enlace HTTPS de anuncio de Wallapop", param_hint="URL")
    open_link(parsed._replace(query="", fragment="").geturl(), as_json, open_browser)
