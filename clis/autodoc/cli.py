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
        raise click.BadParameter("usa una referencia alfanumérica con separadores comunes")
    return result


@click.group()
def cli():
    """Prepara consultas manuales de recambios en AUTODOC."""


@cli.command()
@click.option("--oem", help="Referencia OEM.")
@click.option("--query", help="Texto libre para buscar en el catálogo.")
@open_option
@json_option
def search(oem, query, open_browser, as_json):
    """Genera un enlace de búsqueda para abrir en el navegador."""
    if (oem is None) == (query is None):
        raise click.UsageError("Especifica --oem o --query.")
    keyword = canonical(oem) if oem is not None else query.strip()
    if not keyword:
        raise click.BadParameter("usa texto no vacío", param_hint="--query")
    open_link(catalog_url(keyword), as_json, open_browser, keyword=keyword)


@cli.command()
@click.argument("references", nargs=-1, required=True)
@json_option
def normalize(references, as_json):
    """Normaliza referencias y agrupa variantes de escritura."""
    groups = {}
    for value in references:
        groups.setdefault(canonical(value), []).append(value)
    if as_json:
        emit([{"oem": key, "inputs": values} for key, values in groups.items()], True)
    else:
        emit([{"oem": key, "inputs": ", ".join(values)} for key, values in groups.items()], False)
