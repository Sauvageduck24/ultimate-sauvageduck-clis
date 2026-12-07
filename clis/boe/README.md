# BOE

```powershell
boe daily 2026-12-04 --contains "real decreto" --json
boe daily 2026-12-04 --gazette borme --json
boe law BOE-A-2006-20764 --json
```

El sumario devuelve una lista con `id`, `title` y `url`. El comando `law` devuelve el objeto de metadatos de la API. El filtro del sumario busca todos los términos sin distinguir acentos. [Documentación de la API oficial](https://www.boe.es/datosabiertos/api/api.php?lang=es).
