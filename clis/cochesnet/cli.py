"""Prepare manual searches and summarize privately supplied vehicle prices."""

from statistics import median

import click

from duck_core import csv_rows, decimal_field, emit, input_file, json_option, open_link, open_option, url_segment


@click.group()
def cli():
    """Abre búsquedas de Coches.net y resume muestras locales de precios."""


@cli.command()
@click.argument("make")
@click.argument("model")
@click.option("--province", help="Identificador de provincia que usa Coches.net.")
@open_option
@json_option
def browse(make, model, province, open_browser, as_json):
    """Prepara un enlace al catálogo de segunda mano."""
    make, model = url_segment(make), url_segment(model)
    region = f"{url_segment(province)}/" if province is not None else ""
    open_link(f"https://www.coches.net/{make}/{model}/segunda-mano/{region}",
              as_json, open_browser, make=make, model=model)


@cli.command()
@click.argument("file", type=input_file)
@json_option
def stats(file, as_json):
    """Resume el precio de los vehículos de un CSV propio."""
    prices = [decimal_field(row["price_eur"], "price_eur", line)
              for line, row in csv_rows(file, ("price_eur",))]
    output = {"count": len(prices), "min_eur": None, "median_eur": None, "max_eur": None}
    if prices:
        output.update(min_eur=format(min(prices), "f"), median_eur=format(median(prices), "f"),
                      max_eur=format(max(prices), "f"))
    emit(output, as_json)
