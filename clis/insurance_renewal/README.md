# insurance-renewal

Use a UTF-8 CSV with `policy,renewal_date` for renewals or `policy,notice_date` for notices. Dates use `YYYY-MM-DD` and are supplied by the user. The date range includes both endpoints.

```powershell
insurance-renewal upcoming policies.csv --from 2026-12-07 --days 30 --json
insurance-renewal upcoming policies.csv --kind notice --json
```
