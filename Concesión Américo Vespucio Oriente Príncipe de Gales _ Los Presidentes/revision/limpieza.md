# Limpieza del documento único · AVO

Reglas deterministas (sin LLM) aplicadas solo al Markdown; el árbol y los chunks siguen literales.

- Diccionario: 0 palabras (modelo `spa` de Tesseract) — no disponible: la regla de vocabulario no corrió.
- Vocabulario de la concesión: 10,484 palabras; 0 frecuentes (≥ 3 y en el diccionario).

| Regla | Cambios |
|---|---:|
| barras | 4587 |
| numero | 1749 |
| espacios | 455 |
| puntos_indice | 450 |
| grado | 16 |

## puntos_indice

- «........................................................................» → « … »
- «........................................................................................» → « … »
- « ....................................................................» → « … »
- « ........................................................................» → « … »
- « ........................................................................................» → « … »
- «..................................................................» → « … »

## espacios

- «Ministerio de Obras Públicas Gobierno de Chile GOBIERNO DE CHILE MINISTERIO DE O» → «Ministerio de Obras Públicas Gobierno de Chile GOBIERNO DE CHILE MINISTERIO DE O»
- «1.1            INTRODUCCIÓN … 3» → «1.1 INTRODUCCIÓN … 3»
- «1.2            ANTECEDENTES GENERALES … 3 1.2.1          LEGISLACIÓN APLICABLE …» → «1.2 ANTECEDENTES GENERALES … 3 1.2.1 LEGISLACIÓN APLICABLE … 3 1.2.2 DEFINICIONE»
- «1.3            DESCRIPCIÓN DEL PROYECTO … 13» → «1.3 DESCRIPCIÓN DEL PROYECTO … 13»
- «1.4            DE LA LICITACIÓN … 15 1.4.1          DOCUMENTOS QUE CONFORMAN LAS» → «1.4 DE LA LICITACIÓN … 15 1.4.1 DOCUMENTOS QUE CONFORMAN LAS BASES DE LICITACIÓN»
- «1.5            DE LAS OFERTAS … 18 1.5.1          COSTO DE LA OFERTA … 19 1.5.2 » → «1.5 DE LAS OFERTAS … 18 1.5.1 COSTO DE LA OFERTA … 19 1.5.2 IDIOMA DE LA OFERTA »

## numero

- «Nº » → «N°»
- «Nº» → «N°»
- «N° » → «N°»

## barras

- «|» → « »

## grado

- «artículo 19º» → «artículo 19°»
- «artículo 69º» → «artículo 69°»
- «artículo 36º» → «artículo 36°»
- «artículo 13º» → «artículo 13°»
- «artículo 1º» → «artículo 1°»
- «artículos 18º» → «artículos 18°»

