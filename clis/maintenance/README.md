# maintenance

Lee un CSV propio con `task,due_date,due_km`. Cada fila requiere una fecha `AAAA-MM-DD`, un kilometraje o ambos. Si se cumple uno de los umbrales, la tarea figura vencida. `--days` y `--km-window` determinan qué tareas están próximas.

```powershell
maintenance plan plan.csv --odometer 120000 --on 2026-12-07 --json
```
