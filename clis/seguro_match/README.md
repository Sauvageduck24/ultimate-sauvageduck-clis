# Seguro Match CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks user-supplied quotes from a local CSV. It does not retrieve live financial or insurance offers or submit personal data. Search queries are sent to Google; verify terms directly with the provider.

```text
seguro-match search "mortgage rate or policy term" --json
seguro-match compare quotes.csv --json
```

The comparison CSV needs `reference,seller,price_eur,shipping_eur` columns. The CLI only ranks figures you provide; it does not offer financial advice or determine suitability. Official portal: [Seguro Match](https://seguromatch.com/)
