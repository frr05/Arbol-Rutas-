# Limpieza del documento único · CN

Reglas deterministas (sin LLM) aplicadas solo al Markdown; el árbol y los chunks siguen literales.

- Diccionario: 0 palabras (modelo `spa` de Tesseract) — no disponible: la regla de vocabulario no corrió.
- Vocabulario de la concesión: 13,594 palabras; 0 frecuentes (≥ 3 y en el diccionario).

| Regla | Cambios |
|---|---:|
| barras | 40244 |
| numero | 6917 |
| espacios | 1168 |
| puntos_indice | 644 |
| guion_corte | 497 |
| grado | 271 |

## puntos_indice

- « ................................................................................................................................» → « … »
- « ...........................................................................................................................................» → « … »
- « ....................................................................................................................» → « … »
- « ....................................................................................................» → « … »
- « ............................................................................................................................» → « … »
- «................................................................................................» → « … »

## numero

- «Nº » → «N°»
- «Nº» → «N°»
- «N° » → «N°»
- «N ° » → «N°»

## grado

- «artículo 87º» → «artículo 87°»
- «artículos 19º» → «artículos 19°»
- «artículo 15º» → «artículo 15°»
- «artículo 7º» → «artículo 7°»
- «artículo 35º» → «artículo 35°»
- «artículo 8º» → «artículo 8°»

## barras

- «|» → « »

## espacios

- «1. INTRODUCCIÓN   1.1   Aspectos Generales   Nombre de la Concesionaria, período» → «1. INTRODUCCIÓN 1.1 Aspectos Generales Nombre de la Concesionaria, período que c»
- «1.3   Actividades Realizadas   Terrenos, inspecciones, entrega de informes o doc» → «1.3 Actividades Realizadas Terrenos, inspecciones, entrega de informes o documen»
- «1.1   Hombres Trabajando   Un   1,150 1.2   Fin de Trabajos   Un   2,140 1.3   D» → «1.1 Hombres Trabajando Un 1,150 1.2 Fin de Trabajos Un 2,140 1.3 Desvío Un 2,140»
- «1.1   Excavación en zanja de 0-2 m de profundidad   M3   0,192 1.2   Excavación » → «1.1 Excavación en zanja de 0-2 m de profundidad M3 0,192 1.2 Excavación en zanja»
- «1.4   Relleno de excavación en zanja compactado a mano con pisón   M3   0,088 1.» → «1.4 Relleno de excavación en zanja compactado a mano con pisón M3 0,088 1.5 Rell»
- «1.10   Retiro y transporte de excedentes   M3   0,144» → «1.10 Retiro y transporte de excedentes M3 0,144»

## guion_corte

- «Regla- mento» → «Reglamento»
- «nacio- nal» → «nacional»
- «comple- mentarios» → «complementarios»
- «si- guiente» → «siguiente»
- «Ac- ceso» → «Acceso»
- «Im- pregilo» → «Impregilo»

