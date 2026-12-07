"""Prepare brand and model links for AutoScout24."""

import click

from duck_core import decimal_field, csv_rows, emit, input_file, json_option, open_link, open_option, url_segment


@click.group()
def cli():
    """Abre AutoScout24 y compara ofertas aportadas por el usuario."""


@cli.command()
@click.argument("make")
@click.argument("model")
@open_option
@json_option
def browse(make, model, open_browser, as_json):
    """Prepara un enlace al catálogo español por marca y modelo."""
    make, model = url_segment(make), url_segment(model)
    open_link(f"https://www.autoscout24.es/lst/{make}/{model}", as_json, open_browser, make=make, model=model)


@cli.command()
@click.argument("file", type=input_file)
@click.option("--country", help="Filtra por el código de país escrito en tu CSV.")
@json_option
def compare(file, country, as_json):
    """Ordena ofertas propias por precio en euros."""
    rows = []
    for line, row in csv_rows(file, ("label", "country", "price_eur")):
        if country and row["country"].casefold() != country.strip().casefold():
            continue
        price = decimal_field(row["price_eur"], "price_eur", line)
        rows.append((price, {"label": row["label"], "country": row["country"], "price_eur": format(price, "f")}))
    emit([record for _, record in sorted(rows, key=lambda pair: pair[0])], as_json)
