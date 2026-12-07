"""Shared output, date parsing, and public HTTP support."""

import csv
from datetime import date, timedelta
from decimal import Decimal
import json
from pathlib import Path
import re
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
input_file = click.Path(exists=True, dir_okay=False, readable=True, path_type=Path)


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


def csv_rows(file, required, *, optional=()):
    try:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            fields = reader.fieldnames or []
            if not set(required).issubset(fields) or len(fields) != len(set(fields)):
                raise click.ClickException(f"{file.name}: columnas obligatorias: {', '.join(required)}.")
            for row in reader:
                if None in row or any(not row.get(key) or not row[key].strip() for key in required):
                    raise click.ClickException(f"{file.name}, línea {reader.line_num}: fila incompleta o inválida.")
                values = {key: "" for key in optional}
                values.update({key: (value or "").strip() for key, value in row.items()})
                yield reader.line_num, values
    except (OSError, UnicodeError, csv.Error) as exc:
        raise click.ClickException(f"No se pudo leer el CSV UTF-8 {file.name}.") from exc


def decimal_field(value, key, line, *, positive=False):
    location = f"Línea {line}: " if line is not None else ""
    if not re.fullmatch(r"[0-9]{1,14}(?:[.,][0-9]{1,6})?", value):
        raise click.ClickException(f"{location}{key} requiere un decimal no negativo sin separador de miles.")
    number = Decimal(value.replace(",", "."))
    if positive and number == 0:
        raise click.ClickException(f"{location}{key} debe ser mayor que cero.")
    return number


def url_segment(value):
    slug = value.strip().lower()
    if not re.fullmatch(r"[a-z0-9]+(?:[_-][a-z0-9]+)*", slug):
        raise click.BadParameter("usa el identificador de la URL pública con letras, números, guiones o guiones bajos")
    return slug


def date_options(func):
    day_count = click.option("--days", type=click.IntRange(0, 366), default=30, show_default=True)
    start_date = click.option("--from", "start", callback=as_date, default=lambda: date.today().isoformat(),
                              help="Fecha de origen (por defecto, hoy).")
    return start_date(day_count(func))


def dated_rows(files, label_key, date_key, start, days, *, source_key=None):
    end = start + timedelta(days=min(days, (date.max - start).days))
    result = set()
    for file in files:
        for line, row in csv_rows(file, (label_key, date_key)):
            try:
                day = date.fromisoformat(row[date_key])
            except ValueError as exc:
                raise click.ClickException(f"{file.name}, línea {line}: {date_key} debe ser AAAA-MM-DD.") from exc
            if start <= day <= end:
                result.add((day, row[label_key], row.get(source_key) or ""))
    return sorted(result)


def public_json(url, *, params=None, headers=None):
    request_headers={"Accept": "application/json", **(headers or {})}
    try:
        with requests.get(url, params=params, headers=request_headers, timeout=(5, 20)) as response:
            if response.status_code == 429:
                raise click.ClickException("La API ha limitado las consultas. Inténtalo más tarde.")
            response.raise_for_status()
            return response.json()
    except requests.HTTPError as exc:
        raise click.ClickException(f"La API devolvió HTTP {exc.response.status_code}.") from exc
    except requests.RequestException as exc:
        raise click.ClickException("No se pudo leer una respuesta JSON de la API.") from exc
