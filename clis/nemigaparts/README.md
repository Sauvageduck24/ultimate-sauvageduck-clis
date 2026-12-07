# Nemiga Parts CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the portal or query live inventory. Search queries are sent to Google; verify fitment and any account or subscription requirements on the portal.

```text
nemigaparts search "OEM part reference" --json
nemigaparts compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish vehicle compatibility. Official portal: [Nemiga Parts](https://nemigaparts.com/cat_spares/search/)


