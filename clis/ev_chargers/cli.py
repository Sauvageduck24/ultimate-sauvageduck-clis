"""Search public EV charging locations using the documented Open Charge Map API."""
import os
import click
from duck_core import emit, json_option, public_json
BASE="https://api.openchargemap.io/v3/poi/"
@click.group()
def cli(): """Search public charging locations in Open Charge Map."""
@cli.command()
@click.option("--country", default="ES", show_default=True, help="ISO 3166-1 alpha-2 country code.")
@click.option("--city", help="Filter by city name.")
@click.option("--limit", type=click.IntRange(1,100), default=20, show_default=True)
@click.option("--api-key", envvar="OPENCHARGEMAP_API_KEY", help="Your API key; can also use OPENCHARGEMAP_API_KEY.")
@json_option
def search(country,city,limit,api_key,as_json):
    """List locations. Respect the fair-use policy and avoid duplicate queries."""
    if not api_key: raise click.ClickException("Set OPENCHARGEMAP_API_KEY using your Open Charge Map account.")
    params={"output":"json","countrycode":country.upper(),"maxresults":limit,"compact":"true","verbose":"false"}
    if city: params["city"]=city
    data=public_json(BASE,params=params,headers={"X-API-Key":api_key,"User-Agent":"ultimate-sauvageduck-clis/0.4"})
    if not isinstance(data,list): raise click.ClickException("Unexpected Open Charge Map response.")
    emit({"count":len(data),"locations":data,"attribution":"Open Charge Map; check each result provider and license"},as_json)
