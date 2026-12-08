"""Shared, privacy-conscious helpers for local business CSV exports."""
import csv
from decimal import Decimal,InvalidOperation
from pathlib import Path
from urllib.parse import quote_plus
import click
from duck_core import emit

def make_cli(slug,label,domain):
 @click.group(help=f"Search {label} documentation and summarize local CSV exports.")
 def cli(): pass
 @cli.command()
 @click.argument("query")
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def search(query,as_json):
  """Prepare a public vendor-domain search."""
  from urllib.parse import quote_plus
  emit({"tool":slug,"query":query,"search_url":"https://www.google.com/search?q="+quote_plus(f"site:{domain} {query}"),"mode":"manual_documentation_search"},as_json)
 @cli.command()
 @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
 @click.option("--amount-column",required=True,help="Name of a numeric CSV column to total.")
 @click.option("--status-column",help="Optional status column to count.")
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def summarize(file,amount_column,status_column,as_json):
  """Summarize local business CSV without printing its personal data."""
  try:
   with file.open(encoding="utf-8-sig",newline="") as stream:
    reader=csv.DictReader(stream)
    required={amount_column}|({status_column} if status_column else set())
    if not required.issubset(reader.fieldnames or []):raise click.ClickException("Requested column is missing from CSV.")
    total=Decimal(0);count=0;statuses={}
    for number,row in enumerate(reader,2):
     try: value=Decimal((row.get(amount_column) or "").replace(",","."))
     except (InvalidOperation,AttributeError) as exc:raise click.ClickException(f"Line {number}: amount is not numeric.") from exc
     if not value.is_finite():raise click.ClickException(f"Line {number}: amount is not finite.")
     total+=value;count+=1
     if status_column:
      status=(row.get(status_column) or "").strip() or "(blank)";statuses[status]=statuses.get(status,0)+1
  except click.ClickException:raise
  except (OSError,UnicodeError,csv.Error) as exc:raise click.ClickException("Could not read UTF-8 CSV.") from exc
  emit({"tool":slug,"file":file.name,"row_count":count,"amount_column":amount_column,"amount_total":str(total),"status_counts":statuses,"note":"Local aggregate only; row contents are not displayed or uploaded."},as_json)
 cli.help=f"Read-only local exports and public documentation search for {label}."
 return cli
