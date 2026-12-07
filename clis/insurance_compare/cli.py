"""Compare manually collected insurance offers without making a recommendation."""

import click

from duck_core import csv_rows, decimal_field, emit, input_file, json_option


def labels(value):
    return [label.strip() for label in value.split("|") if label.strip()]


@click.group()
def cli():
    """Compara primas, franquicias y exclusiones anotadas en tu propio CSV."""


@cli.command()
@click.argument("file", type=input_file)
@click.option("--require", "required", multiple=True, help="Coberturas a exigir literalmente.")
@click.option("--sort", "sort_by", type=click.Choice(["premium", "deductible"]), default="premium")
@json_option
def compare(file, required, sort_by, as_json):
    """Lista las ofertas que contienen todas las coberturas solicitadas."""
    required_set = {value.casefold().strip() for value in required if value.strip()}
    rows = []
    for line, row in csv_rows(file, ("provider", "annual_eur", "deductible_eur"), optional=("coverage", "exclusions")):
        premium = decimal_field(row["annual_eur"], "annual_eur", line)
        deductible = decimal_field(row["deductible_eur"], "deductible_eur", line)
        coverage = labels(row["coverage"])
        if not required_set.issubset({name.casefold() for name in coverage}):
            continue
        key = (premium, deductible) if sort_by == "premium" else (deductible, premium)
        rows.append((key, {"provider": row["provider"], "annual_eur": format(premium, "f"),
                           "deductible_eur": format(deductible, "f"), "coverage": coverage,
                           "exclusions": labels(row["exclusions"])}))
    emit([record for _, record in sorted(rows, key=lambda pair: pair[0])], as_json)
