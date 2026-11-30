# Métricas · Primera Concesión Rutas del Loa (LOA)

Calculado el 2026-11-30 20:35 desde los archivos de la concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.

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
| Nodos | 3694 |
| Versiones de texto | 3931 |
| Nodos con más de una versión | 225 |
| Tablas | 156 |
| Verificación | OK (faltan 0, repetidas 0) |
| Tiempo | 115.3 min (visión 31.9 · nodos 81.6 · árbol y salidas 1.9) |
| Llamadas · tokens entrada / salida | 1,884 · 8,252,011 / 1,473,742 |
| US$ | 1.1291 |

## Visión

| Modelo | Páginas |
|---|---:|
| meta:muse-spark-1.3-contributor | 686 |

## Relaciones por estado

| Estado | Operaciones |
|---|---:|
| aplicada | 524 |
| nota | 176 |
| anexo | 47 |
| pendiente: reemplaza_parrafo sin párrafos | 5 |
| pendiente: reemplaza_texto necesita donde_dice y debe_decir | 4 |
| pendiente: párrafo inexistente en 2.2.2.17: ['[P1]'] | 2 |
| pendiente: donde_dice «PROGRAMA» no está en el texto vigente de 1.8.10.3.2 | 1 |
| pendiente: donde_dice «B63 | 1.10.12, 1.12.2.3 y» no está en el texto vigente de 1.8.11 | 1 |
| pendiente: debe_decir «No mantener vigente la póliza de Seguro por Catást» no está en el fragmento | 1 |
| pendiente: debe_decir «El Concesionario deberá instalar en las Pistas de » no está en el fragmento | 1 |
| pendiente: donde_dice «USUARIOS SIN TAG O CON TAG INHABILITADO» no está en el texto vigente de 2.2.3.6.3.2 | 1 |
| pendiente: donde_dice «PLAN DE GESTIÓN SUSTENTABLE Y EFICIENCIA ENERGÉTIC» no está en el texto vigente de 2.7.3 | 1 |
| copia de LOA.D04.F0007 | 1 |
| descartada: pregunta y respuesta sin instrucción en la respuesta (queda como aclaración) | 1 |
| pendiente: donde_dice «ESPECIFICACIONES A LA TECNOLOGÍA DE PEAJE MANUAL P» no está en el texto vigente de 2.2.3.5 | 1 |

## Consultas de nodos por proveedor

`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno (detalle en `nodos_proveedor.csv`).

| Tarea | spark | respaldo | sin_respuesta |
|---|---:|---:|---:|
| actos_meta | 2 | 0 | 0 |
| relaciones | 1042 | 11 | 2 |
| vincular | 23 | 0 | 0 |

## Destino de los fragmentos (`vincular`)

| Tipo | Fragmentos |
|---|---:|
| articulo | 201 |
| formalidad | 36 |
| tema | 2 |

## Nodos por tipo

| Tipo | Nodos |
|---|---:|
| inciso | 2521 |
| articulo | 362 |
| instruccion | 281 |
| acto_posterior | 178 |
| tabla | 156 |
| aclaracion | 126 |
| capitulo | 25 |
| inciso_eliminado | 25 |
| formalidad | 8 |
| parte | 6 |
| raiz | 2 |
| tema | 2 |
| portada | 1 |
| ficha | 1 |

## Etapas

| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |
|---|---:|---:|---:|---:|---:|---:|---|
| vlm | 2 | 27.0 min | 683 | 2,867,232 | 719,128 | 0.4305 | meta:muse-spark-1.3-contributor (683) |
| texto | 4 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| tablas | 3 | 4.7 min | 113 | 498,612 | 103,361 | 0.0705 | meta:muse-spark-1.3-contributor (113) |
| actos | 5 | 0.2 min | 2 | 1,840 | 721 | 0.0003 | meta:muse-spark-1.3-contributor (2) |
| bases | 4 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| fragmentos | 6 | 0.0 min | 0 | 0 | 0 | 0.0000 | — |
| relaciones | 10 | 76.4 min | 1063 | 4,548,556 | 612,508 | 0.5865 | meta:muse-spark-1.3-contributor (1054), qwen/qwen3.7-flash (8), deepseek/deepseek-v4-flash (1) |
| vincular | 9 | 4.9 min | 23 | 335,771 | 38,024 | 0.0412 | meta:muse-spark-1.3-contributor (23) |
| arbol | 13 | 1.1 min | 0 | 0 | 0 | 0.0000 | — |
| ensamblar | 10 | 0.4 min | 0 | 0 | 0 | 0.0000 | — |
| chunks | 12 | 0.1 min | 0 | 0 | 0 | 0.0000 | — |
| verificar | 13 | 0.3 min | 0 | 0 | 0 | 0.0000 | — |
