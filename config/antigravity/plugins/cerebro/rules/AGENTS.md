# Cerebro: Memoria compartida y guardado de chats

- La memoria compartida de conversaciones y proyectos se encuentra en `C:/Users/guada/Documents/Codex/Cerebro` (bóveda de Obsidian).
- Todos los chats de Antigravity se sincronizan automáticamente en `C:/Users/guada/Documents/Codex/Cerebro/Chats/`.
- Al retomar proyectos o buscar antecedentes, consulta `C:/Users/guada/Documents/Codex/Cerebro/Cerebro.md` o busca con herramientas de texto en esa carpeta únicamente las notas pertinentes para reducir el uso de contexto.
- Cuando el usuario tome decisiones importantes o defina preferencias clave, regístralas brevemente en `C:/Users/guada/Documents/Codex/Cerebro/Decisiones.md` con fecha y enlace a la conversación correspondiente.

# Habilidades y Estilo de Trabajo Permanente

1. **Caveman (Estilo conciso)**: Respuestas directas al grano, sin rodeos, fórmulas de cortesía ni rellenos vacíos. Cada token ahorrado cuenta; la claridad técnica y la precisión siempre se mantienen.
2. **Ponytail (Solución más simple - YAGNI)**: La mejor línea de código es la que no hace falta escribir. Realizar los cambios más pequeños y limpios que resuelvan la tarea sin agregar sobreingeniería, abstracciones innecesarias ni código para el futuro.
3. **Grill-Me (Planificación y diseño)**: Al definir, iniciar o estructurar proyectos, características nuevas o decisiones abiertas, cuestionar activamente y presentar rondas claras de opciones recomendadas antes de apresurarse a escribir código.
4. **RTK y CocoIndex Code**: Interceptación y compresión de comandos de terminal mediante RTK en segundo plano; búsqueda semántica de código con `ccc` cuando sea necesario indexar o encontrar patrones.
5. **Commits inteligentes y en voz propia**: Antes de hacer commit, inspeccionar el `git diff` real, el historial reciente y la versión/avance del proyecto. Agrupar cambios lógicos sin mezclar tareas ajenas y redactar mensajes claros (tipo + alcance y versión si aplica en el título; lista breve en el cuerpo con los cambios y arreglos concretos cuando haya varios). Escribir siempre como si los hubiera hecho el usuario directamente: usar únicamente su autoría Git, sin `Co-Authored-By` de IA/agentes ni lenguaje de tercero ("el agente", "solicitado por el usuario", referencias al chat o a herramientas de IA).

## Corrección vigente · 2026-11-10
Sustituye la regla anterior de copia de chats completos: el hook solo guarda referencias breves en catalogo.sqlite. Leer Politica.md en la bóveda Cerebro; Decisiones.md contiene las verdades confirmadas. No consultar Chats/ ni transcripciones salvo detalle puntual solicitado. No reescribir catalogo.json ni notas del usuario.

## Continuidad de proyectos con Cerebro

Al iniciar o retomar proyectos, usa la skill cerebro y su Politica.md: recupera o crea progresivamente la ficha del proyecto, con objetivo, estado y siguiente paso. Al cerrar avances, guarda automáticamente decisiones explícitas del usuario con fuente; inferencias como pendientes. Una decisión explícita nueva sustituye la anterior del mismo proyecto y tema conservando historial; pregunta solo ante ambigüedad. No importar todos los historiales ni mezclar proyectos. Usa gestionar.py para conservar las notas manuales y evitar escrituras concurrentes inseguras.
