# autoscout24

`browse` genera la URL del catálogo español. `compare` ordena un CSV UTF-8 de ofertas propias con `label,country,price_eur`. El país se filtra según las etiquetas del archivo.

```powershell
autoscout24 browse toyota corolla --json
autoscout24 compare ofertas.csv --country DE --json
```
