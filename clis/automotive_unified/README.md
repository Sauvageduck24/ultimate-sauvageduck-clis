# automotive-unified

Build links for AUTODOC, Ovoko, and PartSouq. `--provider realoem` adds a BMW lookup when relevant. `compare` filters your own CSV (`provider,oem,part_eur,shipping_eur`) and sorts by part plus shipping cost.

```powershell
automotive-unified search --oem 90915YZZE1 --json
automotive-unified compare parts.csv --oem 90915YZZE1 --json
```
