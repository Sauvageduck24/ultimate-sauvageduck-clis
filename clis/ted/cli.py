"""Build searches for the official Tenders Electronic Daily portal."""
import click
from duck_core import emit, json_option
BASE="https://ted.europa.eu/en/search/result"
@click.group()
def cli(): """Prepare manual searches in TED Europe."""
@cli.command()
@click.argument("query")
@click.option("--open", "open_browser", is_flag=True)
@json_option
def search(query,open_browser,as_json):
    """Build a link to TED; complete filters there."""
    url=BASE
    if open_browser: click.launch(url)
    emit({"query":query,"url":url,"search_mode":"manual_en_portal","source":BASE},as_json)
