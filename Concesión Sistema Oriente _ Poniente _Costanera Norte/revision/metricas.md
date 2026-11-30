# Métricas · Concesión Sistema Oriente – Poniente (Costanera Norte) (CN)

Calculado el 2026-11-30 20:35 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 71 |
| Páginas (PDF) | 1718 |
| Páginas leídas con visión | 1718 (truncadas 0, en bucle 2) |
| Actos | 76 |
| Artículos de las Bases | 339 |
| Fragmentos | 3363 |
| Artículos modificados por circulares | 116 |
| Operaciones pendientes | 13 |
| Nodos | 4714 |
| Versiones de texto | 4686 |
| Nodos con más de una versión | 133 |
| Tablas | 527 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 141.8 min (visión 77.4 · nodos 63.9 · árbol y salidas 0.5) |
| Llamadas · tokens entrada / salida | 3,165 · 14,539,811 / 3,303,696 |
| US$ | 2.1147 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 1718 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| aplicada | 230 |
| anexo | 55 |
| nota | 49 |
| pendiente: reemplaza_parrafo sin párrafos | 5 |
| pendiente: párrafo inexistente en 1.7.3: ['[P1]'] | 1 |
| pendiente: párrafo inexistente en 1.7.3: ['[P2]'] | 1 |
| pendiente: reemplaza_parrafo necesita texto_nuevo = [primera, última] | 1 |
| descartada: pregunta y respuesta sin instrucción en la respuesta (queda como aclaración) | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 8 | 0 | 0 |
| relaciones | 765 | 7 | 5 |
| vincular | 239 | 1 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| formalidad | 1148 |
| articulo | 1079 |
| tema | 918 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 2165 |
| acto_posterior | 1252 |
| tabla | 527 |
| articulo | 307 |
| formalidad | 192 |
| instruccion | 170 |
| aclaracion | 42 |
| capitulo | 22 |
| parte | 14 |
| inciso_eliminado | 10 |
| tema | 9 |
| raiz | 2 |
| portada | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 1 | 54.0 min | 1719 | 7,216,586 | 2,048,958 | 1.1315 | meta:muse-spark-1.3-contributor (1719) |
| texto | 3 | 0.2 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 6 | 23.1 min | 595 | 2,625,303 | 628,388 | 0.3882 | meta:muse-spark-1.3-contributor (595) |
| actos | 3 | 0.6 min | 8 | 6,031 | 2,490 | 0.0011 | meta:muse-spark-1.3-contributor (8) |
| bases | 3 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 3 | 23.8 min | 613 | 1,686,029 | 256,646 | 0.2209 | meta:muse-spark-1.3-contributor (584), qwen/qwen3.7-flash (11), deepseek/deepseek-v4-flash (9), deepseek/deepseek-v4.1-flash (5), z-ai/glm-5.3-flash (4) |
| vincular | 2 | 39.3 min | 230 | 3,005,862 | 367,214 | 0.3730 | meta:muse-spark-1.3-contributor (229), qwen/qwen3.7-flash (1) |
| arbol | 2 | 0.3 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
