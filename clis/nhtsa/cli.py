"""Decode a VIN using the official NHTSA vPIC API."""
import click
from duck_core import emit, json_option, public_json
BASE = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValuesExtended"
@click.group()
def cli(): """Decode VINs with the public NHTSA service."""
@cli.command()
@click.argument("vin")
@click.option("--year", type=click.IntRange(1980, 2100), help="Model year, if known.")
@json_option
def decode(vin, year, as_json):
    """Decode a VIN; vehicles not registered in the U.S. may have limited data."""
    value=vin.strip().upper()
    if len(value) != 17 or any(c not in "0123456789ABCDEFGHJKLMNPRSTUVWXYZ" for c in value):
        raise click.BadParameter("VIN must contain 17 valid characters.", param_hint="VIN")
    url=f"{BASE}/{value}?format=json"+(f"&modelyear={year}" if year else "")
    payload=public_json(url)
    results=payload.get("Results") if isinstance(payload,dict) else None
    if not isinstance(results,list): raise click.ClickException("Unexpected vPIC response.")
    first=results[0] if results and isinstance(results[0],dict) else {}
    if "Variable" in first:
        decoded={str(r.get("Variable")):r.get("Value") for r in results if isinstance(r,dict) and r.get("Value") not in (None,"")}
    else:
        decoded={str(k):v for k,v in first.items() if v not in (None,"") and k not in {"ErrorCode","ErrorText","AdditionalErrorText"}}
    emit({"vin":value,"model_year":year,"decoded":decoded,"source":"NHTSA vPIC"},as_json)
