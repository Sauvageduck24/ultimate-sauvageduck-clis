"""Rank locally supplied tender opportunities by keyword and deadline."""
import csv
from pathlib import Path
from datetime import date
import click
from duck_core import emit
FIELDS=("tender_id","title","deadline","estimated_value_eur","keywords","eligibility_confirmed")
@click.command()
@click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
@click.option("--keyword","keywords",multiple=True,help="Boost rows containing this term; repeatable.")
@click.option("--include-expired",is_flag=True,help="Include opportunities with past deadlines.")
@click.option("--json","as_json",is_flag=True,help="JSON output.")
def cli(file,keywords,include_expired,as_json):
    """Filter and rank a local tender CSV; does not fetch or submit bids."""
    today=date.today().isoformat()
    try:
        with file.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            if not set(FIELDS).issubset(reader.fieldnames or []):raise click.ClickException("CSV requires tender_id,title,deadline,estimated_value_eur,keywords,eligibility_confirmed columns.")
            rows=[]
            for i,row in enumerate(reader,2):
                try: deadline=date.fromisoformat(row["deadline"].strip()); value=float(row["estimated_value_eur"])
                except (ValueError,AttributeError) as exc:raise click.ClickException(f"Line {i}: deadline must be YYYY-MM-DD and value numeric.") from exc
                expired=deadline.isoformat()<today
                if expired and not include_expired:continue
                terms=[term.casefold() for term in keywords]
                haystack=(row["title"]+" "+row["keywords"]).casefold()
                score=sum(1 for term in terms if term in haystack)+(2 if row["eligibility_confirmed"].strip().casefold() in {"yes","true","1"} else 0)
                rows.append({**row,"estimated_value_eur":value,"expired":expired,"eligibility_confirmed":row["eligibility_confirmed"].strip().casefold() in {"yes","true","1"},"keyword_score":score})
    except click.ClickException:raise
    except (OSError,UnicodeError,csv.Error) as exc:raise click.ClickException("Could not read UTF-8 tenders CSV.") from exc
    rows.sort(key=lambda r:(r["expired"],-r["keyword_score"],r["deadline"]))
    emit({"opportunities":rows,"count":len(rows),"note":"Local screening only; independently verify the tender, deadlines, eligibility, and requirements with the contracting authority."},as_json)
cli.help="Rank a local list of tenders without accessing portals or submitting bids."
