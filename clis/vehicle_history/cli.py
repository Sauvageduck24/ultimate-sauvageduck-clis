"""Read and validate a user-owned vehicle history CSV."""
import csv
from datetime import date
import click
from duck_core import emit, input_file, json_option
@click.command()
@click.argument("file",type=input_file)
@json_option
def cli(file,as_json):
    """Read date, odometer_km, and description columns; no external history is queried."""
    try:
        with file.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            if not {"date","odometer_km","description"}.issubset(reader.fieldnames or []): raise click.ClickException("CSV requires date,odometer_km,description.")
            rows=[]; previous=-1
            for line,row in enumerate(reader,2):
                try: day=date.fromisoformat(row["date"]); km=int(row["odometer_km"])
                except (ValueError,TypeError) as exc: raise click.ClickException(f"Line {line}: date must use YYYY-MM-DD and odometer must be an integer.") from exc
                if km<0 or km<previous: raise click.ClickException(f"Line {line}: odometer must be non-negative and must not decrease.")
                if not row["description"].strip(): raise click.ClickException(f"Line {line}: description cannot be empty.")
                previous=km; rows.append({"date":day.isoformat(),"odometer_km":km,"description":row["description"].strip()})
    except (OSError,UnicodeError,csv.Error) as exc: raise click.ClickException("Could not read the UTF-8 CSV.") from exc
    emit({"count":len(rows),"events":rows},as_json)
cli.help="Validate a vehicle history in a local CSV file."
