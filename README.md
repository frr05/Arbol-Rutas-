# MT v4

MT v4 convierte los PDF de una concesión de la DGC (MOP Chile) en un **árbol de nodos versionados**. Los PDF son las Bases de Licitación, las circulares aclaratorias y los decretos, convenios y resoluciones que vienen después.

En el árbol, la concesión se ordena como parte → capítulo → artículo → inciso. Cada inciso guarda sus versiones: qué acto lo cambió, con qué operación y cuál era el texto anterior. Los fragmentos de los demás actos quedan colgados del artículo o del tema que tratan.

**Todo el texto es literal de los PDF.** La visión transcribe las páginas. Después, el LLM solo devuelve números de línea, etiquetas de párrafo y trozos que el código busca literalmente en el texto: decide dónde va cada cosa y qué cambia, pero nunca escribe texto.

Concesiones procesadas: AVO, LOA, PCNP-2, RITP y CN (ver [`COMPARACION_CONCESIONES.md`](COMPARACION_CONCESIONES.md)).

## Salidas

Todo lo que se genera queda dentro de la carpeta de la concesión:

| Archivo | Qué es |
|---|---|
| `nodos_versionados.json` | El árbol. Es la fuente única de las demás salidas. |
| `DOCUMENTO_UNICO_<ID>.md` | Documento para leer: las Bases vigentes, con cada cambio citado y su texto anterior. |
| `CHUNKS_<ID>.jsonl` | Un chunk por nodo, generado desde el árbol (nunca desde el Markdown), con su ruta como contexto. |
| `TABLAS_<ID>.json` / `.sqlite` | Todas las tablas, transcritas con visión a JSON validado. |
| `revision/` | Lo que se puede revisar y corregir a mano (CSV con `;`), además de las métricas y la verificación. |

## Funcionamiento

El pipeline tiene dos fases. Entre ellas hay una revisión, que se hace antes de pagar la etapa más cara, `relaciones`.

### Fase 1 · Leer los PDF

1. **`vlm --todas`: transcripción.** Muse Spark (API de Meta) lee cada página del PDF como imagen y devuelve su texto. No se usa OCR.
2. **`texto`: líneas numeradas.** Une las páginas de cada documento en líneas numeradas (`cache/texto/<doc>.json`). Esos números de línea son la clave de todo lo que sigue. Esta etapa también marca como marginales los encabezados, pies, membretes y números de página que se repiten en muchas páginas; una línea marginal no entra al árbol.
3. **`tablas`: tablas a JSON.** Detecta las páginas con tablas y pide a la visión cada tabla como JSON validado, con filas del largo de los encabezados. Descarta los timbres de oficina y las tablas repetidas, y une las tablas que continúan en la página siguiente. El texto de la página no cambia: la tabla es una lectura aparte, colgada del nodo que cubre esas páginas.
4. **`actos`: ficha de cada documento.** Identifica qué es cada documento: Bases, circular, decreto, convenio o resolución, con su número y fecha. Para eso usa primero el nombre del archivo y el texto, y después el LLM. Separa los actos embebidos (una resolución que aprueba una circular dentro del mismo PDF) y los de precalificación, que son otro procedimiento.
5. **`bases`: estructura de las Bases.** Arma los artículos de las Bases con sus párrafos. Contrasta los encabezados del cuerpo con el índice de las propias Bases y se queda con la secuencia creciente más larga. Lo que falta lo busca primero por título y después con el LLM.

### Revisión

**`revisar`** no usa LLM. Genera `revision/revision_fase1.md` con avisos por reglas, una vista previa de los incisos y una muestra al azar de artículos y tablas, con sus páginas en PNG.

Después, el agente de Claude `revisor-incisos` compara esa muestra con los PDF y da el veredicto: seguir a la fase 2 o corregir antes. Los incisos que deben ir juntos se anotan en `revision/incisos_correcciones.csv`.

### Fase 2 · Aplicar los cambios y armar el árbol

6. **`fragmentos`: cortes de cada acto.** Corta cada acto en sus puntos numerados. Un punto solo corta si sigue la secuencia del acto (1, 2, 3…), para que los ítems de un texto citado no corten. Además, marca la sección de preguntas y respuestas de las circulares.
7. **`relaciones`: cambios de las circulares.** Para cada fragmento de circular, el LLM indica qué artículo y qué párrafo cambia y con qué operación: reemplazar párrafo, reemplazar texto ("donde dice / debe decir"), agregar, eliminar o agregar un artículo nuevo. Cada respuesta se valida contra el estado vigente. Si no pasa, se prueba con el siguiente modelo. Si pasa, se aplica y el artículo guarda la versión anterior.
8. **`vincular`: destino del resto.** Lo que no modifica las Bases (decretos, convenios, resoluciones, aclaraciones) se cuelga completo y literal del artículo que trata, de un tema o de las formalidades. Primero se aplican reglas (por ejemplo, una cita "numeral X de las Bases"), y el resto lo clasifica el LLM.
9. **`arbol`: el árbol de nodos.** Arma el árbol de nodos. Un inciso es un párrafo lógico: une los párrafos que la transcripción cortó, las listas de ítems con su introducción y las filas de tabla seguidas. Los fragmentos seguidos de un mismo acto que van al mismo destino quedan en un solo nodo.
10. **`ensamblar`: el documento único.** Produce el documento único. Cada artículo trae tres bloques: el texto vigente, los cambios (qué acto cambió qué párrafo, con «antes» → «después») y los otros actos que lo tratan. Una limpieza solo de presentación corrige signos y palabras cortadas en el Markdown, sin tocar el árbol.
11. **`chunks`: chunks desde el árbol.** Genera los chunks desde el árbol: un chunk por nodo y uno por fila de tabla. Las versiones anteriores llevan `vigente: false`.
12. **`verificar`: control final.** Controla que cada línea no marginal de los PDF aparezca exactamente una vez en el árbol, y que el documento único no tenga palabras ajenas al texto literal. Debe terminar en **"verificación OK"**.
13. **`metricas`: tiempo y costo.** Calcula páginas, nodos, relaciones aplicadas y pendientes, proveedor de cada respuesta, tiempo y US$ por concesión → `revision/metricas.md` y `COMPARACION_CONCESIONES.md`.

### Reglas que valen para todo el pipeline

- **Solo las circulares reescriben las Bases.** Los actos posteriores a la adjudicación modifican el contrato (obras, plazos, pagos) y van como fragmentos literales. En las preguntas y respuestas de una circular, un cambio se aplica solo si la respuesta lo instruye.
- **Orden de aplicación.** Primero van las Bases, luego los actos de las etapas 1–2 y después los de las etapas 3–5, por fecha. Cada cambio se resuelve sobre el texto ya modificado por los anteriores.
- **Spark primero.** La visión y las tareas de nodos (`actos_meta`, `bases_encabezado`, `relaciones`, `vincular`) se piden primero a Spark. OpenRouter queda de respaldo, con modelos de pago. En `revision/nodos_proveedor.csv` queda quién respondió cada consulta.
- **Caché.** Toda respuesta del LLM y de la visión se guarda, también las rechazadas por el validador. Repetir una etapa no vuelve a pagar, y la escritura es atómica: un corte no deja archivos a medias.
- **Nada específico de una concesión en el código.** Lo propio de cada una va en sus archivos de `revision/`.

## Organización

```
<Concesión>/
├── INDICE.md                     lista de documentos → IDs <ID>.D01, <ID>.D02…
├── 1_licitacion/ … 5_otros_documentos/   PDF originales
├── nodos_versionados.json, DOCUMENTO_UNICO_<ID>.md, CHUNKS_<ID>.jsonl, TABLAS_<ID>.*
├── cache/
│   ├── vlm/<doc>/pNNNN.json      texto de cada página
│   ├── texto/<doc>.json          líneas numeradas
│   ├── tablas/<doc>/pNNNN.json   tablas en JSON
│   ├── estructura/bases.json     artículos de las Bases
│   ├── fragmentos/<doc>.json     cortes de cada acto
│   └── llm/                      respuestas guardadas (meta/ = Spark)
└── revision/
    ├── revision_fase1.md, muestra/          revisión antes de la fase 2
    ├── actos.csv, estructura_bases.csv, relaciones.csv, vinculos.csv, pendientes.csv
    ├── *_correcciones.csv                   correcciones a mano
    ├── nodos_proveedor.csv, uso_etapas.md   quién respondió, tiempo y US$ por etapa
    └── metricas.md, verificacion.md
mt/        código, un módulo por etapa
main.py    línea de comandos
```

## Instalación

```bash
pip install -r requirements.txt
cp .env.example .env
```

En `.env` van `MODEL_API_KEY` (API de Meta, para Spark) y `OPENROUTER_API_KEY` (respaldo). Para el flujo actual se activan:

```bash
VISION_PROVEEDOR=meta
TEXTO_SOLO_VISION=si
NODOS_PROVEEDOR=meta
```

## Uso

```bash
# Fase 1
python main.py vlm --todas --proyecto AVO
python main.py texto --proyecto AVO
python main.py tablas --proyecto AVO
python main.py actos --proyecto AVO
python main.py bases --proyecto AVO

# Revisión
python main.py revisar --proyecto AVO

# Fase 2
python main.py fragmentos --proyecto AVO
python main.py relaciones --proyecto AVO
python main.py vincular --proyecto AVO
python main.py arbol --proyecto AVO
python main.py ensamblar --proyecto AVO
python main.py chunks --proyecto AVO
python main.py verificar --proyecto AVO
python main.py metricas --proyecto AVO
```

`vlm`, `tablas` y `relaciones` muestran el avance como porcentaje, tiempo transcurrido y hora estimada de término.

**Correcciones a mano.** Lo que se corrige en `revision/` manda sobre la detección y el LLM: `actos.csv`, `estructura_correcciones.csv`, `relaciones_correcciones.csv` e `incisos_correcciones.csv`. Para aplicarlo se rehacen `arbol`, `ensamblar`, `chunks` y `verificar`. Con `--reglas` ninguna etapa llama a la red: solo usa la caché.

**Prueba de regresión.** No hay tests: cualquier cambio en el código se valida con `arbol` + `chunks` + `verificar --reglas`.

## Fuera del alcance actual

- **RAG:** `embeddings`, `consultar` y `evaluar` vectorizan los chunks (`baai/bge-m3`) y responden preguntas citando. Siguen en el código, pero no son parte del flujo de la memoria.
- **Pipeline con OCR:** `ocr`, `marcar`, `comparar` y `vlm` sin `--todas` son el pipeline anterior, con Tesseract y rescate con visión. Ninguna concesión actual lo usa.

El detalle de cada módulo y de las reglas está en [`CLAUDE.md`](CLAUDE.md).
