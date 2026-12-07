# fuel-spain

Ordena los precios oficiales por litro y muestra su fecha de publicación. Acepta `gasolina95`, `gasolina98` y `diesel`. Usa `--municipality` para acotar por municipio. Los códigos de provincia son los del servicio.

```powershell
fuel-spain prices --province 29 --fuel diesel --limit 5 --json
fuel-spain prices --province 29 --fuel diesel --input estaciones.json --json
```

`--input` lee una copia JSON de la API sin consultar Internet. Debe contener `ListaEESSPrecio` y los registros deben incluir `IDProvincia`. La fecha del resultado es la de la copia.
