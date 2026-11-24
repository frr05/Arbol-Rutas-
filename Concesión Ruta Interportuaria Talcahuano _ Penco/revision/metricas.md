# Métricas · Concesión Ruta Interportuaria Talcahuano – Penco (RITP)

Calculado el 2026-11-24 11:57 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 14 |
| Páginas (PDF) | 486 |
| Páginas leídas con visión | 486 (truncadas 0, en bucle 0) |
| Actos | 17 |
| Artículos de las Bases | 326 |
| Fragmentos | 470 |
| Artículos modificados por circulares | 74 |
| Operaciones pendientes | 3 |
| Nodos | 2111 |
| Versiones de texto | 1994 |
| Nodos con más de una versión | 71 |
| Tablas | 69 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 86.1 min (visión 19.0 · nodos 66.5 · árbol y salidas 0.6) |
| Llamadas · tokens entrada / salida | 944 · 3,941,435 / 1,022,405 |
| US$ | 0.6235 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 486 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| aplicada | 97 |
| anexo | 21 |
| nota | 19 |
| pendiente: donde_dice «Recepción de la Concesión en Caso de Extinción por» no está en el texto vigente de 1.13.2.1 | 1 |
| pendiente: donde_dice «1.3.1 Descripción del Proyecto» no está en el texto vigente de 1.3.1 | 1 |
| pendiente: elimina sin párrafos, pero el fragmento elimina solo una parte (párrafo, letra, frase…) | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 3 | 0 | 0 |
| relaciones | 152 | 1 | 0 |
| vincular | 36 | 0 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| articulo | 201 |
| formalidad | 108 |
| tema | 63 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 1369 |
| articulo | 291 |
| acto_posterior | 204 |
| instruccion | 84 |
| tabla | 69 |
| capitulo | 33 |
| formalidad | 22 |
| aclaracion | 14 |
| parte | 7 |
| inciso_eliminado | 7 |
| tema | 7 |
| raiz | 2 |
| portada | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 4 | 15.0 min | 486 | 2,036,066 | 490,380 | 0.3017 | meta:muse-spark-1.3-contributor (486) |
| texto | 4 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 3 | 3.8 min | 92 | 405,624 | 94,468 | 0.0595 | meta:muse-spark-1.3-contributor (92) |
| actos | 3 | 0.9 min | 6 | 3,921 | 3,511 | 0.0011 | qwen/qwen3.7-flash (1), deepseek/deepseek-v4.1-flash (2), meta:muse-spark-1.3-contributor (3) |
| bases | 4 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 5 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 7 | 57.2 min | 312 | 949,248 | 368,356 | 0.1989 | varios (qwen3.7-flash, deepseek-v4.1-flash, gratuitos) (47), deepseek/deepseek-v4-flash (72), qwen/qwen3.7-flash (65), deepseek/deepseek-v4.1-flash (7), z-ai/glm-5.3-flash (3), nvidia/nemotron-3-ultra-550b-a55b:free (3), dots-studio/dots-3-note-preview:free (3), meta:muse-spark-1.3-contributor (112) |
| vincular | 6 | 8.3 min | 48 | 546,576 | 65,690 | 0.0623 | deepseek/deepseek-v4-flash (9), qwen/qwen3.7-flash (3), meta:muse-spark-1.3-contributor (36) |
| arbol | 6 | 0.2 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 8 | 0.3 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 8 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 6 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
