"""Inspect local OBD-II CSV logs without connecting to a vehicle."""
import csv
import re

import click

from duck_core import emit, input_file, json_option


@click.command()
@click.argument("file", type=input_file)
@json_option
def cli(file, as_json):
    """Summarize a CSV log and collect values that look like DTCs."""
    try:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if not reader.fieldnames:
                raise click.ClickException("CSV must include a header row.")
            rows = list(reader)
    except click.ClickException:
        raise
    except (OSError, UnicodeError, csv.Error) as exc:
        raise click.ClickException("Could not read the UTF-8 CSV file.") from exc
    codes = sorted({match.group(0).upper() for row in rows for value in row.values()
                    if value for match in re.finditer(r"\b[PBCU][0-3][0-9A-Fa-f]{3}\b", value)})
    emit({"file": file.name, "columns": reader.fieldnames, "row_count": len(rows),
          "dtc_codes": codes}, as_json)


cli.help = "Inspect a local OBD-II CSV log."
