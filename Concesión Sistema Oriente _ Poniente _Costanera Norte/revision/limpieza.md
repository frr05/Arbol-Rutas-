# Limpieza del documento único · CN

Reglas deterministas (sin LLM) aplicadas solo al Markdown; el árbol y los chunks siguen literales.

- Diccionario: 0 palabras (modelo `spa` de Tesseract) — no disponible: la regla de vocabulario no corrió.
- Vocabulario de la concesión: 13,593 palabras; 0 frecuentes (≥ 3 y en el diccionario).

| Regla | Cambios |
|---|---:|
| barras | 38158 |
| numero | 6865 |
| espacios | 1536 |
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
- «artículo 15º» → «artículo 15°»
- «artículo 7º» → «artículo 7°»
- «artículo 35º» → «artículo 35°»
- «artículo 8º» → «artículo 8°»
- «artículo 9º» → «artículo 9°»

## barras

- «|» → « »

## espacios

- «1.1   Hombres Trabajando   Un   1,150» → «1.1 Hombres Trabajando Un 1,150»
- «5.1   Def. Camineras tipo "W"   MI   4,479 5.2   Tambores Plásticos c/agua   Un » → «5.1 Def. Camineras tipo "W" MI 4,479 5.2 Tambores Plásticos c/agua Un 0,882 PROY»
- «1.1   Excavación en zanja de 0-2 m de profundidad   M3   0,192 1.2   Excavación » → «1.1 Excavación en zanja de 0-2 m de profundidad M3 0,192 1.2 Excavación en zanja»
- «1.4   Relleno de excavación en zanja compactado a mano con pisón   M3   0,088 1.» → «1.4 Relleno de excavación en zanja compactado a mano con pisón M3 0,088 1.5 Rell»
- «1.10   Retiro y transporte de excedentes   M3   0,144» → «1.10 Retiro y transporte de excedentes M3 0,144»
- «2.1   Transporte de materiales   Kg   0,003» → «2.1 Transporte de materiales Kg 0,003»

## guion_corte

- «Regla- mento» → «Reglamento»
- «nacio- nal» → «nacional»
- «comple- mentarios» → «complementarios»
- «si- guiente» → «siguiente»
- «Ac- ceso» → «Acceso»
- «Im- pregilo» → «Impregilo»

