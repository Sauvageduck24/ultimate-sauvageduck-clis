"""Compare local procurement quotes without placing orders."""
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
import click
from duck_core import emit

FIELDS = ("item", "supplier", "price_eur", "shipping_eur", "availability")


@click.command()
@click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path))
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def cli(file, as_json):
    """Rank user-supplied supplier quotes by landed cost."""
    try:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if not set(FIELDS).issubset(reader.fieldnames or []):
                raise click.ClickException("CSV requires item,supplier,price_eur,shipping_eur,availability columns.")
            rows = []
            for number, row in enumerate(reader, 2):
                try:
                    price = Decimal(row["price_eur"].replace(",", "."))
                    shipping = Decimal(row["shipping_eur"].replace(",", "."))
                    if not price.is_finite() or not shipping.is_finite() or price < 0 or shipping < 0:
                        raise ValueError
                except (InvalidOperation, ValueError, AttributeError) as exc:
                    raise click.ClickException(f"Line {number}: prices must be non-negative decimals.") from exc
                rows.append({"item": row["item"], "supplier": row["supplier"], "availability": row["availability"],
                             "price_eur": str(price), "shipping_eur": str(shipping), "landed_cost_eur": str(price + shipping)})
    except click.ClickException:
        raise
    except (OSError, UnicodeError, csv.Error) as exc:
        raise click.ClickException("Could not read UTF-8 quote CSV.") from exc
    rows.sort(key=lambda row: (row["item"].casefold(), Decimal(row["landed_cost_eur"])))
    emit({"offers": rows, "count": len(rows), "note": "Local quote comparison only; availability and vendor terms must be verified. No order is placed."}, as_json)


cli.help = "Compare local procurement quotes without placing orders."
