"""Prepare manual searches in the EU Safety Gate portal."""
import click
from duck_core import emit, json_option
BASE="https://ec.europa.eu/safety-gate-alerts/screen/webReport"
@click.command()
@click.argument("query")
@click.option("--open", "open_browser", is_flag=True, help="Open the official portal to enter a search.")
@json_option
def cli(query,open_browser,as_json):
    """Return the official portal and the term to enter manually."""
    if open_browser: click.launch(BASE)
    emit({"query":query,"url":BASE,"search_mode":"manual_en_portal","source":BASE},as_json)
cli.help="Prepare a manual search of official EU safety alerts."
