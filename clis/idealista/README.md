# Idealista

Use `--open` to open a search. Copy the area identifier from an Idealista URL. `compare` reads a UTF-8 CSV with `label,price_eur,area_m2`. `--sort price` sorts by total price.

```powershell
idealista browse sale malaga-malaga --json
idealista compare properties.csv --json
```
