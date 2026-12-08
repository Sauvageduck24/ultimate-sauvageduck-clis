"""Compare locally saved public appointment snapshots."""
import csv
from pathlib import Path
import click
from duck_core import emit

KEYS=("provider","station","date","time")
@click.group()
def cli(): """Compare user-saved ITV availability snapshots; no booking or website polling."""
@cli.command()
@click.argument("old",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
@click.argument("new",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
@click.option("--json","as_json",is_flag=True,help="JSON output.")
def diff(old,new,as_json):
    """Report appointment rows newly present in the newer local CSV."""
    def load(path):
        with path.open(encoding="utf-8-sig",newline="") as stream:
            reader=csv.DictReader(stream)
            if not set(KEYS).issubset(reader.fieldnames or []): raise click.ClickException("CSV requires provider,station,date,time columns.")
            return list(reader)
    try: before,after=load(old),load(new)
    except (OSError,UnicodeError,csv.Error) as exc: raise click.ClickException("Could not read UTF-8 snapshot CSV.") from exc
    old_keys={tuple((r.get(k) or "").strip().casefold() for k in KEYS) for r in before}
    new_rows=[{k:(r.get(k) or "").strip() for k in KEYS} for r in after if tuple((r.get(k) or "").strip().casefold() for k in KEYS) not in old_keys]
    emit({"new_appointments":new_rows,"count":len(new_rows),"note":"Local snapshot comparison only. No websites are polled and no appointments are booked."},as_json)
cli.help="Compare local ITV appointment snapshots."
