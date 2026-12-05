---
name: editorial-upv
description: >-
  Genera documentos PDF editoriales de calidad de publicación (investigaciones, reportes,
  ensayos, manuales académicos o ejecutivos) basados en la plantilla Editorial Institucional UPV
  Refinado aprobada por el usuario, evitando diseños genéricos de IA. Activar cuando el usuario
  pida un documento bonito, PDF editorial, investigación académica, reporte universitario UPV o
  mejorar a partir de su diseño editorial guardado.
---

# Editorial UPV — Sistema de Documentos de Publicación

Usa esta base visual cuando el usuario pida documentos académicos o ejecutivos con diseño editorial cuidado (o mejoras evolutivas sobre esta base).

## Fuente única de verdad
- **Kit reutilizable:** `C:/Users/guada/Documents/Codex/Plantillas/Editorial-UPV/`
- **Guía de tokens y variantes:** `C:/Users/guada/Documents/Codex/Plantillas/Editorial-UPV/GUIA-DISENO.md`
- **Plantilla HTML base:** `C:/Users/guada/Documents/Codex/Plantillas/Editorial-UPV/plantilla-base.html`
- **Estilos, fuentes offline (`Newsreader`, `Source Sans 3`, `IBM Plex Mono`) y logos UPV/BIS transparentes:** `C:/Users/guada/Documents/Codex/Plantillas/Editorial-UPV/assets/`
- **Compilador PDF + vistas previas:** `C:/Users/guada/Documents/Codex/Plantillas/Editorial-UPV/scripts/build_pdf.py`
- **Ejemplo de referencia completado (10 págs.):** `C:/Users/guada/.gemini/antigravity/scratch/herramientas-toma-decisiones/`

## Procedimiento de uso
1. Lee `GUIA-DISENO.md` para respetar paleta, tipografía y presupuesto vertical por página (`~230mm` útiles en hoja carta).
2. Copia `assets/` al proyecto del documento nuevo y parte de `plantilla-base.html`. Si el usuario pide evolucionar o variar el estilo, sobrescribe variables `:root` o añade nuevos componentes editoriales manteniendo cero estética genérica de IA (sin degradados neón, tarjetas con sombra ni emojis).
3. Dibuja diagramas originales en SVG vectorial con coordenadas verificadas y sin encimes de texto; usa tablas estilo libro (Tufte) y referencias APA 7.ª ed. con sangría francesa cuando aplique.
4. Compila y genera vistas previas PNG con Edge headless:
   ```powershell
   python "C:/Users/guada/Documents/Codex/Plantillas/Editorial-UPV/scripts/build_pdf.py" "RUTA/index.html" "RUTA/Salida.pdf" --preview "RUTA/preview"
   ```
5. **Verificación obligatoria:** inspecciona visualmente las páginas PNG generadas para confirmar cero desbordes sobre `.running-footer`, cero recortes y balance tipográfico antes de entregar.

## Datos base del estudiante (confirmar si es individual o equipo)
- **Nombre:** José Guadalupe Cornejo Alva · **Matrícula:** `2430403`
- **Institución:** Universidad Politécnica de Victoria (UPV) · **Programa:** ITIID
