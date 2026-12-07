# idealista

Para abrir la búsqueda usa --open. Copia el identificador de zona que aparece en la URL de Idealista. `compare` usa un CSV UTF-8 con `label,price_eur,area_m2`. `--sort price` ordena por precio total.

```powershell
idealista browse venta malaga-malaga --json
idealista compare inmuebles.csv --json
```
