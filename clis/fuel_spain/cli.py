"""Rank fuel prices published by the Spanish ministry."""

from decimal import Decimal
import json
import unicodedata

import click

from duck_core import emit, input_file, json_option, public_json

BASE = "https://sedeaplicaciones.minetur.gob.es/ServiciosRESTCarburantes/PreciosCarburantes"
FUELS = {"gasolina95": "Precio Gasolina 95 E5", "gasolina98": "Precio Gasolina 98 E5", "diesel": "Precio Gasoleo A"}


def normalize(text):
    return "".join(c for c in unicodedata.normalize("NFKD", text.casefold()) if not unicodedata.combining(c))


@click.group()
def cli():
    """Consulta precios de carburantes publicados por el ministerio."""


@cli.command()
@click.option("--province", type=click.IntRange(1, 52), required=True, help="Identificador de provincia del servicio.")
@click.option("--municipality", help="Nombre del municipio.")
@click.option("--fuel", type=click.Choice(FUELS), default="gasolina95", show_default=True)
@click.option("--limit", type=click.IntRange(1, 250), default=10, show_default=True)
@click.option("--input", "source_file", type=input_file, help="Lee una copia JSON de la API guardada en el equipo.")
@json_option
def prices(province, municipality, fuel, limit, source_file, as_json):
    """Ordena las estaciones por el precio publicado por litro."""
    if source_file:
        try:
            with source_file.open(encoding="utf-8-sig") as stream:
                payload = json.load(stream)
        except (OSError, ValueError) as exc:
            raise click.ClickException("No se pudo leer la copia JSON de precios.") from exc
    else:
        payload = public_json(f"{BASE}/EstacionesTerrestres/FiltroProvincia/{province:02d}")
    try:
        stations = payload["ListaEESSPrecio"]
    except (TypeError, KeyError) as exc:
        raise click.ClickException("El servicio no devolvió una lista de estaciones.") from exc
    if not isinstance(stations, list):
        raise click.ClickException("El servicio no devolvió una lista de estaciones.")
    rows = []
    for value in stations:
        if not isinstance(value, dict):
            continue
        if source_file and str(value.get("IDProvincia", "")).strip().zfill(2) != f"{province:02d}":
            continue
        if municipality and normalize(str(value.get("Municipio") or "").strip()) != normalize(municipality.strip()):
            continue
        raw = str(value.get(FUELS[fuel], "")).strip().replace(",", ".")
        if not raw or not raw.replace(".", "", 1).isdigit() or not raw.isascii():
            continue
        price = Decimal(raw)
        rows.append((price, {
            "station": value.get("Rótulo"), "address": value.get("Dirección"),
            "municipality": value.get("Municipio"), "euros_per_litre": format(price, "f"),
        }))
    ranked = [row for _, row in sorted(rows, key=lambda pair: pair[0])[:limit]]
    if as_json:
        emit({"fuel": fuel, "published_at": payload.get("Fecha"), "stations": ranked}, True)
    else:
        if payload.get("Fecha"):
            click.echo(f"Publicación  {payload['Fecha']}")
        emit(ranked, False)
