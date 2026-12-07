"""Shared, read-only commands for public parts portals."""
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import quote_plus
import webbrowser

import click


def _emit(data, as_json):
    import json
    if as_json:
        click.echo(json.dumps(data, indent=2))
    elif isinstance(data, list):
        for row in data:
            click.echo("  ".join(f"{key}: {value}" for key, value in row.items()))
        if not data:
            click.echo("No matching offers.")
    else:
        for key, value in data.items():
            click.echo(f"{key}: {value}")


def make_cli(slug, label, domain, portal_url, account_note=None):
    @click.group(help=f"Read-only search links and local quote comparison for {label}.")
    def cli():
        pass

    @cli.command()
    @click.argument("query")
    @click.option("--open", "open_browser", is_flag=True, help="Open a domain-restricted web search.")
    @click.option("--json", "as_json", is_flag=True, help="JSON output.")
    def search(query, open_browser, as_json):
        """Prepare a public, domain-restricted search; no store data is scraped."""
        value = query.strip()
        if not value:
            raise click.UsageError("Search query cannot be empty.")
        url = "https://www.google.com/search?q=" + quote_plus(f"site:{domain} {value}")
        data = {"service": slug, "query": value, "mode": "manual_domain_search",
                "search_url": url, "portal_url": portal_url,
                "note": "Search results are indexed by Google; verify fitment and final price on the seller site."}
        if account_note:
            data["access_note"] = account_note
        if open_browser and not webbrowser.open(url):
            raise click.ClickException("Could not open the browser.")
        _emit(data, as_json)

    @cli.command()
    @click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path))
    @click.option("--reference", help="Keep rows matching this exact part reference.")
    @click.option("--json", "as_json", is_flag=True, help="JSON output.")
    def compare(file, reference, as_json):
        """Rank user-supplied quotes in CSV; this does not query the seller."""
        required = {"reference", "seller", "price_eur", "shipping_eur"}
        rows = []
        try:
            with file.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream)
                if not required.issubset(reader.fieldnames or []):
                    raise click.ClickException("CSV requires reference,seller,price_eur,shipping_eur columns.")
                for number, row in enumerate(reader, 2):
                    if reference and row["reference"].strip().casefold() != reference.strip().casefold():
                        continue
                    try:
                        price = Decimal(row["price_eur"].replace(",", "."))
                        shipping = Decimal(row["shipping_eur"].replace(",", "."))
                        if not price.is_finite() or not shipping.is_finite() or price < 0 or shipping < 0:
                            raise ValueError
                    except (ValueError, InvalidOperation, AttributeError) as exc:
                        raise click.ClickException(f"Line {number}: prices must be non-negative decimals.") from exc
                    rows.append({"reference": row["reference"].strip(), "seller": row["seller"].strip(),
                                 "price_eur": str(price), "shipping_eur": str(shipping),
                                 "total_eur": str(price + shipping)})
        except click.ClickException:
            raise
        except (OSError, UnicodeError, csv.Error) as exc:
            raise click.ClickException("Could not read the UTF-8 CSV file.") from exc
        rows.sort(key=lambda item: Decimal(item["total_eur"]))
        _emit({"service": slug, "offers": rows, "count": len(rows),
               "note": "Local quote comparison only; verify availability and vehicle compatibility."}, as_json)

    return cli
