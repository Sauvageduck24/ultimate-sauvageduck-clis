# Fiat ePER CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the portal or query live inventory. Search queries are sent to Google; verify fitment and any account or subscription requirements on the portal.

```text
fiat-eper search "OEM part reference" --json
fiat-eper compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish vehicle compatibility. Official portal: [Fiat ePER](https://www.technicalinformation.fiat.com/tech-info-web/web/easyAccess.do)

 ePER access and spare-parts subscriptions are managed through the official Stellantis portal.
