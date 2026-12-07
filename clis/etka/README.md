# ETKA CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the portal or query live inventory. Search queries are sent to Google; verify fitment and any account or subscription requirements on the portal.

```text
etka search "OEM part reference" --json
etka compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish vehicle compatibility. Official portal: [ETKA](https://www.etka.com/etkaportal/en/about-etka/what-is-etka.html)

 ETKA access is intended for authorized Volkswagen Group partners; use only authorized access.
