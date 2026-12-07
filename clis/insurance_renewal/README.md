# insurance-renewal

Usa un CSV UTF-8 con `policy,renewal_date` para renovaciones o `policy,notice_date` para avisos. Las fechas `AAAA-MM-DD` las facilita el usuario. El rango incluye sus extremos.

```powershell
insurance-renewal upcoming polizas.csv --from 2026-12-07 --days 30 --json
insurance-renewal upcoming polizas.csv --kind notice --json
```
