# academic-deadlines

Combina CSV UTF-8 con `title,due_date` y `course` opcional. Ordena por día y elimina duplicados por título, fecha y asignatura. Usa fechas `AAAA-MM-DD`.

```powershell
academic-deadlines upcoming curso1.csv curso2.csv --from 2026-12-07 --days 30 --json
```
