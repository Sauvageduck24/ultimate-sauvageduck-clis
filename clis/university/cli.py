"""Combine local academic deadlines and forward read-only Moodle queries."""
import csv
import shutil
import subprocess
from datetime import date
from pathlib import Path
import click
from duck_core import emit


@click.group()
def cli():
    """Unify local academic deadlines and authorized read-only Moodle queries."""


@cli.command()
@click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path))
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def deadlines(file, as_json):
    """List future deadlines from a local CSV (title,due_date,course)."""
    try:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if not {"title", "due_date", "course"}.issubset(reader.fieldnames or []):
                raise click.ClickException("CSV requires title,due_date,course columns.")
            rows = []
            for number, row in enumerate(reader, 2):
                try:
                    due = date.fromisoformat(row["due_date"].strip())
                except ValueError as exc:
                    raise click.ClickException(f"Line {number}: due_date must use YYYY-MM-DD.") from exc
                if due >= date.today():
                    rows.append({"title": row["title"], "due_date": due.isoformat(), "course": row["course"]})
    except click.ClickException:
        raise
    except (OSError, UnicodeError, csv.Error) as exc:
        raise click.ClickException("Could not read UTF-8 deadline CSV.") from exc
    rows.sort(key=lambda row: row["due_date"])
    emit(rows, as_json)


@cli.command("moodle")
@click.argument("operation")
@click.argument("args", nargs=-1, type=click.UNPROCESSED)
def moodle(operation, args):
    """Forward an allowlisted read-only Moodle operation to CLI-CV-UMA."""
    from clis.moodle_agent.cli import READ_ONLY
    executable = shutil.which("uma")
    if not executable:
        raise click.ClickException("Install CLI-CV-UMA from clis/uma/upstream/agent-harness first.")
    if operation not in READ_ONLY:
        raise click.ClickException("Operation is not in the read-only allowlist.")
    result = subprocess.run([executable, "--json", operation, *args], capture_output=True, text=True,
                            encoding="utf-8", errors="replace", check=False)
    if result.stdout:
        click.echo(result.stdout, nl=not result.stdout.endswith("\n"))
    if result.stderr:
        click.echo(result.stderr.rstrip(), err=True)
    if result.returncode:
        raise click.exceptions.Exit(result.returncode)


cli.help = "Unify local academic deadlines and read-only Moodle queries."
