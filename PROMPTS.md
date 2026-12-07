# Prompts para Codex

## Actualizar una herramienta

> Actualiza la CLI **[nombre]** para **[resultado esperado]**. Abre su AGENTS.md y PROMPT.md. Haz el cambio mínimo, conserva la salida JSON, valida el caso solicitado y actualiza la documentación de esa carpeta. Evita revisar carpetas ajenas. Si el servicio bloquea o no autoriza la operación, informa del límite y deja operativa la alternativa permitida.

## Construir la siguiente

> Implementa una primera versión de **[idea de CATALOGO.md]**. Lee solo esa entrada y las instrucciones raíz. Verifica una API pública, un cliente con permiso o un formato local. Crea `clis/[nombre]/` con `cli.py`, README.md, AGENTS.md, PROMPT.md y SKILL.md. Añade el punto de entrada y una prueba pequeña. Conserva una interfaz de solo lectura inicial, `--json` y errores útiles. Marca solo lo que funciona y documenta qué falta. Entrega un cambio pequeño que se pueda revisar en un commit.
