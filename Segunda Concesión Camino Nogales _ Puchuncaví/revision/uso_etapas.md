# Tiempo, tokens y precio por etapa · Segunda Concesión Camino Nogales – Puchuncaví (PCNP-2)

Solo llamadas a la red (lo que salió de caché no cuenta). Detalle por modelo en `uso_etapas.csv`.

| Fecha | Etapa | Tiempo | Modelos | Llamadas | Tokens entrada | Tokens salida | De ellos razonamiento | US$ |
|---|---|---:|---|---:|---:|---:|---:|---:|
| 2026-11-23 13:25 | vlm | 24.6 min | meta:muse-spark-1.3-contributor | 983 | 4,123,832 | 1,184,201 | 409,610 | 0.6492 |
| 2026-11-23 13:25 | texto | 0.1 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-23 13:30 | tablas | 5.2 min | meta:muse-spark-1.3-contributor | 161 | 709,927 | 120,137 | 45,602 | 0.0950 |
| 2026-11-23 13:30 | actos | 0.1 min | meta:muse-spark-1.3-contributor | 2 | 1,094 | 469 | 415 | 0.0002 |
| 2026-11-23 13:30 | bases | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-23 13:31 | actos | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-23 13:33 | fragmentos | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-23 13:39 | relaciones | 5.5 min | deepseek/deepseek-v4-flash, deepseek/deepseek-v4.1-flash, meta:muse-spark-1.3-contributor, qwen/qwen3.7-flash, z-ai/glm-5.3-flash | 236 | 797,090 | 91,217 | 74,284 | 0.0991 |
| 2026-11-23 13:44 | vincular | 4.9 min | meta:muse-spark-1.3-contributor | 31 | 501,518 | 53,340 | 32,259 | 0.0608 |
| 2026-11-23 13:44 | arbol | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-23 13:44 | ensamblar | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-23 13:44 | chunks | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-23 13:44 | verificar | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| | **Total** | **40.5 min** | | **1413** | **6,133,461** | **1,449,364** | **562,170** | **0.9043** |

## Por modelo

| Modelo | Llamadas | Tokens entrada | Tokens salida | Razonamiento | US$ |
|---|---:|---:|---:|---:|---:|
| deepseek/deepseek-v4-flash | 1 | 4,425 | 285 | 0 | 0.0004 |
| deepseek/deepseek-v4.1-flash | 1 | 4,429 | 919 | 647 | 0.0014 |
| meta:muse-spark-1.3-contributor | 1409 | 6,116,298 | 1,442,056 | 555,962 | 0.9000 |
| qwen/qwen3.7-flash | 1 | 4,053 | 3,771 | 3,492 | 0.0006 |
| z-ai/glm-5.3-flash | 1 | 4,256 | 2,333 | 2,069 | 0.0018 |
