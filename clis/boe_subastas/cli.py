"""Find auction-related notices in the daily official gazette."""

import click

from clis.boe.cli import daily_records, normalize
from duck_core import as_date, emit, json_option


@click.group()
def cli():
    """Encuentra anuncios relacionados con subastas en el BOE."""


@cli.command()
@click.argument("day", callback=as_date)
@click.option("--contains", help="Filtra por palabras adicionales del título.")
@json_option
def daily(day, contains, as_json):
    """Lista los avisos cuyo título menciona una subasta."""
    terms = ["subasta", *normalize(contains or "").split()]
    rows = [row for row in daily_records(day, "boe")
            if all(word in normalize(row["title"]) for word in terms)]
    emit(rows, as_json)
