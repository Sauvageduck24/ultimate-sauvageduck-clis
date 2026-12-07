# Wallapop

```powershell
wallapop search --query "Mercedes 190D" --max-price 3000 --json
wallapop search --query "RTX 6000" --open
wallapop item "https://es.wallapop.com/item/example-123" --open
wallapop watch save my-190d --query "Mercedes 190D" --max-price 3000
wallapop watch list --json
```

Generates links and opens them only when requested. Search JSON contains `query` and `url`; item JSON contains `url`. `watch` stores your search criteria in SQLite and returns `name` and `url`. Set `WALLAPOP_WATCH_DB` to change the database path. Searches run manually on Wallapop. Alerts, history, favorites, and automatic extraction require an authorized integration. [Wallapop terms](https://about.wallapop.com/condiciones-de-uso/).
