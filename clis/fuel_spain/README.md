# fuel-spain

Sort official fuel prices per liter and include the publication date. Fuel options are `gasolina95`, `gasolina98`, and `diesel`. Use `--municipality` to filter by municipality. Province identifiers are those used by the service.

```powershell
fuel-spain prices --province 29 --fuel diesel --limit 5 --json
fuel-spain prices --province 29 --fuel diesel --input stations.json --json
```

`--input` reads a saved API JSON copy without network access. It must contain `ListaEESSPrecio` and records must include `IDProvincia`. The result date is the copy's date.
