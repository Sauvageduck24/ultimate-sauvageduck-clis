"""Estimate property yields from locally supplied assumptions."""
import csv
from pathlib import Path
from decimal import Decimal,InvalidOperation
import click
from duck_core import emit
FIELDS=("property","purchase_price_eur","monthly_rent_eur","vacancy_percent","monthly_expenses_eur","annual_maintenance_eur","annual_tax_eur")
@click.command()
@click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
@click.option("--json","as_json",is_flag=True,help="JSON output.")
def cli(file,as_json):
    """Calculate gross and estimated net rental yield for local CSV rows."""
    try:
        with file.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            if not set(FIELDS).issubset(reader.fieldnames or []): raise click.ClickException("CSV requires property,purchase_price_eur,monthly_rent_eur,vacancy_percent,monthly_expenses_eur,annual_maintenance_eur,annual_tax_eur columns.")
            results=[]
            for i,row in enumerate(reader,2):
                try:
                    price,rent,vacancy,expenses,maintenance,tax=(Decimal((row[k] or "").replace(",",".")) for k in FIELDS[1:])
                    if any(not x.is_finite() or x<0 for x in (price,rent,vacancy,expenses,maintenance,tax)) or not price or vacancy>100:raise ValueError
                except (InvalidOperation,ValueError) as exc:raise click.ClickException(f"Line {i}: invalid non-negative values or vacancy above 100%.") from exc
                annual_rent=rent*12*(1-vacancy/100); annual_cost=expenses*12+maintenance+tax; net=annual_rent-annual_cost
                results.append({"property":row["property"],"gross_yield_percent":str((rent*12/price*100).quantize(Decimal("0.01"))),"estimated_net_yield_percent":str((net/price*100).quantize(Decimal("0.01"))),"estimated_annual_net_eur":str(net.quantize(Decimal("0.01")))})
    except click.ClickException:raise
    except (OSError,UnicodeError,csv.Error) as exc:raise click.ClickException("Could not read UTF-8 property CSV.") from exc
    emit({"properties":results,"count":len(results),"note":"Illustrative estimates from supplied assumptions only; excludes financing, transaction costs, legal/tax advice, and unlisted risks."},as_json)
cli.help="Estimate local property yields from user-provided assumptions."
