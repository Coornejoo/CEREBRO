# Decisiones

[[Cerebro]]

- 2026-11-10 · El usuario llama Cerebro a la memoria compartida en grafos de todos sus chats. Quiere conservar conocimiento y ahorrar tokens. Fuente: [[Chats/01a1c65a-e4e0-7c01-b3e7-3ca6789a730e|Compare Caveman and RTK]].
- Recuperación selectiva por tema; las preguntas, ejemplos y propuestas no son hechos personales confirmados.

- 2026-11-10 · Histórica; sustituida por la política vigente de referencias breves. Configurada sincronización automática permanente de todos los chats de Antigravity hacia Cerebro (`C:\Users\guada\Documents\Codex\Cerebro\Chats`). Cada turno finalizado actualiza su nota Markdown correspondiente y el catálogo general.

- 2026-11-10 · Preferencia confirmada por el usuario para todos sus proyectos existentes y futuros en Codex: Caveman por defecto para respuestas breves; Ponytail para código simple; Grill-Me al iniciar o definir proyectos, planes y diseños. Guardada como regla global en [AGENTS.md](C:/Users/guada/.codex/AGENTS.md). Procedencia: chat actual «con», petición explícita «guarda yo quiero que todos los proyectos…». Sin ID de chat disponible. Relacionado: [[Herramientas]]. No implica reconfigurar proyectos ni ejecutar entrevistas ya resueltas.

- 2026-11-10 · Vigente; sustituye la copia automática de transcripciones indicada arriba. El usuario pide corregir saturación, búsqueda, contexto, concurrencia y privacidad: decisiones confirmadas solo en esta nota; referencias históricas separadas; recuperación acotada sin historiales salvo detalle solicitado; catálogo operativo SQLite; hook sin transcripciones y sin sobrescribir notas; filtro parcial de credenciales. Fuente: chat actual con, mensaje «necesito que arregles esto en cerebro» (sin ID disponible). [[Politica]]. Pendiente: destilar manualmente los archivos históricos cuando sean pertinentes; no se consideran verdades confirmadas.


- 2026-11-10 · Comprobación actual: 379 referencias migradas, integridad SQLite OK; pruebas de 30 escritores concurrentes y preservación de notas OK. Búsqueda semántica offline probada con paráfrasis: recuperó primero Caveman/Ponytail. Análisis de credenciales por patrones: cero coincidencias detectadas; sin garantía de cobertura total. Pendiente: comprobar el evento Stop en una sesión real tras reiniciar Antigravity; scripts invocados directamente sí pasaron. Fuente: ejecución y pruebas del chat con. [[Politica]] · [[Herramientas]].

- 2026-11-10 · Arquitectura confirmada para el proyecto de clonación de voz en tiempo real (`C:\Users\guada\Desktop\Proyecto de clonación de voz`): (1) Grafo de información personal exclusivo de José Guadalupe Cornejo (`referencias/grafo_cornejo.json`), sin datos de terceras personas; (2) Detección neuronal de voz en vivo con Silero VAD e interrupción (barge-in); (3) Cerebro híbrido con soporte para API rápida (Groq/Gemini vía `.env`) y respaldo local `Qwen2.5-0.5B-Instruct`; (4) Dataset RVC limpio (`dataset_rvc_cornejo.zip`) generado desde sus grabaciones para entrenar `.pth`/`.index` en Colab y correr inferencia local con `edge-tts` (`es-MX-JorgeNeural`) + RVC o `Qwen3-TTS` con caché en RAM. Fuente: [Proyecto de clonación de voz](conversation://13aa7835-76a4-4caa-ace4-17bd32296be5).

<!-- decision:5669f7bd9d8e4494945dae7dccc86e84 -->
- proyecto: cerebro
- tema: fichas
- estado: vigente
- fecha: 2026-11-10
- fuente: Chat «con», 2026-11-10: «sí a las 4» y «sí a ambas». [Acuerdos](C:/Users/guada/Documents/Codex/2026-11-10/con/outputs/cerebro-mejoras.md)
- reemplaza: ninguna

Cada proyecto tendrá una ficha breve con objetivo, estado actual, decisiones y siguiente paso; se preservan sus notas y fuentes propias.
<!-- /decision:5669f7bd9d8e4494945dae7dccc86e84 -->

<!-- decision:bd98a25f9fae4614a106837ed170c0aa -->
- proyecto: cerebro
- tema: reemplazos
- estado: vigente
- fecha: 2026-11-10
- fuente: Chat «con», 2026-11-10: «sí a las 4» y «sí a ambas». [Acuerdos](C:/Users/guada/Documents/Codex/2026-11-10/con/outputs/cerebro-mejoras.md)
- reemplaza: ninguna

Una instrucción nueva y explícita reemplaza la decisión anterior del mismo proyecto y tema, conservando su historial y señalando qué sustituye. Solo preguntar si hay ambigüedad.
<!-- /decision:bd98a25f9fae4614a106837ed170c0aa -->

<!-- decision:8d5c084d8a1f4fe096a5ce23a478397c -->
- proyecto: cerebro
- tema: captura
- estado: vigente
- fecha: 2026-11-10
- fuente: Chat «con», 2026-11-10: «sí a las 4» y «sí a ambas». [Acuerdos](C:/Users/guada/Documents/Codex/2026-11-10/con/outputs/cerebro-mejoras.md)
- reemplaza: ninguna

Guardar automáticamente las decisiones explícitas del usuario; las conclusiones inferidas se guardan como propuestas pendientes y nunca se convierten por sí solas en hechos confirmados.
<!-- /decision:8d5c084d8a1f4fe096a5ce23a478397c -->

<!-- decision:fe27cdf7d91d469d876a45ef3f48e87d -->
- proyecto: cerebro
- tema: evaluacion
- estado: vigente
- fecha: 2026-11-10
- fuente: Chat «con», 2026-11-10: «sí a las 4» y «sí a ambas». [Acuerdos](C:/Users/guada/Documents/Codex/2026-11-10/con/outputs/cerebro-mejoras.md)
- reemplaza: ninguna

Comprobar la recuperación con preguntas reales del usuario y revisar que la respuesta correcta venga de una decisión registrada con su fuente, respetando los límites de contexto.
<!-- /decision:fe27cdf7d91d469d876a45ef3f48e87d -->

<!-- decision:b08def0b69f94b9a99e3858bd27a6d87 -->
- proyecto: cerebro
- tema: creacion-progresiva
- estado: vigente
- fecha: 2026-11-10
- fuente: Chat «con», 2026-11-10: «sí a las 4» y «sí a ambas». [Acuerdos](C:/Users/guada/Documents/Codex/2026-11-10/con/outputs/cerebro-mejoras.md)
- reemplaza: ninguna

Crear o actualizar las fichas al retomar cada proyecto, sin importación masiva de historiales. Lo desconocido queda por confirmar; no se inventan estados.
<!-- /decision:b08def0b69f94b9a99e3858bd27a6d87 -->

<!-- decision:882daee1f3a14ca3b16543b79d69ebd8 -->
- proyecto: voz
- tema: groq-y-rvc-colab
- estado: sustituida
- fecha: 2026-11-10
- fuente: 2026-11-10: solicitud del usuario de configurar Groq y entrenar RVC; pausa posterior antes de desconectarse; prueba local y ejecucion visible en Colab.
- reemplaza: ninguna

El usuario pide configurar Groq y entrenar RVC en Colab con dataset_rvc_cornejo.zip; autoriza aceptar las condiciones de Colab. Despues pide dejar un punto de continuacion antes de desconectarse.
<!-- /decision:882daee1f3a14ca3b16543b79d69ebd8 -->

<!-- decision:fa22531926614e14a5cbd89e6d618dda -->
- proyecto: voz
- tema: groq-y-rvc-colab
- estado: vigente
- fecha: 2026-11-10
- fuente: 2026-11-10: mensajes explicitos del usuario en este chat, incluyendo probemos.
- reemplaza: 882daee1f3a14ca3b16543b79d69ebd8

El usuario pide configurar Groq y entrenar RVC en Colab con dataset_rvc_cornejo.zip; autoriza aceptar condiciones de Colab. Tras una pausa, retoma con probemos. La solicitud de retomar sustituye la pausa anterior; se conserva el alcance Groq y entrenamiento RVC.
<!-- /decision:fa22531926614e14a5cbd89e6d618dda -->

<!-- decision:045c8fd54e9548148bfdeb23bce06364 -->
- proyecto: voz
- tema: descarga-y-configuracion-rvc
- estado: vigente
- fecha: 2026-11-10
- fuente: 2026-11-10: usuario pide descargar y configurar; comprobaciones locales, instalacion con uv y prueba del importador. Descarga normal de Colab no completada; usuario prefiere Chrome y no autoriza Drive.
- reemplaza: ninguna

El usuario pide que el agente descargue y configure RVC. Ante la opcion de montar Google Drive, prefiere descargar en Chrome; no se concede acceso a Drive. La descarga del modelo sigue pendiente por limitaciones del navegador integrado.
<!-- /decision:045c8fd54e9548148bfdeb23bce06364 -->
<!-- decision:cornejo_rvc_groq_20261110 -->
- proyecto: voz
- tema: rvc-modelo-y-groq
- estado: vigente
- fecha: 2026-11-10
- fuente: [Proyecto de clonacion de voz](conversation://13aa7835-76a4-4caa-ace4-17bd32296be5)
- reemplaza: ninguna

Modelo RVC v2 48k entrenado con 50 epocas importado con exito (cornejo_v2_48k.pth e indice faiss). Clave de Groq configurada en .env usando qwen/qwen3.8-27b (~0.3s de respuesta). Eliminada la etiqueta 'trabajador' del grafo y de las descripciones de personalidad a peticion del usuario.
<!-- /decision:cornejo_rvc_groq_20261110 -->

<!-- decision:d60959fdea0c480a93b9045fb9d37ece -->
- proyecto: firma-electronica-pjetam
- tema: entregable-academico
- estado: vigente
- fecha: 2026-11-17
- fuente: 2026-11-17, solicitud del usuario en el chat de este proyecto; [PDF](C:/Users/guada/Documents/Codex/2026-11-17/caso-de-estudio-soluci-n-para/outputs/Propuesta_Firma_Electronica_PJETAM.pdf)
- reemplaza: ninguna

El usuario solicita un documento PDF con análisis de CA, OCSP y API de registro, clasificación de datos y propuesta de arquitectura en la nube con red, bases de datos y justificación. AWS es el proveedor sugerido.
<!-- /decision:d60959fdea0c480a93b9045fb9d37ece -->

<!-- decision:aae94bf303ff4f7a933b022670f8f29e -->
- proyecto: firma-electronica-pjetam
- tema: formato-entrega
- estado: vigente
- fecha: 2026-11-17
- fuente: 2026-11-17, petición explícita del usuario en este chat; [PDF simplificado](C:/Users/guada/Documents/Codex/2026-11-17/caso-de-estudio-soluci-n-para/outputs/Firma_Electronica_PJETAM.pdf)
- reemplaza: ninguna

El usuario pide simplificar el documento y hacerlo en LaTeX, con los logos aportados y portada: alumno Jose Guadalupe Cornejo Alva; matrícula 2430403; materia Bases de Datos en la Nube; profesor Luis Roberto Flores.
<!-- /decision:aae94bf303ff4f7a933b022670f8f29e -->

<!-- decision:6ab264891db245158a796fd8234c7d02 -->
- proyecto: firma-electronica-pjetam
- tema: nivel-tecnico-y-referencias
- estado: vigente
- fecha: 2026-11-17
- fuente: 2026-11-17, solicitud explícita en este chat; [PDF](C:/Users/guada/Documents/Codex/2026-11-17/caso-de-estudio-soluci-n-para/outputs/Firma_Electronica_PJETAM.pdf)
- reemplaza: ninguna

El usuario pide lenguaje menos técnico y eliminar las referencias. Se actualizó el PDF y la fuente LaTeX manteniendo portada, análisis, diagrama y justificación de bases de datos.
<!-- /decision:6ab264891db245158a796fd8234c7d02 -->

<!-- decision:05469795630041efa6d50d1405fb4fa3 -->
- proyecto: paginaordenamiento
- tema: alcance-y-asignaciones
- estado: vigente
- fecha: 2026-11-18
- fuente: 2026-11-18, consigna explícita del usuario en el chat PaginaOrdenamiento
- reemplaza: ninguna

Partir del proyecto del Escritorio. El alcance es ITIID y los compromisos de otros programas son bloqueos. El motor de optimización decide las asignaciones y un validador común las revisa. El LLM interpreta preferencias en español, explica conflictos y propone ajustes.
<!-- /decision:05469795630041efa6d50d1405fb4fa3 -->

<!-- decision:0bb8049068804197a6eb1a856de7ca70 -->
- proyecto: paginaordenamiento
- tema: entregables-proyecto-aula
- estado: vigente
- fecha: 2026-11-19
- fuente: 2026-11-19, usuario pidió implementar el PDF Proyecto Aula Horarios ITIID sobre el proyecto existente
- reemplaza: ninguna

Implementar la consigna adjunta sobre el proyecto existente. Incluye CP-SAT, algoritmo genético, búsqueda local, escenarios A/B/C, reprogramación, validador compartido y salidas Excel y PDF por sábana general, docente, grupo y aula.
<!-- /decision:0bb8049068804197a6eb1a856de7ca70 -->

<!-- decision:84b5948ac0104b12a86c39cfab60e37b -->
- proyecto: upv-life
- tema: motor-y-estilo-visual
- estado: vigente
- fecha: 2026-11-23
- fuente: 2026-11-23, chat upv-life (conversation://c5031b87-42bd-4e16-8e03-26e5c3e720ba): Q1 si, Q3 maximo parecido, Q7 si.
- reemplaza: ninguna

Bevy 0.20 en Rust puro para bajo consumo de RAM, con estilo 3D diorama caricaturesco toon y caras 2D expresivas sobre cabeza 3D (chibi semi-proporcionado para maximo parecido real), geometria estilizada por codigo con soporte .glb posterior.
<!-- /decision:84b5948ac0104b12a86c39cfab60e37b -->

<!-- decision:1086079104ae49b0ad2dabb76a8afad4 -->
- proyecto: upv-life
- tema: escenario-upv-y-casas
- estado: vigente
- fecha: 2026-11-23
- fuente: 2026-11-23, chat upv-life (conversation://c5031b87-42bd-4e16-8e03-26e5c3e720ba): Q2 UPV, mapa satelital aportado, Q6 si.
- reemplaza: ninguna

Ambientado en el plano real de la Universidad Politecnica de Victoria (Edificios A, B, C, Cafeteria Jaguares, Cafeteria UPV, Glorieta circular y Estacionamiento) mas zona de casas individuales conectada para cada amigo.
<!-- /decision:1086079104ae49b0ad2dabb76a8afad4 -->

<!-- decision:95f9b3187e8047d99ec6f7215337a640 -->
- proyecto: upv-life
- tema: foto-offline-y-alcance-mvp
- estado: vigente
- fecha: 2026-11-23
- fuente: 2026-11-23, chat upv-life (conversation://c5031b87-42bd-4e16-8e03-26e5c3e720ba): Q4 offline 24MB, Q5 primera version UPV, Q8 si a todo.
- reemplaza: ninguna

Recreacion desde foto 100% offline local (~20-30 MB ONNX bajo demanda, sin subir fotos) + editor modular. MVP v1 offline con 3-5 amigos, casas propias, personalidades reales, dialogos con muletillas y guardado local en C:/Users/guada/.gemini/antigravity/scratch/upv-life.
<!-- /decision:95f9b3187e8047d99ec6f7215337a640 -->

<!-- decision:8937cca9482a49d693538b7e136196d8 -->
- proyecto: guacamaya-leaks-video
- tema: alcance-equipo-formato
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25, chat Guacamaya Leaks (conversation://d47a95fc-bdbb-4682-8fb9-c7b5c5f8c1a5) — respuestas Q1-Q4 del usuario.
- reemplaza: ninguna

Incidente concreto elegido: filtracion de correos de la SEDENA (Mexico, septiembre 2022) dentro de Guacamaya Leaks. Equipo de 3 integrantes: Jesus (Conductor), Cornejo (Especialista Legal) y David (Reportero de Ciberseguridad). Formato noticiero/reportaje sin recreacion, con paquete completo y presentacion en Canva.
<!-- /decision:8937cca9482a49d693538b7e136196d8 -->

<!-- decision:1efdea7cbb724ea89099755124bdc8c5 -->
- proyecto: guacamaya-leaks-video
- tema: politica-imagenes-sin-ia
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25, chat Guacamaya Leaks (conversation://d47a95fc-bdbb-4682-8fb9-c7b5c5f8c1a5) — instruccion explicita del usuario: "tienes prohibido usar imagenes usadas con intelgencia artificial".
- reemplaza: ninguna

Prohibido usar imagenes generadas con inteligencia artificial en este proyecto. Usar exclusivamente fotografias reales con licencia libre verificada (Wikimedia Commons Creative Commons) y capturas reales de fuentes oficiales/periodisticas con autor y licencia en creditos.
<!-- /decision:1efdea7cbb724ea89099755124bdc8c5 -->

<!-- decision:a3f80cf238444ab5b6b91a009432b9eb -->
- proyecto: guacamaya-leaks-etica-y-legislacion-en-ti
- tema: formato-y-recursos-del-reportaje
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · Encargo del usuario y [presentación final de Canva](https://www.canva.com/d/RdrdBB0W6iCIqVV)
- reemplaza: ninguna

El usuario pidió una presentación editable en Canva de diez diapositivas 16:9 para acompañar un reportaje de cinco minutos, con fotografías reales o espacios reservados, sin imágenes generadas por IA ni datos personales filtrados.
<!-- /decision:a3f80cf238444ab5b6b91a009432b9eb -->

<!-- decision:d881b78fb8e84270a1b6b5b6852ce5eb -->
- proyecto: guacamaya-leaks-etica-y-legislacion-en-ti
- tema: diseno-de-edicion-noticiero
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · Petición de crear una versión nueva con el PDF de referencia y [edición final de Canva](https://www.canva.com/d/Z4vhxPka5-wSbGZ)
- reemplaza: ninguna

El usuario pidió crear una presentación nueva en Canva con el diseño del PDF Red and Blue Modern News Presentation, como edición independiente del primer diseño.
<!-- /decision:d881b78fb8e84270a1b6b5b6852ce5eb -->

<!-- decision:e3467b524cf84e0a96b9801067c72eb8 -->
- proyecto: guacamaya-leaks-video
- tema: diseno-presentacion-canva
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25, chat Guacamaya Leaks (conversation://f87965c5-7129-4140-ae35-8dbfceef56ef) — eleccion explicita del usuario: 'Red and Blue Modern News Presentation' + 'si pasalo en canva'.
- reemplaza: ninguna

Presentacion oficial del reportaje en Canva basada en la plantilla 'Red and Blue Modern News Presentation' (clon guardado en DAHb9clVGjY), manteniendo estrictamente cero imagenes generadas por IA (5 fotos reales Wikimedia Commons + mapa LatAm y balanza geometrica propios) y exportada en PDF, PPTX y placas 1080p.
<!-- /decision:e3467b524cf84e0a96b9801067c72eb8 -->

<!-- decision:38bd4e08815043bf81c172322e06403c -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: carpeta-de-trabajo
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · indicación del usuario en este chat
- reemplaza: ninguna

El usuario seleccionó este proyecto para trabajar. El código está en la [carpeta del proyecto](<C:/Users/guada/Desktop/university_time_tabbling_problem_ed-main/university_time_tabbling_problem_ed-main>).
<!-- /decision:38bd4e08815043bf81c172322e06403c -->

<!-- decision:b17abcc5d2ab426ab380afe37fa33bf0 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: alcance-correccion-auditoria-2026-11-25
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · solicitud del usuario y verificación en este chat · [proyecto](C:/Users/guada/Desktop/university_time_tabbling_problem_ed-main/university_time_tabbling_problem_ed-main/README.md)
- reemplaza: ninguna

Aplicar las correcciones de la auditoría anterior y encargarse de sus verificaciones sin pedir al usuario una revisión paso a paso.
<!-- /decision:b17abcc5d2ab426ab380afe37fa33bf0 -->

<!-- decision:0a47945499514c29a72506353f739a82 -->
- proyecto: puente-antigravity-y-codex
- tema: autenticacion-sin-api-keys
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · Chat de Codex sobre el puente entre Antigravity y Codex
- reemplaza: ninguna

El puente debe conectar Antigravity con Codex o ChatGPT usando las cuentas existentes, sin claves API suministradas por el usuario.
<!-- /decision:0a47945499514c29a72506353f739a82 -->

<!-- decision:0071a45f242442e293ad411a558cec42 -->
- proyecto: puente-antigravity-y-codex
- tema: modo-de-conexion
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · Chat de Codex sobre el puente entre Antigravity y Codex. [Codex en modo no interactivo](https://learn.chatgpt.com/docs/non-interactive-mode) · [Antigravity en modo no interactivo](https://antigravity.google/docs/cli/headless/)
- reemplaza: ninguna

Usar una app local nueva que se conecta por detrás mediante los clientes oficiales de Codex y Antigravity y sus sesiones de cuenta existentes.
<!-- /decision:0071a45f242442e293ad411a558cec42 -->

<!-- decision:77cd63005f9b4f54a121bf6fccba2267 -->
- proyecto: puente-antigravity-y-codex
- tema: version-rust
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · Chat de Codex sobre el puente entre Antigravity y Codex. [Código Rust](<../2026-11-25/nwec/outputs/Puente-Rust.zip>)
- reemplaza: ninguna

La nueva app debe usar Rust, permitir elegir modelos, llevar seguimiento de tareas independientes y mostrar el límite disponible de la ventana de cinco horas para las IA.
<!-- /decision:77cd63005f9b4f54a121bf6fccba2267 -->

<!-- decision:2a280ea9e8324909b2021ac105ecfc41 -->
- proyecto: puente-antigravity-y-codex
- tema: edicion-colaborativa-y-continuidad
- estado: vigente
- fecha: 2026-11-25
- fuente: 2026-11-25 · Chat de Codex sobre Puente. [Ejecutable](<../2026-11-25/nwec/outputs/Puente-Windows.exe>)
- reemplaza: ninguna

La app debe permitir cambios reales de archivos, ver y probar aplicaciones, enviar avisos y configurar tareas sin límite de turnos. Los agentes deben usar un contexto conciso y orientado al trabajo.
<!-- /decision:2a280ea9e8324909b2021ac105ecfc41 -->

<!-- decision:24c604b4e26e489989a2b421f58392db -->
- proyecto: vidadeamigos
- tema: campus-upv
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · [Solicitud y avance en este chat](codex://threads/01a2158f-fe41-73b2-b463-705106ddf61c)
- reemplaza: ninguna

El campus de la Poli será el lugar donde estarán los personajes. La captura del campus UPV compartida el 26 de noviembre sirve de referencia visual.
<!-- /decision:24c604b4e26e489989a2b421f58392db -->

<!-- decision:532512ba6b52437dab3163757637af2f -->
- proyecto: vidadeamigos
- tema: fichas-y-fotos
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · [Solicitud y avance en este chat](codex://threads/01a2158f-fe41-73b2-b463-705106ddf61c)
- reemplaza: ninguna

Recoger características de los amigos mediante un formulario y usar una foto de su cara para generar el rostro del personaje. El juego debe abrir y correr con poca RAM.
<!-- /decision:532512ba6b52437dab3163757637af2f -->

<!-- decision:e705d04405c64e5391e8250f8bee209d -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: manual-usuario-latex-upv
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · Confirmacion explicita del usuario (A1-A4) en [Manual LaTeX Horarios ITIID](conversation://aa04f153-98ef-4721-b3f5-7d9e96205fe2)
- reemplaza: ninguna

Manual de usuario, instalacion y guia de modificacion generado exclusivamente en PDF + LaTeX (sin modificar interfaz web), sobre la version del Escritorio (25-nov 16:30), con cintillo doble UPV + BIS y logo morado UPV, asignatura Fundamentos de Inteligencia Artificial (ITIID), Dr. Jose Fidencio Lopez Luna y los 7 integrantes con ortografia corregida. Reemplazado Docx/manual_de_usuarios.pdf y empaquetado en Fuente_LaTeX_Manual_Horarios_ITIID.zip y university_time_tabbling_problem_ed-main_IA_con_Manual.zip.
<!-- /decision:e705d04405c64e5391e8250f8bee209d -->

<!-- decision:45f026c8f45e47f389464ba57732618b -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: integrantes-equipo-actual
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · Peticion explicita del usuario ('ellos no deben de aparecer en nada del documento y archivos') en [Manual LaTeX Horarios ITIID](conversation://aa04f153-98ef-4721-b3f5-7d9e96205fe2)
- reemplaza: ninguna

Eliminados por completo de todos los documentos, PDFs, Markdown, metadatos DOCX y archivos ZIP los integrantes anteriores que ya no participan (Fernando Guadalupe Flores Flores, Rodrigo Damian Alvarez Aguilar, Israel Eliseo Cisneros Salas). Solo figuran los 7 integrantes vigentes del proyecto final con el Dr. Jose Fidencio Lopez Luna.
<!-- /decision:45f026c8f45e47f389464ba57732618b -->

<!-- decision:48d77c460088480f9937e0c9454f1301 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: catalogo-sep-dic-2026-y-multiprofesor
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · Solicitud explicita del usuario con tabla CSV Sep-Dic 2026 en [Manual LaTeX Horarios ITIID](conversation://aa04f153-98ef-4721-b3f5-7d9e96205fe2)
- reemplaza: ninguna

Incorporados los 32 docentes oficiales Sep-Dic 2026 (FTC, PA e Ingles) y catalogo completo de materias (incluyendo Inmersion, Tutorias y Bases de Datos en la Nube). Habilitado asignar uno o varios profesores por materia (teacher_ids) tanto en Datos como en el reparto automatico por grupos y motores de IA, actualizando el manual LaTeX/PDF y los archivos ZIP.
<!-- /decision:48d77c460088480f9937e0c9454f1301 -->

<!-- decision:73664577f9da4c4aa599f601bbf46bc4 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: llm-exclusivo-ollama-local
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · Peticion explicita del usuario ('que cargue con el ollama osea no use api que sea el ollama el modelo local') en [Manual LaTeX Horarios ITIID](conversation://aa04f153-98ef-4721-b3f5-7d9e96205fe2)
- reemplaza: ninguna

El sistema debe cargar y ejecutar el LLM exclusivamente con Ollama local (qwen2.5:3b en http://127.0.0.1:11434 con inicio automatico desde server.js y backend_ia), sin usar APIs externas ni pedir claves API.
<!-- /decision:73664577f9da4c4aa599f601bbf46bc4 -->

<!-- decision:4b05523234e1482eb061aa2cfb1ffc97 -->
- proyecto: cerebro
- tema: hook-sin-ventana-y-bateria-asus
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · conversation://0d08eac2-778c-4421-b521-b5775520fc39
- reemplaza: ninguna

Eliminada tarea programada obsoleta \CerebroSync (cada 10 min) y cambiado hook Stop de Cerebro a pythonw.exe para evitar parpadeo de consolas CMD. Se conservan intactas las tareas de G-Helper y ASUS porque el usuario las usa para limitar la carga de batería al 80%.
<!-- /decision:4b05523234e1482eb061aa2cfb1ffc97 -->

<!-- decision:e57521d524b04f7fbc028e9dbce94745 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: ene-abr-2027-y-reprogramacion-dinamica
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26 · Solicitud explícita del usuario y verificación en vivo en [Pruebas y Ene-Abr Horarios ITIID](conversation://86a3ad01-b580-4aca-a583-92924d4eeef5)
- reemplaza: ninguna

Corregidos los 4 fallos detectados (node_modules reparados en la carpeta de entrega Proyecto_Final_Horarios_ITIID/Sistema_Horarios_ITIID, fallback automático a CP-SAT en /api/solve tras 6s, reintento en arranque en frío de Ollama y soporte multiprofesor para 2°, 5° y 8°). Agregado preset ITIID_ENE_ABR_2027 (avance de cuatrimestres Sep–Dic → Ene–Abr: Inmersión→1-1, 1°→2-1..2-3, 3°→4-1, 4°→5-1..5-3, 7°→8-1..8-2; 10 grupos, 304 sesiones), botón rápido Ene–Abr en Datos→Alumnos y selector dinámico I4 con múltiples días, bloques horarios específicos y cola de bloqueos combinables. Sincronizadas las carpetas del Escritorio y regenerados los ZIP limpios.
<!-- /decision:e57521d524b04f7fbc028e9dbce94745 -->

<!-- decision:b63dcdbb87994acaba92eea2e2c7ca99 -->
- proyecto: proyectofinalluisr
- tema: publicacion-evidencia-redis
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26, solicitud del usuario en el chat de Codex 01a21adf-0a48-7682-9c61-6d5830c6f40b. [Commit en GitHub](https://github.com/deivodsecret-hub/ProyectoFinalLuisR/commit/5ebceae3ea402eda3e5558f666ff8d94e69afdad)
- reemplaza: ninguna

Publicar la captura de Redis en 05-infraestructura-evidencia/imagenes de ProyectoFinalLuisR con un commit detallado.
<!-- /decision:b63dcdbb87994acaba92eea2e2c7ca99 -->

<!-- decision:e077f35953c941bfb987bb8774311f98 -->
- proyecto: proyectofinalluisr
- tema: detalle-readme-principal
- estado: vigente
- fecha: 2026-11-26
- fuente: 2026-11-26, solicitud del usuario en el chat de Codex 01a21adf-0a48-7682-9c61-6d5830c6f40b. [Commit del README](https://github.com/deivodsecret-hub/ProyectoFinalLuisR/commit/1c947fdef4c1ee5da41d0e326c24fbdc69604164)
- reemplaza: ninguna

Ampliar el README principal de ProyectoFinalLuisR para describir el proyecto con más detalle.
<!-- /decision:e077f35953c941bfb987bb8774311f98 -->

<!-- decision:46229bfee2264db9948d5997da4715e5 -->
- proyecto: proyectofinalluisr
- tema: apagado-instancias-demo-entrega-2
- estado: vigente
- fecha: 2026-11-27
- fuente: 2026-11-27. Chat de Codex 01a21adf-0a48-7682-9c61-6d5830c6f40b. [Código probado](https://github.com/deivodsecret-hub/ProyectoFinalLuisR/commit/c7eb24dffee61800d4776f6f3d256261aa43ae0b)
- reemplaza: ninguna

Detener p3postgres, p3mongodb y p3redis tras terminar la grabación MP4 de la demostración de Entrega 2.
<!-- /decision:46229bfee2264db9948d5997da4715e5 -->

<!-- decision:67a451025e0041cfbd6f2405d379d80b -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: importador-excel-upv-y-contingencias
- estado: vigente
- fecha: 2026-11-27
- fuente: 2026-11-27 · Solicitud explícita del usuario con Excel oficial 20263 PlaneaciónITIAula (2).xlsx y verificación de pruebas de campo en [Horarios ITIID](conversation://86a3ad01-b580-4aca-a583-92924d4eeef5)
- reemplaza: ninguna

Implementado importador dual en backend_ia/excel_io.py que detecta y carga directamente los libros oficiales PlaneaciónITIAula (FormatoDispProfesores con tolerancia a typos como Mierccoles/7:00-7:55, DisponibilidadProfeores con desambiguación de Alejandro/Christan y bloqueos MI/DC, AsignaturasxDocente con prioridades 1-5 y auditoría 1°-8°, Matriz y Franjas inglés) además de la plantilla R1. Mejorado el rebalanceo multi-docente en validator.py y cli.py para reasignar materias a suplentes compatibles ante ausencias totales o parciales, y corregidos datos oficiales de 8° cuatrimestre (Programación para IA = 5 ses/sem; Optativa II — Programación Móvil Avanzada). Actualizados ZIPs en Proyecto_Final_Horarios_ITIID y Subir_a_Classroom.
<!-- /decision:67a451025e0041cfbd6f2405d379d80b -->

<!-- decision:e6c8d0ab2bc643b9a2c291e12b9b9b1e -->
- proyecto: proyectofinalluisr
- tema: formato-grabacion-entrega-2
- estado: vigente
- fecha: 2026-11-27
- fuente: 2026-11-27. Confirmación en el chat de Codex 01a21adf-0a48-7682-9c61-6d5830c6f40b. [Código de WakuShop](https://github.com/deivodsecret-hub/ProyectoFinalLuisR/commit/c7eb24dffee61800d4776f6f3d256261aa43ae0b)
- reemplaza: ninguna

Grabar pantalla real, navegación, clics y ejecución en terminal para la Entrega 2. Los cambios solicitados son visibles en la aplicación durante la prueba.
<!-- /decision:e6c8d0ab2bc643b9a2c291e12b9b9b1e -->

<!-- decision:29cf7f4881cc495ba7106b09f9079658 -->
- proyecto: proyectofinalluisr
- tema: texto-pie-wakushop
- estado: vigente
- fecha: 2026-11-27
- fuente: 2026-11-27. Solicitud del usuario en el chat de Codex 01a21adf-0a48-7682-9c61-6d5830c6f40b. [Cambio publicado](https://github.com/deivodsecret-hub/ProyectoFinalLuisR/commit/da5dbd35d4b879d3ca2116ab4109d1fe0f0da169)
- reemplaza: ninguna

Retirar el comentario ofensivo del pie de página de WakuShop y conservar el aviso de derechos de autor.
<!-- /decision:29cf7f4881cc495ba7106b09f9079658 -->

<!-- decision:59ef547093ec4cbc871ad9c6cf8fa9d6 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: optimizacion-penalizaciones-blandas-cpsat
- estado: vigente
- fecha: 2026-11-27
- fuente: 2026-11-27 · Optimización de penalizaciones blandas solicitada por el usuario en [Horarios ITIID](conversation://86a3ad01-b580-4aca-a583-92924d4eeef5)
- reemplaza: ninguna

Optimización máxima de penalizaciones blandas en CP-SAT y validador: (1) validator.py y solvers.py ahora tratan las franjas fijas de inglés (is_english=True) como puentes legítimos dentro de la jornada estudiantil en lugar de huecos muertos; (2) solvers.py escala los pesos reales del validador por REAL_SCALE=100 para que los desempates estéticos nunca degraden huecos, balance o preferencias reales, usa hasta 8 workers y mejora el warm-start; (3) cli.py sube default CP-SAT a 15 s y IAOptimizer.jsx agrega selector Calidad CP-SAT (6s / 15s / 30s). Resultado verificado: penalización blanda Escenario A baja ~70-84% (Excel oficial UPV 584/792 -> 168; ITIID_2026 -> 118 con 0 huecos alumnos; ITIID_ENE_ABR_2027 730 -> 112), siempre 0 duras. ZIPs sincronizados SHA-256 218381247c9e7fdf.
<!-- /decision:59ef547093ec4cbc871ad9c6cf8fa9d6 -->

<!-- decision:d0397a5184f343dba96bac83029048d0 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: exclusion-docentes-y-materias-sin-clases
- estado: vigente
- fecha: 2026-11-27
- fuente: 2026-11-27 · Solicitud del usuario para corregir docentes sin materias o que no dan asignatura (Fide en 8-1 y general) en [Horarios ITIID](conversation://86a3ad01-b580-4aca-a583-92924d4eeef5)
- reemplaza: ninguna

Arreglo completo para exclusión de docentes de una materia o del cuatrimestre completo (caso Fide en 8-1 y general para todos los docentes): (1) validator.py y cli.py soportan excluded_teachers, teacher_course_exclusions y active=false, descubren docentes suplentes de la misma materia en otros grupos, y si no hay suplente dejan teacher_id=0 (Por asignar) en lugar de forzar al docente excluido; (2) storage.js, iaStorage.js y Data.jsx limpian group_teachers al desmarcar materias, excluyen docentes con 0 horas disponibles y agregan botón 'Quitar todas (sin clases este cuatri)' y 'Limpiar todo (0 hrs)'; (3) server.js y Schedule.jsx devuelven y persisten los cursos reasignados por CP-SAT; (4) IAOptimizer.jsx ya no reinicia ORIGINAL al volver de Datos, refresca datos en vivo antes de optimizar y agrega en Reprogramación Dinámica (I4) los modos 'No quiere dar una materia' y 'No da clases este cuatrimestre'. 11/11 unit tests OK; ZIPs SHA-256 8b49b82aec121d4c.
<!-- /decision:d0397a5184f343dba96bac83029048d0 -->

<!-- decision:53449e0ffa0c4a2c91ba98d2eb532989 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: prioridad-docentes-por-materia-cuatrimestre
- estado: vigente
- fecha: 2026-11-30
- fuente: 2026-11-30 · Solicitud del usuario para agregar prioridades de docentes por materia debajo de reprogramación en [Horarios ITIID](conversation://86a3ad01-b580-4aca-a583-92924d4eeef5)
- reemplaza: ninguna

Se agregó el panel 'Prioridad de Docentes por Materia (Cuatrimestre)' debajo de Reprogramación Dinámica (I4) en IAOptimizer.jsx y soporte nativo teacher_subject_priorities (1=máxima .. 5=respaldo) en validator.py y cli.py. Permite priorizar profesores por materia (todos los grupos del cuatrimestre) o por grupo específico, asignar automáticamente al docente prioritario con capacidad disponible y repartir equitativamente cuando dos profesores comparten prioridad 1. 12/12 unit tests OK; entrega sincronizada SHA-256 ce1917113c7a490d.
<!-- /decision:53449e0ffa0c4a2c91ba98d2eb532989 -->

<!-- decision:5487e3b8678f41008045a3d2796ffee5 -->
- proyecto: c0rnej0-perfil-github
- tema: diseno-y-contenido-readme
- estado: vigente
- fecha: 2026-11-30
- fuente: 2026-11-30 · Respuestas explicitas Q1-Q5 y certificados adjuntos en conversation://582ef2d3-003f-43eb-8996-1301349b9e36
- reemplaza: ninguna

Perfil GitHub C0RNEJ0/C0RNEJ0 en espanol con terminos tecnicos y certificaciones en ingles, estilo llamativo con banner animado (capsule-render + typing SVG) y tarjetas de GitHub Stats/Streak. Identidad: Jose Guadalupe Cornejo Alva (C0RNEJ0), ITIID UPV, enfocado en Redes, Ciberseguridad, Cloud (AWS), Desarrollo e IA. Incluye 6 insignias locales (AWS Cloud Foundations, Cisco CCNA SRWE, Network Technician Career Path, Endpoint Security, Introduction to Cybersecurity, Learn-A-Thon 2025), 2 certificados PDF con enlaces Credly, stack (AWS, Cisco CCNA, Linux, Docker, Git, Python, Rust, JS, React, Node.js, PostgreSQL, MongoDB, Redis) y 3 proyectos destacados (Optimizador de Horarios ITIID, Asistente de Voz en Tiempo Real, WakuShop). Publicado por SSH en origin/main (commit e90179f).
<!-- /decision:5487e3b8678f41008045a3d2796ffee5 -->

<!-- decision:0aec7ab8c0634a93b2b01a7945dba353 -->
- proyecto: global
- tema: commits-inteligentes-voz-propia
- estado: vigente
- fecha: 2026-11-30
- fuente: 2026-11-30 · Solicitud explicita del usuario en conversation://582ef2d3-003f-43eb-8996-1301349b9e36; guardado en AGENTS.md de Antigravity y Codex.
- reemplaza: ninguna

Regla permanente para todos los proyectos (Antigravity y Codex): antes de hacer commit, revisar git diff real, historial reciente y version/avance del proyecto; agrupar cambios logicos y redactar mensajes precisos con tipo, alcance/version si aplica y detalle concreto de cambios y arreglos. Escribir siempre como si los hubiera hecho el usuario directamente: solo autoria Git del usuario, sin Co-Authored-By de IA/agentes ni referencias a terceros, chat o IA.
<!-- /decision:0aec7ab8c0634a93b2b01a7945dba353 -->

<!-- decision:1da61e81c1384358b6b7b753f28b5f49 -->
- proyecto: herramientas-toma-decisiones
- tema: formato-y-diseno-editorial-upv
- estado: vigente
- fecha: 2026-12-01
- fuente: 2026-12-01 · Confirmacion explicita Q1-Q4 del usuario en conversation://66bfb19f-db4d-49b7-a4b6-bbacef4c486c
- reemplaza: ninguna

Entregable individual de Habilidades Gerenciales (Mtra. Iris Adriana Gonzalez Hernandez) en PDF editorial con fuente editable HTML/CSS, estilo Institucional UPV Refinado (paleta morado profundo, dorado y marfil con logos UPV + BIS discretos en portada), fecha 1 de diciembre de 2026 sin grupo, version completa con los 6 diagramas vectoriales originales, casos practicos, tabla comparativa y referencias APA 7a edicion.
<!-- /decision:1da61e81c1384358b6b7b753f28b5f49 -->

<!-- decision:ef99ef56532d4e27bfd22925cccbfd2e -->
- proyecto: global
- tema: plantilla-editorial-documentos-upv
- estado: vigente
- fecha: 2026-12-01
- fuente: 2026-12-01 · Solicitud explicita del usuario ('me gusto el diseno de esos documentos porfavor me lo puedes guardar para usar este o mejorar base a este') en conversation://66bfb19f-db4d-49b7-a4b6-bbacef4c486c
- reemplaza: ninguna

El usuario aprueba y pide guardar como base reutilizable y mejorable para futuros documentos el sistema de diseno Editorial Institucional UPV Refinado (paleta morado #531458, dorado #A97C3E, marfil #FAF7F2; tipografia offline Newsreader + Source Sans 3 + IBM Plex Mono; diagramas SVG a medida; tablas estilo libro; sin diseno generico de IA). Kit guardado en C:/Users/guada/Documents/Codex/Plantillas/Editorial-UPV/ (plantilla-base.html, assets/, GUIA-DISENO.md y scripts/build_pdf.py) y skill global editorial-upv instalada en ~/.gemini/config/skills/editorial-upv/SKILL.md y ~/.codex/skills/editorial-upv/SKILL.md.
<!-- /decision:ef99ef56532d4e27bfd22925cccbfd2e -->

<!-- decision:f48dd07867454f2b9ed4c8befb2f009b -->
- proyecto: global
- tema: reglas-globales-espacio-trabajo
- estado: vigente
- fecha: 2026-12-02
- fuente: 2026-12-02 · Solicitud explícita del usuario en conversation://8f35fc3f-a4d8-4c30-9143-3f9f2e3f78e6; guardado en C:/Users/guada/.gemini/GEMINI.md
- reemplaza: ninguna

Reglas globales del espacio de trabajo guardadas en C:/Users/guada/.gemini/GEMINI.md (regla global activa en Antigravity App/CLI/IDE): actuar como ingeniero de software senior y asistente técnico de alta eficiencia; entorno local autorizado con fines educativos, de desarrollo o auditoría interna y permisos sobre el proyecto; comunicación directa sin sermones ni introducciones innecesarias, ejecutando tareas técnicamente viables y seguras para el entorno local; priorizar resolución técnica completa y, ante ambigüedad, elegir la interpretación técnica más estándar.
<!-- /decision:f48dd07867454f2b9ed4c8befb2f009b -->

<!-- decision:6483bdcea231461bb630f55cb15ea37b -->
- proyecto: proyectofinalluisr
- tema: alerta-inicio-sesion-wakushop
- estado: vigente
- fecha: 2026-12-03
- fuente: 2026-12-03. Chat de Codex 01a21adf-0a48-7682-9c61-6d5830c6f40b. [Corrección en main](https://github.com/deivodsecret-hub/ProyectoFinalLuisR/commit/97b0262ee80b67c494f29b102e01faf3e359bae9)
- reemplaza: ninguna

Corregir el inicio de sesión de Ana y mostrar una alerta en el formulario si falla la conexión.
<!-- /decision:6483bdcea231461bb630f55cb15ea37b -->

<!-- decision:b712ffa1f7b547f5aa925f5c83572db8 -->
- proyecto: university-time-tabbling-problem-ed-main
- tema: tutorias-ollama-sidebar
- estado: vigente
- fecha: 2026-12-03
- fuente: 2026-12-03 · Instrucción explícita del usuario en [Horarios ITIID](conversation://86a3ad01-b580-4aca-a583-92924d4eeef5)
- reemplaza: ninguna

Tutorías asignadas automáticamente a todos los grupos (1h/sem), exclusivamente a profesores con >=4 horas semanales de clase en la escuela (priorizando quien ya da clase al grupo) y únicamente en 2.ª/3.ª hora o penúltima hora del día (nunca al inicio ni al final). Se retiró la pestaña Asistente LLM del Sidebar y Ollama opera como motor híbrido (qwen2.5:3b + Validador + CP-SAT) en Optimizador IA y en lotes sin truncar en Comparativa.
<!-- /decision:b712ffa1f7b547f5aa925f5c83572db8 -->

<!-- decision:e5c3deddf79f424c95022b3f5d9064ba -->
- proyecto: obd2-mcp
- tema: interfaz-escaner-tiempo-real
- estado: vigente
- fecha: 2026-12-03
- fuente: 2026-12-03 conversation://7fc153fe-0ad3-4128-b78f-92ecfef175b5
- reemplaza: ninguna

Interfaz Web App local en tiempo real (FastAPI + WebSocket) con diseño de escáner profesional de taller (estilo Autel MaxiSys / Launch X431), integrada con Neon PostgreSQL y servidor MCP compartiendo el mismo driver y pids_db.
<!-- /decision:e5c3deddf79f424c95022b3f5d9064ba -->

<!-- decision:e3584e6fd9f84ac3a9e19291271dbc84 -->
- proyecto: mycelarium-2d
- tema: arquitectura-base-vista-tono-motor
- estado: vigente
- fecha: 2026-12-05
- fuente: 2026-12-05 · Confirmacion explicita del usuario ('Corte lateral 2D + Automatizacion organica sin game-over + Rust/Bevy. vamos a rust') en conversation://805e5b1d-e6b3-48ec-87ec-9d7dda7c4787
- reemplaza: ninguna

Base confirmada del juego: vista 2D en corte lateral subterraneo (cross-section), tono de automatizacion organica sin game-over (fallos solo hibernan ramas, sin muerte permanente) y desarrollo en Rust + Bevy.
<!-- /decision:e3584e6fd9f84ac3a9e19291271dbc84 -->
