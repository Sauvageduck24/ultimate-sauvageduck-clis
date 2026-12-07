"""Sum user-provided workshop estimate line items."""
import csv
from decimal import Decimal,InvalidOperation
import click
from duck_core import emit,input_file,json_option
@click.command()
@click.argument("file",type=input_file)
@json_option
def cli(file,as_json):
    """Lee description,quantity,unit_eur,vat_pct; no afirma que un presupuesto sea justo."""
    total=Decimal("0"); lines=[]
    try:
        with file.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            required={"description","quantity","unit_eur","vat_pct"}
            if not required.issubset(reader.fieldnames or []): raise click.ClickException("CSV requiere description,quantity,unit_eur,vat_pct.")
            for no,row in enumerate(reader,2):
                try:
                    qty=Decimal(row["quantity"].replace(",",".")); unit=Decimal(row["unit_eur"].replace(",",".")); vat=Decimal(row["vat_pct"].replace(",","."))
                    if not all(x.is_finite() for x in (qty,unit,vat)) or qty<=0 or unit<0 or not 0<=vat<=100: raise ValueError
                except (ValueError,InvalidOperation,AttributeError) as exc: raise click.ClickException(f"Fila {no}: valores num?ricos inv?lidos.") from exc
                gross=qty*unit*(1+vat/100); total+=gross
                lines.append({"description":row["description"],"subtotal_eur":str(qty*unit),"vat_pct":str(vat),"total_eur":str(gross)})
    except (OSError,UnicodeError,csv.Error) as exc: raise click.ClickException("No se pudo leer el CSV UTF-8.") from exc
    emit({"lines":lines,"total_eur":str(total)},as_json)
cli.help="Calcula un total orientativo de l?neas de presupuesto de taller."
