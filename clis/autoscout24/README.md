# AutoScout24

`browse` creates a URL for the Spanish catalog. `compare` sorts your own UTF-8 CSV with `label,country,price_eur`. Country filtering uses values from the file.

```powershell
autoscout24 browse toyota corolla --json
autoscout24 compare listings.csv --country DE --json
```
