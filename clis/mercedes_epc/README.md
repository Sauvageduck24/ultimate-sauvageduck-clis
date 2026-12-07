# Mercedes-Benz EPC CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the portal or query live inventory. Search queries are sent to Google; verify fitment and any account or subscription requirements on the portal.

```text
mercedes-epc search "OEM part reference" --json
mercedes-epc compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish vehicle compatibility. Official portal: [Mercedes-Benz EPC](https://b2bconnect.mercedes-benz.com/)

 EPC features may require a registered Mercedes-Benz trade account. Do not attempt to bypass access restrictions.
