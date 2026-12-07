"""Prepare manual real estate searches and compare user-supplied data."""

from decimal import Decimal
import re

import click

from duck_core import csv_rows, decimal_field, emit, input_file, json_option, open_link, open_option

ROUTES = {"venta": "venta-viviendas", "alquiler": "alquiler-viviendas"}


@click.group()
def cli():
    """Prepara consultas de Idealista y compara tus propios datos."""


@cli.command()
@click.argument("operation", type=click.Choice(ROUTES))
@click.argument("location")
@open_option
@json_option
def browse(operation, location, open_browser, as_json):
    """Genera un enlace. Usa el identificador de zona de la URL oficial."""
    location = location.lower().strip()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", location):
        raise click.BadParameter("usa el identificador de zona de la URL oficial", param_hint="LOCATION")
    open_link(f"https://www.idealista.com/{ROUTES[operation]}/{location}/",
              as_json, open_browser, operation=operation, location=location)


@cli.command()
@click.argument("file", type=input_file)
@click.option("--sort", "sort_by", type=click.Choice(["price", "price-per-m2"]), default="price-per-m2")
@json_option
def compare(file, sort_by, as_json):
    """Calcula y ordena el precio por m² a partir de un CSV propio."""
    entries = []
    for line, row in csv_rows(file, ("label", "price_eur", "area_m2")):
        price = decimal_field(row["price_eur"], "price_eur", line)
        area = decimal_field(row["area_m2"], "area_m2", line, positive=True)
        ratio = price / area
        record = {"label": row["label"], "price_eur": format(price, "f"),
                  "area_m2": format(area, "f"), "price_eur_per_m2": format(ratio.quantize(Decimal("0.01")), "f")}
        entries.append((price if sort_by == "price" else ratio, record))
    emit([record for _, record in sorted(entries, key=lambda pair: pair[0])], as_json)
