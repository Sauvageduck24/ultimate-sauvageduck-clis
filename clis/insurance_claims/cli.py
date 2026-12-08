"""Prepare and validate local insurance claim checklists without submission."""
import csv
from pathlib import Path

import click

from duck_core import emit

REQUIRED = ("claim_id", "document", "status")
BASE_DOCUMENTS = ("policy", "incident_report", "photos", "invoices", "correspondence")
STATUSES = {"pending", "received", "not_applicable"}


@click.group()
def cli():
    """Validate a user-maintained claim checklist locally; never submits a claim."""


@cli.command()
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def template(as_json):
    """Print a CSV header and suggested document checklist."""
    rows = [{"claim_id": "", "document": item, "status": "pending"} for item in BASE_DOCUMENTS]
    if as_json:
        emit({"columns": REQUIRED, "rows": rows, "statuses": sorted(STATUSES)}, True)
    else:
        writer = csv.DictWriter(click.get_text_stream("stdout"), fieldnames=REQUIRED, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


@cli.command()
@click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path))
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def validate(file, as_json):
    """Check a local checklist for required documents and valid statuses."""
    try:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if not set(REQUIRED).issubset(reader.fieldnames or []):
                raise click.ClickException("CSV requires claim_id,document,status columns.")
            rows = list(reader)
    except click.ClickException:
        raise
    except (OSError, UnicodeError, csv.Error) as exc:
        raise click.ClickException("Could not read the UTF-8 CSV file.") from exc
    invalid = [{"row": i, "reason": "empty claim_id, document, or status"} for i, row in enumerate(rows, 2)
               if not all((row.get(key) or "").strip() for key in REQUIRED)]
    invalid += [{"row": i, "reason": "unknown status"} for i, row in enumerate(rows, 2)
                if (row.get("status") or "").strip().casefold() not in STATUSES]
    present = {row["document"].strip().casefold() for row in rows if row.get("document")}
    missing = [item for item in BASE_DOCUMENTS if item not in present]
    data = {"file": file.name, "valid": not invalid, "row_count": len(rows),
            "missing_suggested_documents": missing, "issues": invalid,
            "note": "Local checklist only; no claim or document is sent to an insurer."}
    emit(data, as_json)
    if invalid:
        raise click.ClickException("Checklist contains invalid rows.")


cli.help = "Prepare or validate a local insurance claim checklist."
