"""Build searches for the official Tenders Electronic Daily portal."""
import click
from duck_core import emit, json_option
BASE="https://ted.europa.eu/en/search/result"
@click.group()
def cli(): """Prepara b?squedas manuales en TED Europa."""
@cli.command()
@click.argument("query")
@click.option("--country", help="C?digo de pa?s opcional, por ejemplo ES.")
@click.option("--open", "open_browser", is_flag=True)
@json_option
def search(query,country,open_browser,as_json):
    """Construye un enlace de b?squeda; los filtros finales se revisan en TED."""
    url=BASE
    if open_browser: click.launch(url)
    emit({"query":query,"country":country,"url":url,"search_mode":"manual_en_portal","source":BASE},as_json)
