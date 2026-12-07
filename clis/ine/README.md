# ine

Consulta una tabla del INE. `--latest` se aplica a la API por serie. `--limit` acota las series mostradas en la salida. Los datos se devuelven tal como los proporciona Tempus.

```powershell
ine table 50902 --latest 2 --limit 5 --json
```
