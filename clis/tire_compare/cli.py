"""Compare user-supplied tire quotes for a matching tire size."""
import csv
from decimal import Decimal,InvalidOperation
import click
from duck_core import emit,input_file,json_option
@click.command()
@click.argument("file",type=input_file)
@click.option("--size",required=True,help="Medida, por ejemplo 205/55R16.")
@click.option("--quantity",type=click.IntRange(1,20),default=4,show_default=True)
@json_option
def cli(file,size,quantity,as_json):
    """Filter user-provided offers by size,provider,unit_eur,shipping_eur; stores are not queried."""
    offers=[]
    try:
        with file.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            required={"size","provider","unit_eur","shipping_eur"}
            if not required.issubset(reader.fieldnames or []): raise click.ClickException("CSV requires size,provider,unit_eur,shipping_eur.")
            for no,row in enumerate(reader,2):
                if row["size"].strip().casefold()!=size.strip().casefold(): continue
                try:
                    unit=Decimal(row["unit_eur"].replace(",",".")); ship=Decimal(row["shipping_eur"].replace(",","."))
                    if not all(x.is_finite() for x in (unit,ship)) or unit<0 or ship<0: raise ValueError
                except (ValueError,InvalidOperation,AttributeError) as exc: raise click.ClickException(f"Fila {no}: invalid price.") from exc
                offers.append({"size":size,"provider":row["provider"].strip(),"unit_eur":str(unit),"shipping_eur":str(ship),"set_total_eur":str(unit*quantity+ship)})
    except (OSError,UnicodeError,csv.Error) as exc: raise click.ClickException("Could not read the UTF-8 CSV.") from exc
    emit(sorted(offers,key=lambda x:Decimal(x["set_total_eur"])),as_json)
cli.help="Compara ofertas de neum?ticos que ya tienes en un CSV."
