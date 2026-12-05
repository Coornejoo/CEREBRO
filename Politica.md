# Política de memoria vigente · 2026-11-10

[[Cerebro]] · [[Decisiones]]

- Fuente de verdades confirmadas: `Decisiones.md`, con fecha, procedencia y enlaces. Cada decisión debe distinguir estado vigente, sustituido o pendiente. Las notas de proyectos son síntesis auxiliares; una propuesta o un resumen automático no confirma hechos.
- Recuperación normal: buscar solo decisiones y referencias del catálogo. Máximo cinco resultados de 1.000 caracteres. No leer `Chats/`, transcripciones, grafos ni catálogos completos en contexto. Un detalle puntual solicitado por el usuario permite recuperar únicamente el fragmento necesario y su fuente.
- Catálogo operativo: `catalogo.sqlite`, transacciones y WAL. `catalogo.json` y `grafo.json` quedan como instantáneas históricas, sin sincronización. Todo escritor nuevo debe usar `memoria.upsert` dentro de una transacción SQLite; no reescribir JSON compartido.
- El hook de Antigravity importa solo título y referencia breve (900 caracteres), con estado sin confirmar. No lee transcripciones ni modifica decisiones, notas o índices manuales.
- No se generan decisiones automáticas a partir del preview: el agente guarda síntesis confirmadas al cerrar avances, con pendientes separados. No registrar saludos, código intermedio ni pruebas descartadas como conocimiento vigente.
- Privacidad: `memoria.redact` oculta formatos conocidos de tokens, claves privadas y credenciales etiquetadas antes de persistir metadatos. Al guardar notas aplicar el mismo filtro; nunca guardar secretos. Es una defensa parcial: no detecta secretos arbitrarios ni elimina copias externas, historial de versiones o backups.
- Los historiales existentes se conservan como archivo excluido de búsqueda; no se han destilado ni validado automáticamente. El proyecto de voz mantiene su fuente propia: `C:/Users/guada/Desktop/Memoria proyecto de voz/Inicio - Memoria Codex.md`.

## Consulta semántica local

Usar el Python que ya incluye Sentence Transformers:

```powershell
& 'C:/Users/guada/AppData/Roaming/uv/tools/cocoindex-code/Scripts/python.exe' 'C:/Users/guada/Documents/Codex/Cerebro/memoria.py' search 'tema'
```

El modelo multilingüe está instalado localmente y su archivo principal pasó la verificación SHA256. La consulta usa local_files_only=True y procesa los textos localmente; no necesita descargar el modelo ni enviar las notas. La consulta devuelve similitudes, no certeza factual. Si falla el modelo, informar del fallo y buscar únicamente en Decisiones.md con texto y sinónimos; no ampliar a Chats/.


## Fichas y decisiones por proyecto · 2026-11-10

Acuerdos confirmados en el chat «con»: «sí a las 4» y «sí a ambas».

1. Al retomar un proyecto, ejecutar `gestionar.py retomar NOMBRE`. Usar una identidad estable por proyecto; si dos proyectos comparten nombre, distinguirlos por su fuente o carpeta. Leer su ficha y las decisiones aplicables, nunca mezclar proyectos. La ficha contiene objetivo, estado, siguiente paso, fecha y procedencia; las decisiones siguen en Decisiones.md.
2. Crear la ficha solo al retomar el proyecto y actualizar únicamente campos con cambios comprobados. Lo desconocido se marca Por confirmar. `gestionar.py ficha entrada.json` conserva todo lo que esté fuera de su sección delimitada, incluidos los enlaces a bóvedas propias como Voz.
3. Al cerrar un avance, guardar decisiones explícitas sin pedir de nuevo una confirmación ya dada. `gestionar.py decision entrada.json` exige `confirmada: true` para hechos decididos por el usuario; usar false para inferencias y propuestas, que van a Pendientes.md. El agente determina el alcance a partir de las palabras del usuario; el sincronizador de metadatos no clasifica consentimiento.
4. Cada decisión tiene proyecto, tema estable, ID, fecha y fuente. Una nueva decisión explícita del mismo proyecto y tema marca la anterior como sustituida, conserva su texto y registra qué reemplaza. Informar del cambio brevemente. Si no está claro que exista reemplazo o cuál sea su alcance, registrar como pendiente y preguntar; no adivinar. Las decisiones antiguas sin estructura se normalizan solo cuando se usen; al reemplazarlas, marcar el párrafo anterior como histórico conservando su texto.
5. Las propuestas no son hechos y no reemplazan decisiones vigentes. Al retomar, revisar si una propuesta sigue pendiente o fue resuelta por una decisión explícita posterior; reflejar su estado sin borrar el historial.
6. La recuperación semántica acepta `--project NOMBRE`: limita fichas y decisiones al proyecto y reglas globales estructuradas. Las referencias de catálogo sin asignación comprobada no se incluyen en esta consulta. Retomar devuelve una ficha breve, hasta tres decisiones y un pendiente, con contadores si hay más; ampliar solo para una pregunta concreta. No se importan todos los historiales.
7. Ejecutar `evaluar.py` después de cambios en búsqueda o guardado. Pruebas.json contiene preguntas y conceptos esperados; evaluacion-ultima.json registra aciertos, procedencia y límites. Son pruebas pequeñas de regresión, no una garantía de exactitud para cualquier consulta. Añadir nuevas preguntas cuando un fallo real revele una carencia, usando expectativas confirmadas.

### Operación del agente

Para fichas y decisiones usar el Python normal instalado y estos comandos (los JSON son entradas de trabajo, nunca contienen secretos):

```powershell
& 'C:/Users/guada/AppData/Local/Programs/Python/Python312/python.exe' 'C:/Users/guada/Documents/Codex/Cerebro/gestionar.py' retomar 'Cerebro'
& 'C:/Users/guada/AppData/Local/Programs/Python/Python312/python.exe' 'C:/Users/guada/Documents/Codex/Cerebro/gestionar.py' ficha 'RUTA/entrada.json'
& 'C:/Users/guada/AppData/Local/Programs/Python/Python312/python.exe' 'C:/Users/guada/Documents/Codex/Cerebro/gestionar.py' decision 'RUTA/entrada.json'
```

Ficha: `{"proyecto":"Nombre","objetivo":"...","estado":"...","siguiente":"...","fuente":"fecha y enlace o referencia al chat"}`. Una actualización admite solo los campos cambiados y proyecto.
Decisión: `{"proyecto":"Nombre","tema":"clave-estable","texto":"...","fuente":"fecha y enlace o referencia al chat","confirmada":true}`.

Para evaluar usar el Python del entorno CocoIndex, que contiene el modelo y sus dependencias:

```powershell
& 'C:/Users/guada/AppData/Roaming/uv/tools/cocoindex-code/Scripts/python.exe' 'C:/Users/guada/Documents/Codex/Cerebro/evaluar.py'
```

Los escritores propios serializan modificaciones con SQLite, escriben notas mediante reemplazo atómico y comprueban cambios externos antes de guardar. No pueden controlar editores o programas ajenos que ignoren estas reglas. La captura de decisiones depende de que el agente cargue esta política durante el chat; no es un servicio que interprete todas las conversaciones en segundo plano.
