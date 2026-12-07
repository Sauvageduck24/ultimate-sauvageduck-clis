"""Unify manual OEM links and compare known part costs."""

import click

from clis.autodoc.cli import canonical, catalog_url as autodoc_url
from clis.ovoko.cli import catalog_url as ovoko_url
from clis.partsouq.cli import part_url as partsouq_url
from clis.realoem.cli import part_url as realoem_url
from duck_core import csv_rows, decimal_field, emit, input_file, json_option

PROVIDERS = {
    "autodoc": autodoc_url,
    "ovoko": lambda oem: ovoko_url(oem, exact=True),
    "partsouq": partsouq_url,
    "realoem": realoem_url,
}


@click.group()
def cli():
    """Consulta por OEM en varios catálogos y compara costes propios."""


@cli.command()
@click.option("--oem", required=True)
@click.option("--provider", type=click.Choice(PROVIDERS), multiple=True)
@json_option
def search(oem, provider, as_json):
    """Devuelve enlaces para una referencia OEM común."""
    reference = canonical(oem)
    selected = provider or ("autodoc", "ovoko", "partsouq")
    emit([{"provider": name, "oem": reference, "url": PROVIDERS[name](reference)}
          for name in dict.fromkeys(selected)], as_json)


@cli.command()
@click.argument("file", type=input_file)
@click.option("--oem", required=True, help="Referencia que se desea comparar.")
@json_option
def compare(file, oem, as_json):
    """Ordena ofertas aportadas por su coste total para una referencia."""
    reference = canonical(oem)
    offers = []
    for line, row in csv_rows(file, ("provider", "oem", "part_eur", "shipping_eur")):
        if canonical(row["oem"]) != reference:
            continue
        part = decimal_field(row["part_eur"], "part_eur", line)
        shipping = decimal_field(row["shipping_eur"], "shipping_eur", line)
        offers.append((part + shipping, {"provider": row["provider"], "oem": reference,
                                         "total_eur": format(part + shipping, "f")}))
    emit([row for _, row in sorted(offers, key=lambda pair: pair[0])], as_json)
