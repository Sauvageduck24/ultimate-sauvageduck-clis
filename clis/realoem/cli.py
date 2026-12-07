"""Build cross-reference links for the BMW RealOEM catalogue."""

import click

from clis.autodoc.cli import canonical
from duck_core import json_option, open_link, open_option, search_url


def part_url(oem):
    return search_url("https://www.realoem.com/bmw/enUS/partxref", q=oem)


@click.group()
def cli():
    """Consulta referencias en el catálogo BMW de RealOEM."""


@cli.command()
@click.option("--oem", required=True, help="Referencia BMW.")
@open_option
@json_option
def search(oem, open_browser, as_json):
    """Genera un enlace para consultar aplicaciones de la pieza."""
    reference = canonical(oem)
    open_link(part_url(reference), as_json, open_browser, oem=reference)
