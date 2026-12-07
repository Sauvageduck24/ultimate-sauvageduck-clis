# Academic deadlines

Combine UTF-8 CSV files with `title,due_date` and optional `course` columns. Sort by date and remove duplicates by title, date, and course. Dates use `YYYY-MM-DD`.

```powershell
academic-deadlines upcoming course1.csv course2.csv --from 2026-12-07 --days 30 --json
```
