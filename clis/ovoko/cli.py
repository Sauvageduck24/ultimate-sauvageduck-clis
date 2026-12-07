"""Prepare manual searches in Ovoko's catalog."""

import click

from clis.autodoc.cli import canonical
from duck_core import json_option, open_link, open_option, search_url


def catalog_url(keyword, *, exact=False):
    return search_url("https://ovoko.es/buscar", q=keyword, exact=1 if exact else None)


@click.group()
def cli():
    """Busca recambios usados en Ovoko."""


@cli.command()
@click.option("--oem", help="Referencia OEM para una búsqueda exacta.")
@click.option("--query", help="Pieza, vehículo o texto libre.")
@open_option
@json_option
def search(oem, query, open_browser, as_json):
    """Genera un enlace al catálogo de Ovoko."""
    if (oem is None) == (query is None):
        raise click.UsageError("Indica --oem o --query.")
    keyword = canonical(oem) if oem is not None else query.strip()
    if not keyword:
        raise click.BadParameter("usa texto no vacío", param_hint="--query")
    url = catalog_url(keyword, exact=oem is not None)
    open_link(url, as_json, open_browser, query=keyword)
