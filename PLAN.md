# Plan · MT v4

## Objetivo

MT v4 construye, a partir de los PDF de una concesión de la DGC (Bases, circulares, decretos, convenios y resoluciones), un **árbol de nodos versionados** (`nodos_versionados.json`) con buena estructura. También extrae las **relaciones entre actos**: qué circular, decreto o convenio cambia o trata cada artículo de las Bases.

El método debe funcionar igual en concesiones distintas, sin nada específico de una de ellas en el código, para poder compararlas entre sí.

Del árbol salen las demás salidas: el documento único para leer (`DOCUMENTO_UNICO_<ID>.md`), los chunks (`CHUNKS_<ID>.jsonl`) y las tablas (`TABLAS_<ID>.json/.sqlite`). El RAG (embeddings, consultas y evaluación con preguntas) queda **fuera del alcance** de la memoria.

## Concesiones de estudio

| ID | Concesión | Tipo |
|---|---|---|
| AVO | Américo Vespucio Oriente, Príncipe de Gales – Los Presidentes | urbana · post reforma |
| CN | Sistema Oriente-Poniente (Costanera Norte) | urbana · pre reforma |
| PCNP-2 | Segunda Concesión Camino Nogales – Puchuncaví | interurbana · post reforma |
| LOA | Primera Concesión Vial Rutas del Loa | término anticipado |
| RITP | Ruta Interportuaria Talcahuano – Penco | — |

El tipo de cada concesión se edita en `concesiones.csv`. Las cinco se procesan con el mismo pipeline: sin OCR, con Muse Spark y con las mismas reglas. TERB y Camino de la Madera, los pilotos de MT-v3, quedaron fuera.

## Principios

1. **Solo cortar y pegar.** Ningún texto se reescribe ni se interpreta. El LLM devuelve números de línea, etiquetas de párrafo y trozos que el código busca literalmente.
2. **Solo las circulares reescriben las Bases.** Hay cuatro tipos de cambio: reemplazar un párrafo, cambiar un texto ("donde dice / debe decir"), agregar y eliminar. Los decretos, convenios y resoluciones modifican el contrato, y sus fragmentos van completos al artículo que tratan o a su tema. Los actos de precalificación son otro procedimiento y no se aplican.
3. **Versiones.** Cada inciso guarda su versión vigente y las anteriores, con fecha, acto, páginas, líneas y operación.
4. **Literalidad verificable.** Cada línea no marginal de cada documento aparece exactamente una vez en el árbol. `verificar` lo comprueba y sirve como prueba de regresión.
5. **Spark primero, barato y con caché.** La visión y las tareas de nodos van a Muse Spark (API de Meta), y OpenRouter queda de respaldo con modelos de pago. Toda respuesta se guarda, así que repetir una etapa no vuelve a pagar.
6. **Revisar antes de pagar.** Entre la fase 1 y la fase 2 se controla una muestra al azar contra los PDF.

## Etapas (`python main.py <etapa> --proyecto X`)

| Fase | Etapa | Qué hace | Salida |
|---|---|---|---|
| 1 | `vlm --todas` | Spark transcribe cada página del PDF | `cache/vlm` |
| 1 | `texto` | Líneas numeradas por documento; marca encabezados y pies repetidos como marginales | `cache/texto` |
| 1 | `tablas` | Páginas con tablas → visión → JSON validado (el texto de la página no cambia) | `cache/tablas`, `revision/paginas_tabla.csv` |
| 1 | `actos` | Actos de cada PDF: tipo, número, fecha y orden. Separa los embebidos y la precalificación | `revision/actos.csv` |
| 1 | `bases` | Artículos de las Bases contrastados con su índice | `cache/estructura`, `revision/estructura_bases.csv` |
| — | `revisar` | Avisos por reglas, vista previa de incisos y muestra al azar con PNG; el agente `revisor-incisos` da el veredicto | `revision/revision_fase1.md` |
| 2 | `fragmentos` | Corte de cada acto por sus puntos; marca las preguntas y respuestas | `cache/fragmentos` |
| 2 | `relaciones` | Cambios de las circulares, validados contra el estado vigente y aplicados | `revision/relaciones.csv`, `pendientes.csv` |
| 2 | `vincular` | Artículo, tema o formalidad de cada fragmento restante | `revision/vinculos.csv` |
| 2 | `arbol` | Árbol de nodos versionados; incisos como párrafos lógicos | `nodos_versionados.json`, `TABLAS_*` |
| 2 | `ensamblar` | Documento único desde el árbol | `DOCUMENTO_UNICO_<ID>.md` |
| 2 | `chunks` | Chunks desde el árbol | `CHUNKS_<ID>.jsonl` |
| 2 | `verificar` | Literalidad, chunks y tablas | `revision/verificacion.md` |
| 2 | `metricas` | Páginas, nodos, relaciones, proveedor, tiempo y US$ | `revision/metricas.md`, `COMPARACION_CONCESIONES.md` |

## Revisión manual (lo editado a mano manda)

| Archivo | Qué corrige |
|---|---|
| `revision/actos.csv` | Tipo, número y fecha de los actos (`origen = manual`). También puede partir un documento en dos actos. |
| `revision/estructura_correcciones.csv` | Encabezados de las Bases. |
| `revision/incisos_correcciones.csv` | Incisos originales que deben ir juntos (`articulo;desde;hasta;nota`). |
| `revision/relaciones_correcciones.csv` | Cambios de las circulares. |
| `revision/paginas_tabla.csv` | Qué páginas con tabla se procesan (columna `incluir`). |

Para aplicar una corrección se rehacen `arbol`, `ensamblar`, `chunks` y `verificar`, que solo usan la caché.

## Estado (2026-11-28)

| ID | Nodos | Relaciones aplicadas / pendientes | Verificación |
|---|---:|---:|---|
| AVO | 3 789 | 164 / 8 | OK |
| LOA | 3 702 | 521 / 19 | OK |
| PCNP-2 | 4 032 | 75 / 3 | OK |
| RITP | 2 111 | 97 / 3 | OK |
| CN | 6 686 | 246 / 8 | con problemas |

## Pendientes

1. **CN.** La verificación da 17 líneas sin aparecer, 1 repetida y 7 palabras ajenas. Una de esas palabras es el rótulo de tabla con "(\*)" de CN.D70, página 28, que ya está corregido en el código. Hay que regenerar CN y revisar lo que quede.
2. **Reglas nuevas en las otras concesiones.** Las reglas de la regeneración de RITP (24/11) todavía no se aplican a AVO, CN, LOA ni PCNP-2:
   - marginales largas;
   - preguntas y respuestas de las circulares;
   - filas de tabla con numeral;
   - artículo nuevo sin candidatos;
   - `elimina` parcial.

   Hay que regenerar desde `texto` o `fragmentos`, según la regla, y comparar los resultados antes y después.
3. **Pendientes de `relaciones`.** Revisar a mano las operaciones que quedaron pendientes en cada concesión (por ejemplo, las fórmulas de 2.4.5.3 y la tabla de multas 1.8.11 en AVO).
4. **Comparación entre concesiones.** Definir grupos homogéneos para comparar las cinco concesiones con las mismas categorías. Las dos opciones abiertas son la plantilla MOP de las Bases (capítulos y títulos de artículo normalizados) o un agrupamiento conjunto por similitud.
