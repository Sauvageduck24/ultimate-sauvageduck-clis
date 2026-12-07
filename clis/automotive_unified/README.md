# automotive-unified

Construye enlaces comunes a AUTODOC, Ovoko y PartSouq. `--provider realoem` añade una consulta BMW cuando procede. `compare` filtra un CSV propio con `provider,oem,part_eur,shipping_eur` y ordena por pieza más portes.

```powershell
automotive-unified search --oem 90915YZZE1 --json
automotive-unified compare piezas.csv --oem 90915YZZE1 --json
```
