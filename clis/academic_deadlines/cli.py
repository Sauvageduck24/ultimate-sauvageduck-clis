"""Combine academic deadlines from local CSV files."""

import click

from duck_core import dated_rows, date_options, emit, input_file, json_option


@click.group()
def cli():
    """Unifica entregas académicas a partir de archivos propios."""


@cli.command()
@click.argument("files", nargs=-1, type=input_file, required=True)
@date_options
@json_option
def upcoming(files, start, days, as_json):
    """Combina los plazos, elimina duplicados y ordena por fecha."""
    rows = dated_rows(files, "title", "due_date", start, days, source_key="course")
    emit([{"title": label, "due_date": day.isoformat(), "course": source}
          for day, label, source in rows], as_json)
