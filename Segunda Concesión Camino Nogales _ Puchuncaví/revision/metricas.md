# Métricas · Segunda Concesión Camino Nogales – Puchuncaví (PCNP-2)

Calculado el 2026-11-23 13:44 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 38 |
| Páginas (PDF) | 982 |
| Páginas leídas con visión | 982 (truncadas 1, en bucle 0) |
| Actos | 38 |
| Artículos de las Bases | 424 |
| Fragmentos | 1235 |
| Artículos modificados por circulares | 55 |
| Operaciones pendientes | 3 |
| Nodos | 4032 |
| Versiones de texto | 3678 |
| Nodos con más de una versión | 57 |
| Tablas | 167 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 40.5 min (visión 29.8 · nodos 10.6 · árbol y salidas 0.1) |
| Llamadas · tokens entrada / salida | 1,413 · 6,133,461 / 1,449,364 |
| US$ | 0.9043 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 982 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| nota | 195 |
| aplicada | 75 |
| anexo | 44 |
| pendiente: reemplaza_parrafo sin párrafos | 1 |
| pendiente: párrafo inexistente en 1.14.2: ['P8', 'P9', 'P10'] | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 2 | 0 | 0 |
| relaciones | 231 | 0 | 1 |
| vincular | 31 | 0 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| articulo | 456 |
| formalidad | 374 |
| tema | 224 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 2647 |
| acto_posterior | 526 |
| articulo | 392 |
| tabla | 167 |
| aclaracion | 120 |
| formalidad | 73 |
| instruccion | 61 |
| capitulo | 26 |
| tema | 8 |
| parte | 7 |
| raiz | 2 |
| portada | 1 |
| inciso_eliminado | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 1 | 24.6 min | 983 | 4,123,832 | 1,184,201 | 0.6492 | meta:muse-spark-1.3-contributor (983) |
| texto | 1 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 1 | 5.2 min | 161 | 709,927 | 120,137 | 0.0950 | meta:muse-spark-1.3-contributor (161) |
| actos | 2 | 0.2 min | 2 | 1,094 | 469 | 0.0002 | meta:muse-spark-1.3-contributor (2) |
| bases | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 1 | 5.5 min | 236 | 797,090 | 91,217 | 0.0991 | meta:muse-spark-1.3-contributor (232), qwen/qwen3.7-flash (1), deepseek/deepseek-v4-flash (1), deepseek/deepseek-v4.1-flash (1), z-ai/glm-5.3-flash (1) |
| vincular | 1 | 4.9 min | 31 | 501,518 | 53,340 | 0.0608 | meta:muse-spark-1.3-contributor (31) |
| arbol | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
