# iAhorro CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks user-supplied quotes from a local CSV. It does not retrieve live financial or insurance offers or submit personal data. Search queries are sent to Google; verify terms directly with the provider.

```text
iahorro search "mortgage rate or policy term" --json
iahorro compare quotes.csv --json
```

The comparison CSV needs `reference,seller,price_eur,shipping_eur` columns. The CLI only ranks figures you provide; it does not offer financial advice or determine suitability. Official portal: [iAhorro](https://www.iahorro.com/hipotecas)
