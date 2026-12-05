# Herramientas

[[Cerebro]] · [[Decisiones]]

Instaladas y verificadas el 2026-11-10. Fuente: [[Chats/01a1c65a-e4e0-7c01-b3e7-3ca6789a730e|Compare Caveman and RTK]].

- Caveman: skill global `caveman`, desde https://github.com/juliusbrussee/caveman, ruta `~/.codex/skills/caveman`. No se instaló el proxy que modifica las conexiones de modelos.
- Ponytail: skill global y cinco skills auxiliares, desde https://github.com/dietrichgebert/ponytail. No se instalaron sus hooks de plugin.
- Grill-Me: skills `grill-me` y `grilling`, desde https://github.com/mattpocock/skills. Entrada grill-me adaptada para leer grilling sin requerir un Skill tool inexistente en Codex. Uso explícito `$grill-me`.
- RTK 1.2.0: `C:/Users/guada/.local/bin/rtk.exe`, integración global de Codex en hooks.json, RTK.md y AGENTS.md. CLI y gain comprobados; ahorro real aún no medido. El hook upstream usa matcher Bash: no se ha probado la interceptación de exec_command en esta app de Windows.
- CocoIndex Code 0.2.43: instalado con uv como herramienta aislada, extra full para embeddings locales. Ejecutable `C:/Users/guada/.local/bin/ccc.exe`, skill global `ccc`. CLI comprobada. Ningún proyecto indexado todavía; el modelo de embeddings se descargará al configurar el primer índice. Fuente https://github.com/cocoindex-io/cocoindex-code.
- Cerebro: skill global validada y regla en `C:/Users/guada/.codex/AGENTS.md`.

Las skills nuevas estarán disponibles en el siguiente turno. Reiniciar Codex permite cargar el PATH actualizado y los hooks. Disponibilidad global en esta instalación local de Codex; no se transfieren automáticamente a ChatGPT web ni a otras computadoras.

- Cerebro en Antigravity: plugin global `cerebro-sync`, hook de ciclo de vida `Stop`, sincronizador automático a `C:\Users\guada\Documents\Codex\Cerebro`, regla global y skill nativa.
- RTK en Antigravity: plugin global `rtk` con hook `PreToolUse` sobre `run_command` (`rtk hook antigravity`) y regla de condensación de tokens.
- Caveman en Antigravity: plugin global y skill `caveman` para respuestas breves y ahorro de tokens.
- Grill-Me en Antigravity: plugin global y skills `grill-me` y `grilling` para entrevistas y alineación de planes.
- Ponytail en Antigravity: plugin global con skill principal y 5 auxiliares (`audit`, `debt`, `gain`, `help`, `review`).
- CocoIndex Code en Antigravity: plugin global y skill `ccc` para búsqueda semántica e indexación de código.

- 2026-11-10 · Corrección vigente de Cerebro: catálogo migrado a catalogo.sqlite (379 referencias, integridad OK); sincronizadores común y plugin Antigravity comparten implementación sin transcripciones; no modifican decisiones ni JSON histórico. Modelo multilingüe paraphrase-multilingual-MiniLM-L12-v2 instalado y SHA256 comprobado. Reutiliza Sentence Transformers del entorno CocoIndex, sin crear otra dependencia. [[Politica]]. Las descripciones anteriores de copia completa son históricas.
