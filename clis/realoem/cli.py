"""Build cross-reference links for the BMW RealOEM catalogue."""

import click

from clis.autodoc.cli import canonical
from duck_core import json_option, open_link, open_option, search_url


def part_url(oem):
    return search_url("https://www.realoem.com/bmw/enUS/partxref", q=oem)


@click.group()
def cli():
    """Query references in the RealOEM BMW catalog."""


@cli.command()
@click.option("--oem", required=True, help="BMW reference.")
@open_option
@json_option
def search(oem, open_browser, as_json):
    """Generate a link to check part applications."""
    reference = canonical(oem)
    open_link(part_url(reference), as_json, open_browser, oem=reference)
