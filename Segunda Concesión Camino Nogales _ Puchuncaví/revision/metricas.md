# Métricas · Segunda Concesión Camino Nogales – Puchuncaví (PCNP-2)

Calculado el 2026-11-30 20:35 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 38 |
| Páginas (PDF) | 982 |
| Páginas leídas con visión | 982 (truncadas 1, en bucle 0) |
| Actos | 38 |
| Artículos de las Bases | 424 |
| Fragmentos | 1244 |
| Artículos modificados por circulares | 55 |
| Operaciones pendientes | 3 |
| Nodos | 4013 |
| Versiones de texto | 3658 |
| Nodos con más de una versión | 57 |
| Tablas | 167 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 47.0 min (visión 29.9 · nodos 16.9 · árbol y salidas 0.2) |
| Llamadas · tokens entrada / salida | 1,470 · 6,723,960 / 1,511,312 |
| US$ | 0.9758 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 982 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| nota | 202 |
| aplicada | 75 |
| anexo | 41 |
| pendiente: reemplaza_parrafo sin párrafos | 1 |
| pendiente: párrafo inexistente en 1.14.2: ['P8', 'P9', 'P10'] | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 2 | 0 | 0 |
| relaciones | 257 | 0 | 2 |
| vincular | 61 | 0 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| formalidad | 422 |
| articulo | 402 |
| tema | 233 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 2647 |
| acto_posterior | 490 |
| articulo | 392 |
| tabla | 167 |
| aclaracion | 126 |
| formalidad | 83 |
| instruccion | 61 |
| capitulo | 26 |
| tema | 9 |
| parte | 7 |
| raiz | 2 |
| portada | 1 |
| inciso_eliminado | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 1 | 24.6 min | 983 | 4,123,832 | 1,184,201 | 0.6492 | meta:muse-spark-1.3-contributor (983) |
| texto | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 2 | 5.2 min | 161 | 709,927 | 120,137 | 0.0950 | meta:muse-spark-1.3-contributor (161) |
| actos | 3 | 0.2 min | 2 | 1,094 | 469 | 0.0002 | meta:muse-spark-1.3-contributor (2) |
| bases | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 2 | 6.8 min | 263 | 901,862 | 103,751 | 0.1121 | meta:muse-spark-1.3-contributor (259), qwen/qwen3.7-flash (1), deepseek/deepseek-v4-flash (1), deepseek/deepseek-v4.1-flash (1), z-ai/glm-5.3-flash (1) |
| vincular | 2 | 9.9 min | 61 | 987,245 | 102,754 | 0.1193 | meta:muse-spark-1.3-contributor (61) |
| arbol | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
