"""List renewal and notice dates supplied in a local CSV."""

import click

from duck_core import dated_rows, date_options, emit, input_file, json_option


@click.group()
def cli():
    """Organiza fechas de renovación aportadas por el usuario."""


@cli.command()
@click.argument("file", type=input_file)
@date_options
@click.option("--kind", type=click.Choice(["renewal", "notice"]), default="renewal", show_default=True)
@json_option
def upcoming(file, start, days, kind, as_json):
    """Lista renovaciones o avisos que caen dentro de un intervalo."""
    key = "renewal_date" if kind == "renewal" else "notice_date"
    rows = dated_rows((file,), "policy", key, start, days)
    emit([{"policy": label, key: day.isoformat()} for day, label, _ in rows], as_json)
