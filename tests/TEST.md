# Pruebas iniciales

- Comprueba que los comandos producen JSON y rechazan filtros inválidos.
- Verifica el parseo de sumarios y la agrupación de referencias con datos de prueba pequeños.
- Ejecuta comprobaciones reales de BOE y BORME con su API.
- Verifica que Wallapop y AUTODOC preparan enlaces sin abrir el navegador.

## Resultado

- Instalación editable en Windows con Python 3.11.
- pytest -q: 6 pruebas superadas.
- Entradas instaladas: wallapop y autodoc produjeron enlaces en JSON.
- API oficial: el 4 de diciembre de 2026 devolvió 213 entradas BOE y 72 BORME. Se recuperaron los metadatos de BOE-A-2006-20764.
- Los dos submódulos UMA se verificaron por referencia Git. Las comprobaciones anteriores solo ejecutaron los tres comandos de este monorepo.

## Ampliación 0.2.0

- `python -m pip install -e ".[test]"` y `python -m pytest -q`: 19 pruebas superadas.
- Se comprobó `--help` en los diez comandos instalados.
- Respuestas reales verificadas en INE, Eurostat, Datos.gob.es y BOE Subastas. El sumario del 5 de diciembre de 2026 incluyó 49 avisos que mencionaban subastas.
- El servicio REST de carburantes respondió HTTP 503. Se verificó el filtrado por provincia, la ordenación y el uso de una copia local en sus pruebas.
- Ovoko, Rastreator e Idealista se probaron con enlaces y datos locales. Los submódulos UMA quedaron fuera de estas pruebas.

## Ampliación 0.3.0

- `python -m pip install -e ".[test]"` y `python -m pytest -q`: 30 pruebas superadas.
- Se comprobó `--help` en los diez comandos instalados y la documentación de los 23 puntos de entrada.
- Se verificaron datos descriptivos del Catastro con la referencia que publica su documentación y tres registros reales del feed de contratación.
- Los enlaces de recambios y vehículos se verificaron sin abrir un navegador. Las comparativas y el mantenimiento usaron datos sintéticos.
