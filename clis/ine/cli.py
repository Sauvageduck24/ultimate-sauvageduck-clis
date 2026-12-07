"""Query the INE Tempus JSON API."""

import click

from duck_core import emit, json_option, public_json, search_url

BASE = "https://servicios.ine.es/wstempus/js/ES"


@click.group()
def cli():
    """Consulta estadísticas oficiales del INE."""


@cli.command()
@click.argument("table_id", type=click.IntRange(min=1))
@click.option("--latest", type=click.IntRange(1, 100), default=5, show_default=True)
@click.option("--limit", type=click.IntRange(1, 500), default=20, show_default=True, help="Máximo de series que se muestran.")
@json_option
def table(table_id, latest, limit, as_json):
    """Lee los últimos datos de una tabla por su código."""
    data = public_json(search_url(f"{BASE}/DATOS_TABLA/{table_id}", nult=latest))
    if not isinstance(data, list) or not all(isinstance(row, dict) for row in data):
        raise click.ClickException("El INE no devolvió una lista de series.")
    emit({"table_id": table_id, "total_series": len(data), "series": data[:limit]}, as_json)
