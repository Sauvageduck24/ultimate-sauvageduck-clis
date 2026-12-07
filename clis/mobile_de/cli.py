"""Open mobile.de in Spanish and add up quoted import costs."""

import click

from duck_core import decimal_field, emit, json_option, open_link, open_option


@click.group()
def cli():
    """Consulta mobile.de y suma los costes que ya conoces."""


@cli.command()
@open_option
@json_option
def browse(open_browser, as_json):
    """Genera el enlace a la versión española de mobile.de."""
    open_link("https://www.mobile.de/es", as_json, open_browser)


@cli.command()
@click.option("--price", required=True, help="Precio del vehículo en euros.")
@click.option("--transport", required=True, help="Presupuesto de transporte en euros.")
@click.option("--fees", required=True, help="Otros costes ya conocidos, en euros.")
@json_option
def estimate(price, transport, fees, as_json):
    """Suma los tres importes facilitados sin calcular tasas ni impuestos."""
    values = {f"{key}_eur": decimal_field(value, key, None)
              for key, value in (("price", price), ("transport", transport), ("fees", fees))}
    total = sum(values.values())
    emit({key: format(value, "f") for key, value in {**values, "total_eur": total}.items()}, as_json)
