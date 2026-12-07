"""Open the official Spanish open-data catalogue search for DGT datasets."""
import click
from urllib.parse import quote_plus
from duck_core import emit, json_option
@click.group()
def cli(): """Search DGT datasets in the national catalog."""
@cli.command()
@click.argument("query")
@click.option("--open", "open_browser", is_flag=True, help="Open the catalog in your browser.")
@json_option
def search(query,open_browser,as_json):
    """Open the public catalog; review the query and data manually."""
    url="https://datos.gob.es/es/catalogo?q="+quote_plus("DGT "+query.strip())
    if open_browser: click.launch(url)
    emit({"query":query,"url":url,"source":"https://datos.gob.es/"},as_json)
