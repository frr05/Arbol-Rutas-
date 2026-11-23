# Métricas · Concesión Ruta Interportuaria Talcahuano – Penco (RITP)

Calculado el 2026-11-18 15:11 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 14 |
| Páginas (PDF) | 486 |
| Páginas leídas con visión | 486 (truncadas 0, en bucle 0) |
| Actos | 17 |
| Artículos de las Bases | 326 |
| Fragmentos | 477 |
| Artículos modificados por circulares | 73 |
| Operaciones pendientes | 10 |
| Nodos | 2536 |
| Versiones de texto | 2390 |
| Nodos con más de una versión | 75 |
| Tablas | 92 |
| Verificación | CON PROBLEMAS (faltan 0, repetidas 0) |
| Tiempo | 76.2 min (visión 18.6 · nodos 57.5 · árbol y salidas 0.1) |
| Llamadas · tokens entrada / salida | 791 · 3,211,706 / 924,863 |
| US$ | 0.5313 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 486 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| aplicada | 106 |
| nota | 23 |
| anexo | 14 |
| pendiente: las líneas del texto nuevo ya fueron usadas por otra operación | 3 |
| pendiente: las líneas del texto nuevo ya fueron usadas | 1 |
| pendiente: donde_dice «h) Además deberá entregar información de los ingre» no está en el texto vigente de 1.8.2 | 1 |
| pendiente: donde_dice «1.13.2.1 Recepción de la Concesión en Caso de Exti» no está en el texto vigente de 1.13.2.1 | 1 |
| pendiente: párrafo inexistente en 1.3.2: ['[P1]', '[P2]', '[P3]', '[P4]', '[P5]'] | 1 |
| pendiente: reemplaza_texto necesita donde_dice y debe_decir | 1 |
| pendiente: donde_dice «El licitante o grupo licitante deberá entregar en » no está en el texto vigente de 1.5.5 | 1 |
| pendiente: donde_dice «El licitante o grupo licitante deberá entregar un » no está en el texto vigente de 1.5.5 | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| (sin consultas a Spark) | | | |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| articulo | 169 |
| tema | 115 |
| formalidad | 88 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 1634 |
| articulo | 290 |
| acto_posterior | 284 |
| tabla | 92 |
| formalidad | 88 |
| instruccion | 77 |
| capitulo | 33 |
| aclaracion | 17 |
| parte | 7 |
| tema | 7 |
| inciso_eliminado | 3 |
| raiz | 2 |
| portada | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 2 | 15.0 min | 486 | 2,036,066 | 490,380 | 0.3017 | meta:muse-spark-1.3-contributor (486) |
| texto | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 1 | 3.6 min | 91 | 401,211 | 91,921 | 0.0585 | meta:muse-spark-1.3-contributor (91) |
| actos | 1 | 0.7 min | 3 | 2,084 | 2,649 | 0.0008 | qwen/qwen3.7-flash (1), deepseek/deepseek-v4.1-flash (2) |
| bases | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 2 | 53.9 min | 199 | 628,081 | 329,535 | 0.1593 | varios (qwen3.7-flash, deepseek-v4.1-flash, gratuitos) (47), deepseek/deepseek-v4-flash (72), qwen/qwen3.7-flash (64), deepseek/deepseek-v4.1-flash (7), z-ai/glm-5.3-flash (3), nvidia/nemotron-3-ultra-550b-a55b:free (3), dots-studio/dots-3-note-preview:free (3) |
| vincular | 1 | 2.9 min | 12 | 144,264 | 10,378 | 0.0110 | deepseek/deepseek-v4-flash (9), qwen/qwen3.7-flash (3) |
| arbol | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
