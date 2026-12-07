"""Prepare manual searches in the EU Safety Gate portal."""
import click
from duck_core import emit, json_option
BASE="https://ec.europa.eu/safety-gate-alerts/screen/webReport"
@click.command()
@click.argument("query")
@click.option("--open", "open_browser", is_flag=True, help="Abre el portal oficial para introducir la b?squeda.")
@json_option
def cli(query,open_browser,as_json):
    """Devuelve el portal oficial y el t?rmino para completar la b?squeda manualmente."""
    if open_browser: click.launch(BASE)
    emit({"query":query,"url":BASE,"search_mode":"manual_en_portal","source":BASE},as_json)
cli.help="Prepara una b?squeda manual en alertas oficiales de seguridad de la UE."
