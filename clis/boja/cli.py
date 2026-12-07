"""Build searches for the official Andalusian gazette."""
import click
from urllib.parse import quote_plus
from duck_core import emit, json_option
BASE="https://www.juntadeandalucia.es/eboja.html"
@click.group()
def cli(): """Prepare public searches in the Andalusian gazette."""
@cli.command()
@click.argument("query")
@click.option("--open", "open_browser", is_flag=True)
@json_option
def search(query,open_browser,as_json):
    """Link to the official portal and provide a term for manual search."""
    url=BASE
    if open_browser: click.launch(url)
    emit({"query":query,"url":url,"search_mode":"manual_en_portal","source":BASE},as_json)
