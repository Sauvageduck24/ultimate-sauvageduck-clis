# Microcat CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the portal or query live inventory. Search queries are sent to Google; verify fitment and any account requirements on the official portal.

```text
microcat search "part number or vehicle" --json
microcat compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish compatibility. Official portal: [Microcat](https://www.infomedia.com.au/products/parts/)

 Microcat is a commercial product; use an authorized account or subscription.
