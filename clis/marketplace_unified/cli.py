"""Build public manual searches across marketplaces."""
from urllib.parse import quote_plus
import click
from duck_core import emit
from clis.wallapop.cli import listing_url


@click.command()
@click.argument("query")
@click.option("--min-price", type=click.FloatRange(min=0))
@click.option("--max-price", type=click.FloatRange(min=0))
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def cli(query, min_price, max_price, as_json):
    """Return manual search links for Wallapop, eBay, and Milanuncios."""
    if min_price is not None and max_price is not None and min_price > max_price:
        raise click.UsageError("--min-price must not exceed --max-price.")
    links = [
        {"marketplace": "Wallapop", "url": listing_url(query, min_price, max_price)},
        {"marketplace": "eBay", "url": "https://www.ebay.es/sch/i.html?_nkw=" + quote_plus(query)},
        {"marketplace": "Milanuncios", "url": "https://www.google.com/search?q=" + quote_plus(f"site:milanuncios.com {query}")},
    ]
    emit({"query": query, "searches": links, "note": "Manual public searches only; listings are not scraped and transactions are not performed."}, as_json)


cli.help = "Prepare manual public searches across marketplaces."
