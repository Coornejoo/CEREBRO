# Cerebro

Memoria compartida creada por petición del usuario el 2026-11-10. Objetivo: conservar conocimiento entre chats y recuperar solo lo pertinente para reducir contexto.

- [[antigravity]]: 6 chats catalogados y sincronizados automáticamente.
- [[codex]]: 8 chats catalogados, referencias recientes importadas.
- [[chatgpt]]: 365 chats catalogados por título e ID; 205 referencias recientes importadas. Historial anterior bajo demanda.
- [[Decisiones]]: preferencias y decisiones confirmadas.
- [[Herramientas]]: instalaciones y verificación.
- [[Proyectos/Voz]]: enlace a la memoria existente de voz.

## Uso

Buscar por título o tema con `rg -n -i --glob '*.md' 'tema' 'C:/Users/guada/Documents/Codex/Cerebro'`. Leer solo las notas pertinentes. Para leer un chat usar su ID con read_thread y paginar si hace falta. Guardar decisiones breves con fecha, procedencia, estado y enlaces a chats/proyectos.

Esta carpeta es una bóveda de Obsidian: abrirla como bóveda y usar la vista de grafo. Los archivos Markdown son la fuente editable. grafo.json representa el catálogo inicial y no sincroniza ediciones posteriores.

## Cobertura

Catálogo inicial: 373 chats accesibles, incluidos los archivados que devolvió el servicio (ninguno de Codex). No se han importado historiales completos. No hay un servicio en segundo plano que capture chats nuevos. La skill global y las instrucciones de Codex orientan la lectura y actualización durante el trabajo; ChatGPT fuera de Codex no recibe estas instrucciones locales.

## Pendientes de importación

El servicio limitó la lectura de 160 chats de ChatGPT. Sus metadatos están catalogados y sus IDs se conservan en `pendientes-importacion.json`; no se importó su contenido. Referencias importadas: 205 de ChatGPT y 8 de Codex. Reanudar mediante read_thread después de que cese el límite, sin volver a importar las notas existentes.

## Corrección vigente · 2026-11-10
[[Politica]] sustituye las instrucciones de búsqueda e importación anteriores. Empezar por [[Decisiones]] y búsqueda acotada de referencias. catalogo.sqlite es operativo; catalogo.json y grafo.json son históricos. Antigravity ya no copia transcripciones; el archivo Chats se conserva sin lectura por defecto. No reanudar importaciones masivas automáticamente.

## Continuidad por proyecto
Fichas progresivas en Proyectos/, decisiones con estados e historial en [[Decisiones]] y propuestas en [[Pendientes]]. Empezar por gestionar.py retomar NOMBRE. [[Politica]] contiene el procedimiento y los límites. Pruebas.json y evaluar.py permiten comprobar recuperación con preguntas reales. [[Proyectos/cerebro|Ficha Cerebro]].
