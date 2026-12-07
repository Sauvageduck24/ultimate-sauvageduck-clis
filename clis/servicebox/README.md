# Peugeot Service Box CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the portal or query live inventory. Search queries are sent to Google; verify fitment and any account or subscription requirements on the portal.

```text
servicebox search "OEM part reference" --json
servicebox compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish vehicle compatibility. Official portal: [Peugeot Service Box](https://public.servicebox.peugeot.com/)

 Parts and technical information may be restricted to registered professionals or subscribers. Use only your authorized account.
