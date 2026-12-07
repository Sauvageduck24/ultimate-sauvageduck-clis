"""Search public EV charging locations using the documented Open Charge Map API."""
import os
import click
from duck_core import emit, json_option, public_json
BASE="https://api.openchargemap.io/v3/poi/"
@click.group()
def cli(): """Consulta puntos p?blicos de recarga en Open Charge Map."""
@cli.command()
@click.option("--country", default="ES", show_default=True, help="C?digo ISO 3166-1 alfa-2.")
@click.option("--city", help="Filtra por texto del municipio.")
@click.option("--limit", type=click.IntRange(1,100), default=20, show_default=True)
@click.option("--api-key", envvar="OPENCHARGEMAP_API_KEY", help="Clave propia; tambi?n admite OPENCHARGEMAP_API_KEY.")
@json_option
def search(country,city,limit,api_key,as_json):
    """Lista ubicaciones; respeta la pol?tica de uso y evita consultas repetitivas."""
    if not api_key: raise click.ClickException("Configura OPENCHARGEMAP_API_KEY desde tu cuenta de Open Charge Map.")
    params={"output":"json","countrycode":country.upper(),"maxresults":limit,"compact":"true","verbose":"false"}
    if city: params["city"]=city
    data=public_json(BASE,params=params,headers={"X-API-Key":api_key,"User-Agent":"ultimate-sauvageduck-clis/0.4"})
    if not isinstance(data,list): raise click.ClickException("Respuesta Open Charge Map inesperada.")
    emit({"count":len(data),"locations":data,"attribution":"Open Charge Map; revisa licencias/proveedores de cada resultado"},as_json)
