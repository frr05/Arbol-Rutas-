# Métricas · Primera Concesión Rutas del Loa (LOA)

Calculado el 2026-11-23 14:01 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

## Resumen

| | |
|---|---:|
| Documentos | 10 |
| Páginas (PDF) | 686 |
| Páginas leídas con visión | 686 (truncadas 0, en bucle 1) |
| Actos | 13 |
| Artículos de las Bases | 386 |
| Fragmentos | 650 |
| Artículos modificados por circulares | 194 |
| Operaciones pendientes | 19 |
| Nodos | 3702 |
| Versiones de texto | 3924 |
| Nodos con más de una versión | 223 |
| Tablas | 156 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 109.4 min (visión 31.8 · nodos 76.1 · árbol y salidas 1.5) |
| Llamadas · tokens entrada / salida | 1,801 · 7,877,717 / 1,413,916 |
| US$ | 1.0797 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 686 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| aplicada | 521 |
| nota | 165 |
| anexo | 55 |
| pendiente: reemplaza_parrafo sin párrafos | 5 |
| pendiente: reemplaza_texto necesita donde_dice y debe_decir | 4 |
| pendiente: párrafo inexistente en 2.2.2.17: ['[P1]'] | 2 |
| pendiente: párrafo inexistente en 1.2.2: ['P79'] | 1 |
| pendiente: donde_dice «PROGRAMA» no está en el texto vigente de 1.8.10.3.2 | 1 |
| pendiente: donde_dice «B63 | 1.10.12, 1.12.2.3 y» no está en el texto vigente de 1.8.11 | 1 |
| pendiente: debe_decir «No mantener vigente la póliza de Seguro por Catást» no está en el fragmento | 1 |
| pendiente: debe_decir «El Concesionario deberá instalar en las Pistas de » no está en el fragmento | 1 |
| pendiente: donde_dice «USUARIOS SIN TAG O CON TAG INHABILITADO» no está en el texto vigente de 2.2.3.6.3.2 | 1 |
| pendiente: donde_dice «PLAN DE GESTIÓN SUSTENTABLE Y EFICIENCIA ENERGÉTIC» no está en el texto vigente de 2.7.3 | 1 |
| copia de LOA.D04.F0007 | 1 |
| pendiente: donde_dice «ESPECIFICACIONES A LA TECNOLOGÍA DE PEAJE MANUAL P» no está en el texto vigente de 2.2.3.5 | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 1 | 0 | 0 |
| relaciones | 966 | 12 | 0 |
| vincular | 18 | 0 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| articulo | 209 |
| formalidad | 38 |
| tema | 2 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 2514 |
| articulo | 361 |
| instruccion | 280 |
| acto_posterior | 184 |
| tabla | 156 |
| aclaracion | 117 |
| inciso_eliminado | 44 |
| capitulo | 25 |
| formalidad | 9 |
| parte | 6 |
| raiz | 2 |
| tema | 2 |
| portada | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 2 | 27.0 min | 683 | 2,867,232 | 719,128 | 0.4305 | meta:muse-spark-1.3-contributor (683) |
| texto | 3 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 2 | 4.7 min | 113 | 498,612 | 103,361 | 0.0705 | meta:muse-spark-1.3-contributor (113) |
| actos | 4 | 0.2 min | 1 | 934 | 326 | 0.0002 | meta:muse-spark-1.3-contributor (1) |
| bases | 3 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 5 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 8 | 71.8 min | 986 | 4,248,836 | 560,140 | 0.5461 | meta:muse-spark-1.3-contributor (977), qwen/qwen3.7-flash (8), deepseek/deepseek-v4-flash (1) |
| vincular | 7 | 4.1 min | 18 | 262,103 | 30,961 | 0.0324 | meta:muse-spark-1.3-contributor (18) |
| arbol | 11 | 0.9 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 8 | 0.3 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 10 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 11 | 0.2 min | 0 | 0 | 0 | 0.0000 | — |
