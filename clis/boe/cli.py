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
    """Query BOE publications and consolidated legislation."""


@cli.command()
@click.argument("day", callback=as_date)
@click.option("--gazette", type=click.Choice(["boe", "borme"]), default="boe", show_default=True)
@click.option("--contains", help="Filter title terms without accent sensitivity.")
@json_option
def daily(day, gazette, contains, as_json):
    """List notices for a date in YYYY-MM-DD format."""
    terms = normalize(contains or "").split()
    output = [row for row in daily_records(day, gazette)
              if all(term in normalize(row["title"]) for term in terms)]
    emit(output, as_json)


@cli.command("range")
@click.argument("start", callback=as_date)
@click.argument("end", callback=as_date)
@click.option("--gazette", type=click.Choice(["boe", "borme"]), default="boe", show_default=True)
@click.option("--contains", help="Filter title terms without accent sensitivity.")
@json_option
def date_range(start, end, gazette, contains, as_json):
    """List official BOE/BORME notices across a range of at most 31 days."""
    from datetime import timedelta
    import time
    if end < start:
        raise click.BadParameter("end date must be on or after start date", param_hint="END")
    if (end - start).days > 30:
        raise click.BadParameter("range cannot exceed 31 calendar days")
    terms = normalize(contains or "").split()
    output = []
    day = start
    while day <= end:
        output.extend({**row, "date": day.isoformat()} for row in daily_records(day, gazette)
                      if all(term in normalize(row["title"]) for term in terms))
        day += timedelta(days=1)
        if day <= end:
            time.sleep(0.25)
    emit(output, as_json)


def daily_records(day, gazette):
    payload = public_json(f"{API}/{gazette}/sumario/{day:%Y%m%d}")
    try:
        summary = payload["data"]["sumario"]
    except (KeyError, TypeError) as exc:
        raise click.ClickException("The response does not contain the expected summary.") from exc
    return records(summary)


@cli.command()
@click.argument("identifier")
@json_option
def law(identifier, as_json):
    """Query legal document metadata by BOE-A identifier."""
    identifier = identifier.upper()
    if not re.fullmatch(r"BOE-A-[0-9]{4}-[0-9]+", identifier):
        raise click.BadParameter("use the BOE-A-YYYY-N format", param_hint="IDENTIFIER")
    payload = public_json(f"{API}/legislacion-consolidada/id/{identifier}/metadatos")
    data = payload.get("data") if isinstance(payload, dict) else None
    if isinstance(data, list) and len(data) == 1:
        data = data[0]
    if not isinstance(data, dict):
        raise click.ClickException("The response does not contain the expected metadata.")
    emit(data, as_json)
