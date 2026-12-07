"""Build PartSouq OEM lookup links without logging into the marketplace."""

import click

from clis.autodoc.cli import canonical
from duck_core import json_option, open_link, open_option, search_url


def part_url(oem):
    return search_url("https://partsouq.com/en/search/all", q=oem)


@click.group()
def cli():
    """Abre búsquedas de referencias de recambio en PartSouq."""


@cli.command()
@click.option("--oem", required=True, help="Referencia OEM de la pieza.")
@open_option
@json_option
def search(oem, open_browser, as_json):
    """Genera un enlace al catálogo de PartSouq."""
    reference = canonical(oem)
    open_link(part_url(reference), as_json, open_browser, oem=reference)
