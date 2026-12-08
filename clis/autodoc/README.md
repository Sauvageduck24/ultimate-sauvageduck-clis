# AUTODOC

```powershell
autodoc search --oem 9815524580 --json
autodoc search --query "brake pads" --open
autodoc vehicle-search --make Seat --model Ibiza --year 2018 --json
autodoc normalize "98 155 245 80" "98-155-245-80" --json
```

Search prepares a link for opening in a browser. `vehicle-search` builds a manual vehicle-scoped search and does not verify fitment. Normalization groups alphanumeric spellings; a matching format does not establish part equivalence or compatibility. [AUTODOC terms](https://www.autodoc.es/services/terminos).
