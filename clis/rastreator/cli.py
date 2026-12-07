"""Open Rastreator manually and organize user-entered offers."""

import click

from duck_core import csv_rows, decimal_field, emit, input_file, json_option, open_link, open_option

PAGES = {
    "coche": "https://www.rastreator.com/seguros-de-coche",
    "seguros": "https://www.rastreator.com/seguros.aspx",
}


@click.group()
def cli():
    """Open the Rastreator comparison portal and sort your quotes."""


@cli.command()
@click.argument("category", type=click.Choice(PAGES), default="coche")
@open_option
@json_option
def browse(category, open_browser, as_json):
    """Generate a link to the comparison portal for manual use."""
    open_link(PAGES[category], as_json, open_browser, category=category)


@cli.command()
@click.argument("file", type=input_file)
@json_option
def compare(file, as_json):
    """Sort user-provided quotes by annual premium in euros."""
    entries = []
    for line, row in csv_rows(file, ("provider", "annual_eur")):
        premium = decimal_field(row["annual_eur"], "annual_eur", line)
        entries.append((premium, {
            "provider": row["provider"], "annual_eur": format(premium, "f"),
            "coverage": row.get("coverage") or None, "notes": row.get("notes") or None,
        }))
    emit([entry for _, entry in sorted(entries, key=lambda pair: pair[0])], as_json)
