"""Read BOE and BORME open data via the official API."""

import re
import unicodedata

import click

from duck_core import as_date, emit, json_option, public_json

API = "https://www.boe.es/datosabiertos/api"


def normalize(value):
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold()) if not unicodedata.combining(c))


def records(node):
    if isinstance(node, dict):
        if isinstance(node.get("identificador"), str) and isinstance(node.get("titulo"), str):
            yield {
                "id": node["identificador"],
                "title": node["titulo"],
                "url": node.get("url_html"),
            }
        else:
            for child in node.values():
                yield from records(child)
    elif isinstance(node, list):
        for child in node:
            yield from records(child)


@click.group()
def cli():
    """Consulta publicaciones y legislación consolidada del BOE."""


@cli.command()
@click.argument("day", callback=as_date)
@click.option("--gazette", type=click.Choice(["boe", "borme"]), default="boe", show_default=True)
@click.option("--contains", help="Filtra por palabras del título y omite diferencias de acentos.")
@json_option
def daily(day, gazette, contains, as_json):
    """Lista las disposiciones de un día indicado como AAAA-MM-DD."""
    terms = normalize(contains or "").split()
    output = [row for row in daily_records(day, gazette)
              if all(term in normalize(row["title"]) for term in terms)]
    emit(output, as_json)


def daily_records(day, gazette):
    payload = public_json(f"{API}/{gazette}/sumario/{day:%Y%m%d}")
    try:
        summary = payload["data"]["sumario"]
    except (KeyError, TypeError) as exc:
        raise click.ClickException("La respuesta no contiene el sumario esperado.") from exc
    return records(summary)


@cli.command()
@click.argument("identifier")
@json_option
def law(identifier, as_json):
    """Consulta los metadatos de una norma por identificador BOE-A."""
    identifier = identifier.upper()
    if not re.fullmatch(r"BOE-A-[0-9]{4}-[0-9]+", identifier):
        raise click.BadParameter("usa el formato BOE-A-AAAA-N", param_hint="IDENTIFIER")
    payload = public_json(f"{API}/legislacion-consolidada/id/{identifier}/metadatos")
    data = payload.get("data") if isinstance(payload, dict) else None
    if isinstance(data, list) and len(data) == 1:
        data = data[0]
    if not isinstance(data, dict):
        raise click.ClickException("La respuesta no contiene los metadatos esperados.")
    emit(data, as_json)
