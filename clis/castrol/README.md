# Castrol CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the portal or query live inventory. Search queries are sent to Google; verify fitment and any account requirements on the official portal.

```text
castrol search "part number or vehicle" --json
castrol compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish compatibility. Official portal: [Castrol](https://www.castrol.com/en_gb/united-kingdom/home/product-finder.html)


