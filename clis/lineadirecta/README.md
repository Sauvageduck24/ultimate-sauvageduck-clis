# Linea Directa CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not retrieve live prices, submit personal data, request a quote, or change a policy. Search queries are sent to Google; verify terms and coverage with the insurer.

```text
lineadirecta search "car insurance coverage" --json
lineadirecta compare quotes.csv --json
```

The comparison CSV needs `reference,seller,price_eur,shipping_eur` columns. Here `reference` can identify the plan; `shipping_eur` can be `0`. It ranks only user-provided figures and does not assess policy suitability. Official portal: [Linea Directa](https://www.lineadirecta.com/)
