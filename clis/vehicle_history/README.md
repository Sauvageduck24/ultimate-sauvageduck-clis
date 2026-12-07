# Vehicle history

Validate and sort a locally supplied vehicle history CSV. Required columns are `date,odometer_km,description`; odometer readings must not decrease. This does not query external vehicle records.

```powershell
vehicle-history history.csv --json
```
