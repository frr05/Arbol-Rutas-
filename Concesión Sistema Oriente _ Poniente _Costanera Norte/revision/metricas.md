# Métricas · Concesión Sistema Oriente – Poniente (Costanera Norte) (CN)

Calculado el 2026-11-19 00:37 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 71 |
| Páginas (PDF) | 1718 |
| Páginas leídas con visión | 1718 (truncadas 0, en bucle 2) |
| Actos | 76 |
| Artículos de las Bases | 339 |
| Fragmentos | 3600 |
| Artículos modificados por circulares | 117 |
| Operaciones pendientes | 8 |
| Nodos | 6686 |
| Versiones de texto | 7136 |
| Nodos con más de una versión | 133 |
| Tablas | 550 |
| Verificación | CON PROBLEMAS (faltan 17, repetidas 1) |
| Tiempo | 113.8 min (visión 77.3 · nodos 36.2 · árbol y salidas 0.3) |
| Llamadas · tokens entrada / salida | 2,819 · 12,454,746 / 3,033,659 |
| US$ | 1.8539 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 1718 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| aplicada | 246 |
| anexo | 112 |
| nota | 47 |
| pendiente: reemplaza_parrafo sin párrafos | 4 |
| pendiente: párrafo inexistente en 1.7.3: ['[P1]'] | 1 |
| pendiente: párrafo inexistente en 1.7.3: ['[P2]'] | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 8 | 0 | 0 |
| relaciones | 545 | 6 | 2 |
| vincular | 117 | 1 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| formalidad | 1147 |
| articulo | 1128 |
| tema | 1082 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| acto_posterior | 2210 |
| inciso | 2198 |
| formalidad | 1147 |
| tabla | 550 |
| articulo | 309 |
| instruccion | 172 |
| aclaracion | 41 |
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
| texto | 2 | 0.2 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 4 | 23.0 min | 595 | 2,625,303 | 628,388 | 0.3882 | meta:muse-spark-1.3-contributor (595) |
| actos | 2 | 0.6 min | 8 | 6,031 | 2,490 | 0.0011 | meta:muse-spark-1.3-contributor (8) |
| bases | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 1 | 13.7 min | 378 | 1,056,657 | 158,086 | 0.1400 | meta:muse-spark-1.3-contributor (360), qwen/qwen3.7-flash (7), deepseek/deepseek-v4-flash (6), deepseek/deepseek-v4.1-flash (3), z-ai/glm-5.3-flash (2) |
| vincular | 1 | 21.8 min | 119 | 1,550,169 | 195,737 | 0.1931 | meta:muse-spark-1.3-contributor (118), qwen/qwen3.7-flash (1) |
| arbol | 1 | 0.2 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 1 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
