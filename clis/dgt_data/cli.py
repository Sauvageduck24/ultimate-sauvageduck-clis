"""Open the official Spanish open-data catalogue search for DGT datasets."""
import click
from urllib.parse import quote_plus
from duck_core import emit, json_option
@click.group()
def cli(): """Busca conjuntos de datos DGT en el cat?logo estatal."""
@cli.command()
@click.argument("query")
@click.option("--open", "open_browser", is_flag=True, help="Abre el cat?logo en el navegador.")
@json_option
def search(query,open_browser,as_json):
    """Abre el cat?logo p?blico; confirma manualmente la consulta y sus datos."""
    url="https://datos.gob.es/es/catalogo?q="+quote_plus("DGT "+query.strip())
    if open_browser: click.launch(url)
    emit({"query":query,"url":url,"source":"https://datos.gob.es/"},as_json)
