# TecDoc CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not scrape the store or query seller inventory. Search queries are sent to Google; verify fitment, availability, and final price on the seller's official site.

```text
tecdoc search "TecDoc OEM reference" --json
tecdoc compare quotes.csv --reference OEM123 --json
```

The quote CSV needs `reference,seller,price_eur,shipping_eur` columns. Comparison is local and does not establish vehicle compatibility. Official portal: [TecDoc](https://www.tecalliance.net/tecdoc-catalogue/)
