"""Query the INE Tempus JSON API."""

import click

from duck_core import emit, json_option, public_json, search_url

BASE = "https://servicios.ine.es/wstempus/js/ES"


@click.group()
def cli():
    """Query official INE statistics."""


@cli.command()
@click.argument("table_id", type=click.IntRange(min=1))
@click.option("--latest", type=click.IntRange(1, 100), default=5, show_default=True)
@click.option("--limit", type=click.IntRange(1, 500), default=20, show_default=True, help="Maximum number of series to display.")
@json_option
def table(table_id, latest, limit, as_json):
    """Read the latest values for a table by ID."""
    data = public_json(search_url(f"{BASE}/DATOS_TABLA/{table_id}", nult=latest))
    if not isinstance(data, list) or not all(isinstance(row, dict) for row in data):
        raise click.ClickException("INE did not return a list of series.")
    emit({"table_id": table_id, "total_series": len(data), "series": data[:limit]}, as_json)
