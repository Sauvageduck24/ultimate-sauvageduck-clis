"""Build searches for the official Andalusian gazette."""
import click
from urllib.parse import quote_plus
from duck_core import emit, json_option
BASE="https://www.juntadeandalucia.es/eboja.html"
@click.group()
def cli(): """Prepara b?squedas p?blicas del BOJA."""
@cli.command()
@click.argument("query")
@click.option("--open", "open_browser", is_flag=True)
@json_option
def search(query,open_browser,as_json):
    """Enlaza al portal oficial con el t?rmino preparado para b?squeda manual."""
    url=BASE
    if open_browser: click.launch(url)
    emit({"query":query,"url":url,"search_mode":"manual_en_portal","source":BASE},as_json)
