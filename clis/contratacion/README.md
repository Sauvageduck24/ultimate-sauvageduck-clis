# Public procurement

Read a public Atom feed from a contracting authority profile. Results include identifier, title, update time, and link. `--input` reads a UTF-8 copy. Title filtering ignores accents. Each entry reflects the feed's published content.

```powershell
contratacion notices --contains "service" --limit 5 --json
contratacion notices --input tenders.atom --json
```
