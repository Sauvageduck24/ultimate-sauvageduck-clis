"""Search the official datos.gob.es dataset catalogue."""

from urllib.parse import quote

import click

from duck_core import emit, json_option, public_json, search_url

BASE = "https://datos.gob.es/apidata/catalog/dataset"


@click.group()
def cli():
    """Discover open datasets from Spain."""


@cli.command()
@click.option("--keyword", help="Exact catalog tag.")
@click.option("--page", type=click.IntRange(min=0), default=0, show_default=True)
@click.option("--limit", type=click.IntRange(1, 50), default=10, show_default=True)
@json_option
def datasets(keyword, page, limit, as_json):
    """List one page of datasets."""
    if keyword is not None:
        keyword = keyword.strip()
        if not keyword:
            raise click.BadParameter("enter a non-empty tag", param_hint="--keyword")
    route = f"{BASE}/keyword/{quote(keyword, safe='')}.json" if keyword else f"{BASE}.json"
    payload = public_json(search_url(route, _page=page, _pageSize=limit))
    try:
        page_data = payload["result"]
        items = page_data["items"]
        if not isinstance(items, list):
            raise TypeError
    except (KeyError, TypeError) as exc:
        raise click.ClickException("The API did not return a catalog page.") from exc
    entries = [{"id": item.get("identifier"), "title": item.get("title"), "url": item.get("_about")}
               for item in items if isinstance(item, dict)]
    if as_json:
        emit({"page": page, "next": page_data.get("next"), "datasets": entries}, True)
    else:
        emit(entries, False)
