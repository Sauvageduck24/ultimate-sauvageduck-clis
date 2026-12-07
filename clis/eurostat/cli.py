"""Fetch a named, filtered Eurostat Statistics API dataset."""

import re
from urllib.parse import urlencode

import click

from duck_core import emit, json_option, public_json

BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"


@click.group()
def cli():
    """Query official Eurostat statistics."""


@cli.command()
@click.argument("code")
@click.option("--geo", required=True, help="Geography code, for example ES.")
@click.option("--time", "period", required=True, help="Exact period, for example 2024.")
@click.option("--dimension", type=(str, str), multiple=True, metavar="CLAVE VALOR")
@json_option
def data(code, geo, period, dimension, as_json):
    """Return JSON-stat for one period and geography."""
    if not re.fullmatch(r"[a-zA-Z0-9_]+", code):
        raise click.BadParameter("use a Statistics API code", param_hint="CODE")
    reserved = {"geo", "time", "lang", "format", "sinceTimePeriod", "untilTimePeriod", "lastTimePeriod"}
    if not geo.strip() or not period.strip() or any(
        key in reserved or not re.fullmatch(r"[a-zA-Z0-9_]+", key) or not value.strip()
        for key, value in dimension
    ):
        raise click.UsageError("Provide a valid geography, period, and filter dimensions.")
    params = [("lang", "EN"), ("geo", geo.upper()), ("time", period), *dimension]
    payload = public_json(f"{BASE}/{code.lower()}?{urlencode(params)}")
    if not isinstance(payload, dict) or payload.get("class") != "dataset":
        raise click.ClickException("Eurostat did not return a JSON-stat dataset.")
    emit(payload, as_json)
