# ultimate-sauvageduck-clis

Colección open source de herramientas de línea de comandos para personas y agentes de IA. Cada CLI tiene su propia carpeta, instrucciones de mantenimiento y un prompt listo para Codex.

## Hoja de ruta

- [x] [Wallapop](clis/wallapop). Enlaces de búsqueda con precio y apertura manual de fichas.
- [x] [BOE](clis/boe). API oficial para sumarios del BOE y BORME y metadatos de legislación.
- [x] [AUTODOC](clis/autodoc). Enlaces de búsqueda por OEM y normalización local de referencias.
- [x] [CV UMA](clis/uma) y [CV UMA UNCHAINED](clis/uma_unchained). Proyectos independientes incluidos como submódulos.
- [ ] Resto de propuestas en la [checklist completa del catálogo](CATALOGO.md).

Las marcas de arriba indican que hay una primera versión. La checklist conserva las capacidades pendientes y separa el catálogo de los comandos ya implementados.

## Empezar

```powershell
git clone https://github.com/Sauvageduck24/ultimate-sauvageduck-clis.git
cd ultimate-sauvageduck-clis
python -m pip install -e .
wallapop search --query "Mercedes 190D" --max-price 3000 --json
boe daily 2026-12-04 --contains "real decreto" --json
autodoc search --oem 9815524580 --json
```

En Wallapop y AUTODOC, `--open` abre el enlace en el navegador para consultar el sitio manualmente. El BOE devuelve datos mediante la API oficial. Para instalar las dependencias de pruebas, usa `python -m pip install -e ".[test]"` y ejecuta `python -m pytest -q`.

Las herramientas UMA conservan su propia instalación. Para obtener también sus fuentes, usa `git submodule update --init`.

## Diez herramientas adicionales

- Catálogos y comparadores: [Ovoko](clis/ovoko), [Rastreator](clis/rastreator) e [Idealista](clis/idealista).
- Datos públicos: [BOE Subastas](clis/boe_subastas), [carburantes](clis/fuel_spain), [INE](clis/ine), [Eurostat](clis/eurostat) y [Datos.gob.es](clis/datosgob).
- Archivos propios: [renovaciones de seguros](clis/insurance_renewal) y [plazos académicos](clis/academic_deadlines).

## Más catálogos y comparadores

- Recambios: [PartSouq](clis/partsouq), [RealOEM](clis/realoem) y [búsqueda unificada por OEM](clis/automotive_unified).
- Vehículos: [Coches.net](clis/cochesnet), [AutoScout24](clis/autoscout24), [mobile.de](clis/mobile_de) y [planes de mantenimiento](clis/maintenance).
- Datos públicos y presupuestos: [Catastro](clis/catastro), [Contratación del Sector Público](clis/contratacion) y [comparador local de seguros](clis/insurance_compare).

## Mejorar o añadir una CLI

Cualquiera puede mejorar una CLI existente o proponer otra. Abre un issue para describir la operación o un pull request con un cambio concreto, un ejemplo y su resultado de validación. Cada carpeta tiene un `PROMPT.md` para pedirle a Codex que actualice esa herramienta. [PROMPTS.md](PROMPTS.md) contiene el punto de entrada para añadir otra.

Licencia [MIT](LICENSE). Las plataformas y sus marcas tienen sus propios titulares.
