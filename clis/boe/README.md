# BOE

```powershell
boe daily 2026-12-04 --contains "royal decree" --json
boe daily 2026-12-04 --gazette borme --json
boe range 2026-12-01 2026-12-07 --contains "royal decree" --json
boe law BOE-A-2006-20764 --json
```

The daily summary returns `id`, `title`, and `url`. `range` queries up to 31 days and spaces requests; `law` returns metadata from the API. Summary filters match all terms without accent sensitivity. [Official API documentation](https://www.boe.es/datosabiertos/api/api.php?lang=en).
