"""Record and report user-provided product price snapshots locally."""
import csv
from pathlib import Path
from datetime import date
import click
from duck_core import emit
FIELDS=("product","seller","price_eur","date")
@click.group()
def cli(): """Maintain a local CSV of manually observed prices."""
@cli.command()
@click.argument("file",type=click.Path(path_type=Path))
@click.argument("product")
@click.argument("seller")
@click.argument("price",type=click.FloatRange(min=0))
@click.option("--date", "observed", help="Observation date (YYYY-MM-DD); defaults to today.")
def record(file,product,seller,price,observed):
    """Append one manually observed price to a local history CSV."""
    day=observed or date.today().isoformat()
    try: date.fromisoformat(day)
    except ValueError as exc: raise click.BadParameter("Date must use YYYY-MM-DD.",param_hint="--date") from exc
    exists=file.exists()
    try:
        with file.open("a",encoding="utf-8",newline="") as stream:
            writer=csv.DictWriter(stream,fieldnames=FIELDS,lineterminator="\n")
            if not exists or file.stat().st_size==0: writer.writeheader()
            writer.writerow({"product":product,"seller":seller,"price_eur":f"{price:.2f}","date":day})
    except OSError as exc: raise click.ClickException("Could not append to local history file.") from exc
    click.echo(f"Recorded {product} at EUR {price:.2f} on {day}.")
@cli.command()
@click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
@click.argument("product")
@click.option("--json","as_json",is_flag=True,help="JSON output.")
def show(file,product,as_json):
    """Show observations for one product ordered by date."""
    try:
        with file.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            if not set(FIELDS).issubset(reader.fieldnames or []): raise click.ClickException("CSV requires product,seller,price_eur,date columns.")
            rows=[r for r in reader if (r.get("product") or "").casefold()==product.casefold()]
    except (OSError,UnicodeError,csv.Error) as exc: raise click.ClickException("Could not read UTF-8 price history.") from exc
    rows.sort(key=lambda r:r["date"])
    emit({"product":product,"observations":rows,"count":len(rows),"source":"user-entered local observations"},as_json)
cli.help="Record and inspect local user-entered price observations."
