# IAA CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks offers from a local CSV. It does not scrape listings or query live inventory. Search queries are sent to Google; verify vehicle condition, seller, fees, and final price on the official portal.

```text
iaai search "used vehicle make model" --json
iaai compare offers.csv --json
```

The comparison CSV needs `reference,seller,price_eur,shipping_eur` columns. It ranks local data only and does not verify the listing. Official portal: [IAA](https://www.iaai.com/US/Auctions)

Auction access may require registration and eligibility. This CLI does not place bids.
