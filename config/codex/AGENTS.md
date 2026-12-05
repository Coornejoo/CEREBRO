@C:\Users\guada\.codex\RTK.md

## Cerebro

Al retomar un proyecto o necesitar antecedentes, consulta la skill `cerebro` y busca solo las notas pertinentes en `C:/Users/guada/Documents/Codex/Cerebro`. Al cerrar avances relevantes, guarda decisiones confirmadas y pendientes con fecha, procedencia y enlaces Markdown. No cargues el grafo ni historiales completos por defecto. Respeta las fuentes de cada proyecto y las ediciones del usuario.

## Preferencias globales del usuario

Confirmadas el 2026-11-10 para todos los proyectos existentes y futuros de Codex:
- Usa la skill `caveman` por defecto: responde en español de forma breve y clara, conservando los datos técnicos necesarios.
- Usa la skill `ponytail` en las tareas de programación: implementa la solución más simple que resuelva completamente la petición, sin complejidad innecesaria.
- Usa `grill-me` (y su flujo `grilling`) al iniciar un proyecto o definir un plan o diseño: aclara con el usuario las decisiones relevantes antes de implementar. En proyectos existentes, aplícala cuando haya decisiones de alcance o diseño pendientes; no repitas entrevistas para tareas ya definidas.
- Estas preferencias se aplican sin que el usuario tenga que repetir los nombres de las skills. Respeta las instrucciones explícitas posteriores del usuario.
- **Commits inteligentes y en voz propia** (confirmado el 2026-11-30): antes de commitear, revisar el `git diff` real, historial reciente y versión/avance del proyecto. Agrupar cambios lógicos sin mezclar tareas ajenas y redactar mensajes claros (tipo + alcance/versión si aplica en el título; cuerpo breve con cambios y arreglos concretos cuando haya varios). Escribir siempre como si los hubiera hecho el usuario directamente: solo autoría Git del usuario, prohibido `Co-Authored-By` de IA/agentes y prohibido lenguaje de tercero ("el agente", "solicitado por el usuario", referencias al chat o a herramientas de IA).

## Recuperación de Cerebro
La política vigente es C:/Users/guada/Documents/Codex/Cerebro/Politica.md. Consultar decisiones y referencias breves; no leer Chats/ ni historiales salvo un detalle puntual solicitado. catalogo.sqlite es el catálogo operativo; JSON es histórico.

## Continuidad de proyectos con Cerebro

Al iniciar o retomar proyectos, usa la skill cerebro y su Politica.md: recupera o crea progresivamente la ficha del proyecto, con objetivo, estado y siguiente paso. Al cerrar avances, guarda automáticamente decisiones explícitas del usuario con fuente; inferencias como pendientes. Una decisión explícita nueva sustituye la anterior del mismo proyecto y tema conservando historial; pregunta solo ante ambigüedad. No importar todos los historiales ni mezclar proyectos. Usa gestionar.py para conservar las notas manuales y evitar escrituras concurrentes inseguras.
