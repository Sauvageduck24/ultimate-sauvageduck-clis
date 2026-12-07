"""Fetch a named, filtered Eurostat Statistics API dataset."""

import re
from urllib.parse import urlencode

import click

from duck_core import emit, json_option, public_json

BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"


@click.group()
def cli():
    """Consulta estadísticas oficiales de Eurostat."""


@cli.command()
@click.argument("code")
@click.option("--geo", required=True, help="Código geográfico, por ejemplo ES.")
@click.option("--time", "period", required=True, help="Período exacto, por ejemplo 2024.")
@click.option("--dimension", type=(str, str), multiple=True, metavar="CLAVE VALOR")
@json_option
def data(code, geo, period, dimension, as_json):
    """Devuelve JSON-stat de un período y una zona."""
    if not re.fullmatch(r"[a-zA-Z0-9_]+", code):
        raise click.BadParameter("usa el código de la Statistics API", param_hint="CODE")
    reserved = {"geo", "time", "lang", "format", "sinceTimePeriod", "untilTimePeriod", "lastTimePeriod"}
    if not geo.strip() or not period.strip() or any(
        key in reserved or not re.fullmatch(r"[a-zA-Z0-9_]+", key) or not value.strip()
        for key, value in dimension
    ):
        raise click.UsageError("Usa una zona, un período y dimensiones de filtro válidas.")
    params = [("lang", "EN"), ("geo", geo.upper()), ("time", period), *dimension]
    payload = public_json(f"{BASE}/{code.lower()}?{urlencode(params)}")
    if not isinstance(payload, dict) or payload.get("class") != "dataset":
        raise click.ClickException("Eurostat no devolvió un conjunto JSON-stat.")
    emit(payload, as_json)
