# Tiempo, tokens y precio por etapa · Primera Concesión Rutas del Loa (LOA)

Solo llamadas a la red (lo que salió de caché no cuenta). Detalle por modelo en `uso_etapas.csv`.

| Fecha | Etapa | Tiempo | Modelos | Llamadas | Tokens entrada | Tokens salida | De ellos razonamiento | US$ |
|---|---|---:|---|---:|---:|---:|---:|---:|
| 2026-11-18 15:12 | vlm | 0.2 min | meta:muse-spark-1.3-contributor | 1 | 4,196 | 736 | 24 | 0.0006 |
| 2026-11-18 15:39 | vlm | 26.9 min | meta:muse-spark-1.3-contributor | 682 | 2,863,036 | 718,392 | 252,138 | 0.4300 |
| 2026-11-18 15:39 | texto | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 15:44 | tablas | 4.7 min | meta:muse-spark-1.3-contributor | 113 | 498,612 | 103,361 | 37,938 | 0.0705 |
| 2026-11-18 15:44 | actos | 0.1 min | meta:muse-spark-1.3-contributor | 1 | 934 | 326 | 298 | 0.0002 |
| 2026-11-18 15:45 | actos | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 15:46 | actos | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 15:46 | bases | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 15:46 | fragmentos | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:45 | relaciones | 9.2 min | meta:muse-spark-1.3-contributor, qwen/qwen3.7-flash | 139 | 588,844 | 78,233 | 62,902 | 0.0729 |
| 2026-11-18 16:47 | vincular | 1.6 min | meta:muse-spark-1.3-contributor | 3 | 41,210 | 8,939 | 2,234 | 0.0059 |
| 2026-11-18 16:47 | arbol | 0.1 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:47 | ensamblar | 0.1 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:47 | chunks | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:47 | verificar | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:49 | relaciones | 0.2 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:49 | arbol | 0.1 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:49 | ensamblar | 0.1 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:49 | chunks | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:49 | verificar | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:50 | verificar | 0.0 min | — | 0 | 0 | 0 | 0 | 0.0000 |
| 2026-11-18 16:36 | relaciones (interrumpida: llamada colgada y bucle de Spark en LOA.D07.F0026, 3 corridas) | 49.4 min | meta:muse-spark-1.3-contributor | 360 | 1,715,726 | 213,617 | 152,619 | 0.2269 |
| | **Total** | **92.7 min** | | **1299** | **5,712,558** | **1,123,604** | **508,153** | **0.8070** |

## Por modelo

| Modelo | Llamadas | Tokens entrada | Tokens salida | Razonamiento | US$ |
|---|---:|---:|---:|---:|---:|
| meta:muse-spark-1.3-contributor | 1296 | 5,699,649 | 1,113,558 | 498,630 | 0.8053 |
| qwen/qwen3.7-flash | 3 | 12,909 | 10,046 | 9,523 | 0.0017 |
