"""Decode a VIN using the official NHTSA vPIC API."""
import click
from duck_core import emit, json_option, public_json
BASE = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValuesExtended"
@click.group()
def cli(): """Decodifica VIN con el servicio p?blico de NHTSA."""
@cli.command()
@click.argument("vin")
@click.option("--year", type=click.IntRange(1980, 2100), help="A?o del modelo, si se conoce.")
@json_option
def decode(vin, year, as_json):
    """Consulta un VIN; los veh?culos no registrados en EE.UU. pueden tener pocos datos."""
    value=vin.strip().upper()
    if len(value) != 17 or any(c not in "0123456789ABCDEFGHJKLMNPRSTUVWXYZ" for c in value):
        raise click.BadParameter("VIN debe tener 17 caracteres v?lidos.", param_hint="VIN")
    url=f"{BASE}/{value}?format=json"+(f"&modelyear={year}" if year else "")
    payload=public_json(url)
    results=payload.get("Results") if isinstance(payload,dict) else None
    if not isinstance(results,list): raise click.ClickException("Respuesta vPIC inesperada.")
    decoded={str(r.get("Variable")):r.get("Value") for r in results if isinstance(r,dict) and r.get("Value") not in (None,"")}
    emit({"vin":value,"model_year":year,"decoded":decoded,"source":"NHTSA vPIC"},as_json)
