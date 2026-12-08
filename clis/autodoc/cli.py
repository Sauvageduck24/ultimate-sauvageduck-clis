"""Prepare catalogue lookups and compare user-supplied OEM references."""

import re
import unicodedata

import click

from duck_core import emit, json_option, open_link, open_option, search_url


def catalog_url(keyword):
    return search_url("https://www.autodoc.es/search", keyword=keyword)


def canonical(reference):
    value = unicodedata.normalize("NFKC", reference).upper()
    result = re.sub(r"[\s.\-_/]+", "", value)
    if not re.fullmatch(r"[A-Z0-9]{1,60}", result):
        raise click.BadParameter("use an alphanumeric reference with common separators")
    return result


@click.group()
def cli():
    """Prepare manual parts searches on AUTODOC."""


@cli.command()
@click.option("--oem", help="OEM reference.")
@click.option("--query", help="Free text to search the catalog.")
@open_option
@json_option
def search(oem, query, open_browser, as_json):
    """Build a search link to open in your browser."""
    if (oem is None) == (query is None):
        raise click.UsageError("Provide --oem or --query.")
    keyword = canonical(oem) if oem is not None else query.strip()
    if not keyword:
        raise click.BadParameter("enter non-empty text", param_hint="--query")
    open_link(catalog_url(keyword), as_json, open_browser, keyword=keyword)


@cli.command("vehicle-search")
@click.option("--make", required=True)
@click.option("--model", required=True)
@click.option("--year", required=True, type=click.IntRange(1900, 2100))
@click.option("--engine", default="", help="Optional engine identifier.")
@json_option
def vehicle_search(make, model, year, engine, as_json):
    """Build a manual vehicle/part search; does not certify compatibility."""
    from urllib.parse import quote_plus
    query = " ".join(part for part in (make.strip(), model.strip(), str(year), engine.strip()) if part)
    url = "https://www.google.com/search?q=" + quote_plus(f"site:autodoc.es {query}")
    emit({"query": query, "url": url, "mode": "manual_vehicle_search", "note": "Confirm exact engine, OE reference, fitment, and price with the seller."}, as_json)


@cli.command()
@click.argument("references", nargs=-1, required=True)
@json_option
def normalize(references, as_json):
    """Normalize references and group spelling variants."""
    groups = {}
    for value in references:
        groups.setdefault(canonical(value), []).append(value)
    if as_json:
        emit([{"oem": key, "inputs": values} for key, values in groups.items()], True)
    else:
        emit([{"oem": key, "inputs": ", ".join(values)} for key, values in groups.items()], False)
