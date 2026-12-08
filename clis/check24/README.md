# CHECK24 CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not retrieve live offers, submit personal data, request quotes, or change contracts. Search queries are sent to Google; verify terms and coverage with the provider.

```text
check24 search "insurance plan coverage" --json
check24 compare quotes.csv --json
```

The comparison CSV needs `reference,seller,price_eur,shipping_eur` columns. Here `reference` can identify a plan and `shipping_eur` can be `0`. It ranks only user-provided figures and does not assess policy suitability. Official portal: [CHECK24](https://www.check24.es/comparadores)
