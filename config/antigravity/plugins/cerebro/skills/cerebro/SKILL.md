---
name: cerebro
description: Recupera decisiones y antecedentes breves de Cerebro y guarda síntesis confirmadas entre chats.
---

# Cerebro

Raíz: `C:/Users/guada/Documents/Codex/Cerebro`. Lee `Politica.md` al usar la memoria.

Consulta solo `Decisiones.md` y referencias breves del catálogo SQLite mediante `memoria.py search`, usando el Python de CocoIndex indicado en Politica.md. Máximo cinco resultados de 1.000 caracteres. Los resúmenes son referencias históricas, nunca hechos confirmados. No cargar Chats/, grafos, catálogos completos ni historiales salvo petición de un detalle puntual; recuperar solo el fragmento necesario.

Al cerrar avances, guarda decisiones confirmadas y pendientes separados con fecha, procedencia y enlaces Markdown. Conserva ediciones del usuario y evita duplicados. Aplica `memoria.redact` al texto antes de persistirlo; no guardes secretos. No conviertas el preview automático en una decisión.

`catalogo.sqlite` es el catálogo operativo; escribe con transacciones mediante `memoria.upsert`. JSON es archivo histórico, no destino de actualizaciones. No sustituir ni sobrescribir notas manuales desde sincronizadores.

Voz conserva su fuente `C:/Users/guada/Desktop/Memoria proyecto de voz/Inicio - Memoria Codex.md`; memoria_grafos es su respaldo histórico, no la memoria general. No mezclar con animación. No hay captura automática de todos los chats de Codex. Los 160 pendientes de importación son históricos: no reanudar lecturas masivas sin petición explícita.

## Al iniciar, retomar y cerrar proyectos

- Sigue los acuerdos operativos de Politica.md: `gestionar.py retomar NOMBRE`; ficha progresiva con objetivo, estado, siguiente paso y fuente. No iniciar importaciones masivas. Actualiza solo campos comprobados con `ficha`, preservando las secciones manuales y fuentes originales.
- Guarda decisiones explícitas sin pedir otra confirmación mediante `decision` (proyecto, tema estable, texto, fuente, confirmada=true). Las inferencias usan false y van a Pendientes.md. No atribuyas consentimiento a un preview del catálogo.
- Una instrucción nueva y explícita sustituye la anterior del mismo proyecto y tema conservando su historial; informa del reemplazo. Pregunta solo si el alcance o la contradicción son ambiguos. Revisa propuestas antiguas cuando su tema vuelva a usarse. No promuevas inferencias a hechos.
- Para un proyecto conocido usa `memoria.py search CONSULTA --project NOMBRE`; `retomar` devuelve ficha, decisiones y pendientes acotados. Los párrafos antiguos sin estructura se normalizan al usarse, preservando su texto y fuente; no hacer migración histórica masiva.
- Tras modificar recuperación o persistencia, ejecutar `evaluar.py` con el Python del entorno CocoIndex y registrar resultados reales. Ampliar las preguntas de Pruebas.json ante fallos observados, sin ajustar expectativas para ocultar fallos.
