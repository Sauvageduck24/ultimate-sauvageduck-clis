# insurance-compare

Lee presupuestos propios en CSV UTF-8 con `provider,annual_eur,deductible_eur` y los campos opcionales `coverage,exclusions`. Separa las etiquetas con `|`. `--sort deductible` ordena por franquicia en vez de prima.

```powershell
insurance-compare compare ofertas.csv --require lunas --json
```
