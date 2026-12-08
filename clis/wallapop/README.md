# Wallapop

```powershell
wallapop search --query "Mercedes 190D" --max-price 3000 --json
wallapop search --query "RTX 6000" --open
wallapop item "https://es.wallapop.com/item/example-123" --open
wallapop watch save my-190d --query "Mercedes 190D" --max-price 3000
wallapop watch list --json
```

Generates links and opens them only when requested. Search JSON contains `query` and `url`; item JSON contains `url`. `watch` stores search criteria and local alert state in SQLite. Set `WALLAPOP_WATCH_DB` to change the database path. `watch alert FILE.csv --json` matches an authorized or manually collected snapshot with columns `id,title,price_eur,url` against saved searches and reports newly seen or changed matching listings. No Wallapop page is polled. [Wallapop terms](https://about.wallapop.com/condiciones-de-uso/).
