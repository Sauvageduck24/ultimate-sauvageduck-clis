# Wallapop

```powershell
wallapop search --query "Mercedes 190D" --max-price 3000 --json
wallapop search --query "RTX 6000" --open
wallapop item "https://es.wallapop.com/item/ejemplo-123" --open
wallapop watch save mi-190d --query "Mercedes 190D" --max-price 3000
wallapop watch list --json
```

Genera enlaces y permite abrirlos de forma explícita. Los campos JSON son `query` y `url` para búsquedas, y `url` para fichas. `watch` guarda tus criterios de búsqueda en SQLite y devuelve `name` y `url`. Puedes cambiar el archivo con `WALLAPOP_WATCH_DB`. La búsqueda se realiza manualmente en Wallapop. Alertas, históricos, favoritos y extracción automática quedan pendientes de una integración autorizada. [Condiciones de uso de Wallapop](https://about.wallapop.com/condiciones-de-uso/).
