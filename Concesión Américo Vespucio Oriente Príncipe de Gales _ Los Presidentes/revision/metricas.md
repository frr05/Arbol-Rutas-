# Métricas · Concesión Américo Vespucio Oriente Príncipe de Gales – Los Presidentes (AVO)

Calculado el 2026-11-23 12:50 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 26 |
| Páginas (PDF) | 928 |
| Páginas leídas con visión | 928 (truncadas 0, en bucle 2) |
| Actos | 31 |
| Artículos de las Bases | 436 |
| Fragmentos | 750 |
| Artículos modificados por circulares | 88 |
| Operaciones pendientes | 8 |
| Nodos | 3789 |
| Versiones de texto | 3502 |
| Nodos con más de una versión | 99 |
| Tablas | 103 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 34.9 min (visión 20.8 · nodos 13.9 · árbol y salidas 0.3) |
| Llamadas · tokens entrada / salida | 1,381 · 6,112,190 / 1,209,520 |
| US$ | 0.8513 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 928 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| nota | 410 |
| aplicada | 164 |
| anexo | 59 |
| pendiente: donde_dice «51» aparece en varios párrafos de 1.8.11 | 1 |
| pendiente: donde_dice «$REO = \frac{NREO}{n_5}x100$» no está en el texto vigente de 2.4.5.3 | 1 |
| pendiente: donde_dice «$CIE = \frac{NRC}{n_6}x100$» no está en el texto vigente de 2.4.5.3 | 1 |
| pendiente: donde_dice «$DPW = \frac{MDPW}{n_7}*100$» no está en el texto vigente de 2.4.5.3 | 1 |
| pendiente: donde_dice «$DOA = 1/m \sum_{p=1}^{m} \frac{DHA_p}{n_p}*100$» no está en el texto vigente de 2.4.5.3 | 1 |
| pendiente: donde_dice «$DCT = \frac{NDCT}{n_9}*1$» no está en el texto vigente de 2.4.5.3 | 1 |
| pendiente: párrafo inexistente en 1.8.11: ['[P5]', '[P9]', '[P10]', '[P20]', '[P22]', '[P23]'] | 1 |
| pendiente: donde_dice «No mantener vigente la póliza de Seguro de Respons» aparece en varios párrafos de 1.8.15 | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 6 | 0 | 0 |
| relaciones | 312 | 3 | 0 |
| vincular | 8 | 0 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| articulo | 249 |
| tema | 127 |
| formalidad | 114 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 2674 |
| articulo | 404 |
| acto_posterior | 254 |
| aclaracion | 136 |
| instruccion | 123 |
| tabla | 103 |
| capitulo | 27 |
| formalidad | 27 |
| inciso_eliminado | 24 |
| parte | 7 |
| tema | 6 |
| raiz | 2 |
| portada | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 1 | 18.4 min | 928 | 3,894,147 | 942,797 | 0.5780 | meta:muse-spark-1.3-contributor (928) |
| texto | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 1 | 2.4 min | 119 | 524,780 | 77,920 | 0.0681 | meta:muse-spark-1.3-contributor (119) |
| actos | 3 | 0.4 min | 6 | 3,622 | 1,538 | 0.0007 | meta:muse-spark-1.3-contributor (6) |
| bases | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 1 | 12.0 min | 320 | 1,561,447 | 174,869 | 0.1893 | meta:muse-spark-1.3-contributor (315), qwen/qwen3.7-flash (4), deepseek/deepseek-v4-flash (1) |
| vincular | 1 | 1.4 min | 8 | 128,194 | 12,396 | 0.0153 | meta:muse-spark-1.3-contributor (8) |
| arbol | 1 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 1 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 1 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
