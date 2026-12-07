# maintenance

Read your own CSV with `task,due_date,due_km`. Each row requires a `YYYY-MM-DD` date, an odometer value, or both. A task is overdue if either threshold is reached. `--days` and `--km-window` define upcoming tasks.

```powershell
maintenance plan plan.csv --odometer 120000 --on 2026-12-07 --json
```
