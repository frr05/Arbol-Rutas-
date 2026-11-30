# Métricas · Concesión Américo Vespucio Oriente Príncipe de Gales – Los Presidentes (AVO)

Calculado el 2026-11-30 20:35 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 26 |
| Páginas (PDF) | 928 |
| Páginas leídas con visión | 928 (truncadas 0, en bucle 2) |
| Actos | 31 |
| Artículos de las Bases | 436 |
| Fragmentos | 753 |
| Artículos modificados por circulares | 89 |
| Operaciones pendientes | 10 |
| Nodos | 3785 |
| Versiones de texto | 3499 |
| Nodos con más de una versión | 100 |
| Tablas | 103 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 44.3 min (visión 20.9 · nodos 19.6 · árbol y salidas 3.9) |
| Llamadas · tokens entrada / salida | 1,580 · 8,080,697 / 1,306,201 |
| US$ | 0.9721 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 928 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| nota | 410 |
| aplicada | 163 |
| anexo | 63 |
| pendiente: donde_dice «51» aparece en varios párrafos de 1.8.11 | 1 |
| pendiente: donde_dice «$AT_i = \frac{LLA}{n_2}*100$» no está en el texto vigente de 2.4.5.3 | 1 |
| pendiente: donde_dice «$ATO_i = \frac{LLAO}{n_3}*1$» no está en el texto vigente de 2.4.5.3 | 1 |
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
| relaciones | 441 | 3 | 0 |
| vincular | 15 | 0 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| articulo | 245 |
| tema | 136 |
| formalidad | 109 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 2670 |
| articulo | 404 |
| acto_posterior | 254 |
| aclaracion | 138 |
| instruccion | 124 |
| tabla | 103 |
| capitulo | 27 |
| formalidad | 25 |
| inciso_eliminado | 24 |
| parte | 7 |
| tema | 5 |
| raiz | 2 |
| portada | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 1 | 18.4 min | 928 | 3,894,147 | 942,797 | 0.5780 | meta:muse-spark-1.3-contributor (928) |
| texto | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 2 | 2.4 min | 119 | 524,780 | 77,920 | 0.0681 | meta:muse-spark-1.3-contributor (119) |
| actos | 4 | 0.4 min | 6 | 3,622 | 1,538 | 0.0007 | meta:muse-spark-1.3-contributor (6) |
| bases | 3 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 2 | 16.3 min | 449 | 2,357,279 | 256,918 | 0.2853 | meta:muse-spark-1.3-contributor (444), qwen/qwen3.7-flash (4), deepseek/deepseek-v4-flash (1) |
| vincular | 2 | 2.8 min | 15 | 240,764 | 27,028 | 0.0295 | meta:muse-spark-1.3-contributor (15) |
| arbol | 2 | 0.3 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 2 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 2 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 3 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| embeddings | 1 | 3.4 min | 63 | 1,060,105 | 0 | 0.0106 | baai/bge-m3 (63) |
