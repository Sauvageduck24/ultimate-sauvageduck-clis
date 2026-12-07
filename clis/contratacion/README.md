# contratacion

Lee una página Atom oficial de perfiles del contratante. Devuelve identificador, título, actualización y enlace. `--input` lee una copia UTF-8. El filtro por título ignora acentos. Cada entrada refleja lo que publicó el feed.

```powershell
contratacion notices --contains "servicio" --limit 5 --json
contratacion notices --input licitaciones.atom --json
```
