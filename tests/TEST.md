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
