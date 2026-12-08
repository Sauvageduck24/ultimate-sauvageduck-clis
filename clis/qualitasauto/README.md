# Qualitas Auto CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not retrieve live premiums, submit personal data, request quotes, or change policies. Search queries are sent to Google; verify terms and coverage with the insurer.

```text
qualitasauto search "car insurance coverage" --json
qualitasauto compare quotes.csv --json
```

The comparison CSV needs `reference,seller,price_eur,shipping_eur` columns. Here `reference` can identify a plan and `shipping_eur` can be `0`. It ranks only user-provided figures and does not assess policy suitability. Official portal: [Qualitas Auto](https://www.qualitasauto.com/)


