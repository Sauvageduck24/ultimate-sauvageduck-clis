# CV UMA

`upstream/` contiene [CLI-CV-UMA](https://github.com/Sauvageduck24/CLI-CV-UMA) como submódulo. Su comando `uma` consulta cursos, tareas, notas y materiales con autenticación manual de iDUMA.

```powershell
git submodule update --init clis/uma/upstream
python -m pip install .\clis\uma\upstream\agent-harness
uma --help
```
