"""Estimate net proceeds from user-provided resale figures."""
import csv
from pathlib import Path
from decimal import Decimal,InvalidOperation
import click
from duck_core import emit
FIELDS=("item","buy_price_eur","shipping_in_eur","sell_price_eur","shipping_out_eur","fee_percent")
@click.command()
@click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
@click.option("--json","as_json",is_flag=True,help="JSON output.")
def cli(file,as_json):
    """Calculate gross margin and estimated net profit from a local CSV."""
    try:
        with file.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            if not set(FIELDS).issubset(reader.fieldnames or []): raise click.ClickException("CSV requires item,buy_price_eur,shipping_in_eur,sell_price_eur,shipping_out_eur,fee_percent columns.")
            rows=[]
            for i,row in enumerate(reader,2):
                try:
                    buy,shipin,sell,shipout,fee=(Decimal((row[k] or "").replace(",",".")) for k in FIELDS[1:])
                    if any(not x.is_finite() or x<0 for x in (buy,shipin,sell,shipout,fee)) or fee>100: raise ValueError
                except (InvalidOperation,ValueError) as exc: raise click.ClickException(f"Line {i}: costs must be non-negative and fee_percent at most 100.") from exc
                cost=buy+shipin; profit=sell*(1-fee/100)-shipout-cost
                rows.append({"item":row["item"],"cost_eur":str(cost),"net_profit_eur":str(profit.quantize(Decimal("0.01"))),"margin_percent":str((profit/sell*100).quantize(Decimal("0.01"))) if sell else None})
    except click.ClickException: raise
    except (OSError,UnicodeError,csv.Error) as exc: raise click.ClickException("Could not read UTF-8 input CSV.") from exc
    rows.sort(key=lambda r:Decimal(r["net_profit_eur"]),reverse=True)
    emit({"items":rows,"count":len(rows),"note":"Estimate uses only supplied figures; taxes, returns, platform rules, and other costs may apply."},as_json)
cli.help="Estimate local resale economics from user-provided costs and fees."
