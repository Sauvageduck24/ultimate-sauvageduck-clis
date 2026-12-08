# Insurance Unified CLI

This command reuses the local quote comparison in `insurance-compare`. Run `insurance-unified compare QUOTES.csv --require liability --json` with columns `provider,annual_eur,deductible_eur` and optional `coverage,exclusions`. It does not retrieve live quotes or recommend a policy.
