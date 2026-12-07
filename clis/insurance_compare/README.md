# insurance-compare

Read your own UTF-8 CSV quotes with `provider,annual_eur,deductible_eur` and optional `coverage,exclusions` fields. Separate labels with `|`. `--sort deductible` sorts by deductible instead of premium.

```powershell
insurance-compare compare quotes.csv --require glass --json
```
