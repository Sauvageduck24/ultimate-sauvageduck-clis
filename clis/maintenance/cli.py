"""Evaluate vehicle maintenance dates and odometer thresholds from a local plan."""

from datetime import date, timedelta
import re

import click

from duck_core import as_date, csv_rows, emit, input_file, json_option


def thresholds(row, line):
    due_date = row["due_date"]
    due_km = row["due_km"]
    if not due_date and not due_km:
        raise click.ClickException(f"Línea {line}: indica due_date, due_km o ambos.")
    try:
        day = date.fromisoformat(due_date) if due_date else None
        if due_km and not re.fullmatch(r"[0-9]{1,9}", due_km):
            raise ValueError
        km = int(due_km) if due_km else None
    except ValueError as exc:
        raise click.ClickException(f"Línea {line}: usa una fecha AAAA-MM-DD y un kilometraje entero.") from exc
    return day, km


@click.group()
def cli():
    """Revisa un plan de mantenimiento que ya tienes documentado."""


@cli.command()
@click.argument("file", type=input_file)
@click.option("--odometer", required=True, type=click.IntRange(0, 999999999))
@click.option("--on", "today", callback=as_date, default=lambda: date.today().isoformat())
@click.option("--days", type=click.IntRange(0, 366), default=30, show_default=True)
@click.option("--km-window", type=click.IntRange(0, 100000), default=1000, show_default=True)
@click.option("--all", "show_all", is_flag=True)
@json_option
def plan(file, odometer, today, days, km_window, show_all, as_json):
    """Distingue tareas vencidas, próximas y posteriores."""
    end = today + timedelta(days=min(days, (date.max - today).days))
    rows = []
    for line, row in csv_rows(file, ("task",), optional=("due_date", "due_km")):
        day, km = thresholds(row, line)
        if (day is not None and day <= today) or (km is not None and km <= odometer):
            status = "due"
        elif (day is not None and day <= end) or (km is not None and km <= odometer + km_window):
            status = "upcoming"
        else:
            status = "later"
        if show_all or status != "later":
            rows.append({"task": row["task"], "status": status, "due_date": day.isoformat() if day else None,
                         "due_km": km})
    priority = {"due": 0, "upcoming": 1, "later": 2}
    rows.sort(key=lambda row: (priority[row["status"]], row["due_date"] or "9999-12-31",
                               row["due_km"] if row["due_km"] is not None else float("inf")))
    emit(rows, as_json)
