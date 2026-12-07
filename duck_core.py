"""Shared output, date parsing, and public HTTP support."""

from datetime import date
import json
from urllib.parse import urlencode
import webbrowser

import click
import requests


def emit(value, as_json):
    if as_json:
        click.echo(json.dumps(value, indent=2))
    elif isinstance(value, list):
        if not value:
            click.echo("Sin resultados.")
        for row in value:
            click.echo("  ".join(str(item) for item in row.values() if item is not None))
    else:
        for key, item in value.items():
            click.echo(f"{key}  {item}")


json_option = click.option("--json", "as_json", is_flag=True, help="Salida JSON.")
open_option = click.option("--open", "open_browser", is_flag=True, help="Abre el resultado en el navegador.")


def open_link(url, as_json, open_browser, **details):
    if open_browser and not webbrowser.open(url):
        raise click.ClickException("No se pudo abrir el navegador.")
    emit({**details, "url": url}, as_json)


def search_url(base, **params):
    return f"{base}?{urlencode({k: v for k, v in params.items() if v is not None})}"


def as_date(ctx, param, value):
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise click.BadParameter("usa AAAA-MM-DD") from exc


def public_json(url):
    try:
        with requests.get(url, headers={"Accept": "application/json"}, timeout=(5, 20)) as response:
            if response.status_code == 429:
                raise click.ClickException("La API ha limitado las consultas. Inténtalo más tarde.")
            response.raise_for_status()
            return response.json()
    except requests.HTTPError as exc:
        raise click.ClickException(f"La API devolvió HTTP {exc.response.status_code}.") from exc
    except requests.RequestException as exc:
        raise click.ClickException("No se pudo leer una respuesta JSON de la API.") from exc
