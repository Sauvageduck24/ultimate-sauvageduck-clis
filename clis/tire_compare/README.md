# Tire quote comparison

Compare user-provided tire quotes from a local CSV. Required columns are `size,provider,unit_eur,shipping_eur`. This CLI does not query tire stores.

```powershell
tire-compare quotes.csv --size 205/55R16 --quantity 4 --json
```
