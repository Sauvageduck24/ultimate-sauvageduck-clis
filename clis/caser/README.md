# Caser CLI

This initial version creates a Google-indexed, domain-restricted manual search and ranks quotes from a local CSV. It does not retrieve live premiums, submit personal data, request quotes, or change policies. Search queries are sent to Google; verify terms and coverage with the insurer.

```text
caser search "car insurance coverage" --json
caser compare quotes.csv --json
```

The comparison CSV needs `reference,seller,price_eur,shipping_eur` columns. Here `reference` can identify a plan and `shipping_eur` can be `0`. It ranks only user-provided figures and does not assess policy suitability. Official portal: [Caser](https://www.caser.es/)

Caser is transitioning to the Helvetia brand in Spain. Verify the current portal and products before relying on this result.
