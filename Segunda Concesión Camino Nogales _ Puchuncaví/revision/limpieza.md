# Limpieza del documento único · PCNP-2

Reglas deterministas (sin LLM) aplicadas solo al Markdown; el árbol y los chunks siguen literales.

- Diccionario: 0 palabras (modelo `spa` de Tesseract) — no disponible: la regla de vocabulario no corrió.
- Vocabulario de la concesión: 10,373 palabras; 0 frecuentes (≥ 3 y en el diccionario).

| Regla | Cambios |
|---|---:|
| barras | 7649 |
| numero | 3001 |
| espacios | 493 |
| puntos_indice | 164 |
| grado | 76 |
| guion_corte | 2 |

## espacios

- «Ministerio de Obras Públicas Gobierno de Chile BASES DE LICITACIÓN RELICITACIÓN » → «Ministerio de Obras Públicas Gobierno de Chile BASES DE LICITACIÓN RELICITACIÓN »
- «1.1   INTRODUCCIÓN … 3» → «1.1 INTRODUCCIÓN … 3»
- «1.2   ANTECEDENTES GENERALES … 3 1.2.1     LEGISLACIÓN APLICABLE … 3 1.2.2     D» → «1.2 ANTECEDENTES GENERALES … 3 1.2.1 LEGISLACIÓN APLICABLE … 3 1.2.2 DEFINICIONE»
- «1.3   DESCRIPCIÓN DEL PROYECTO … 12» → «1.3 DESCRIPCIÓN DEL PROYECTO … 12»
- «1.4   DE LA LICITACIÓN … 1.4.1     DOCUMENTOS QUE CONFORMAN LAS BASES DE LICITAC» → «1.4 DE LA LICITACIÓN … 1.4.1 DOCUMENTOS QUE CONFORMAN LAS BASES DE LICITACIÓN … »
- «1.5   DE LAS OFERTAS … 1.5.1     COSTO DE LA OFERTA … 17 1.5.2     IDIOMA DE LA » → «1.5 DE LAS OFERTAS … 1.5.1 COSTO DE LA OFERTA … 17 1.5.2 IDIOMA DE LA OFERTA … 1»

## puntos_indice

- «................................................................................................................................» → « … »
- «........................................................................................................» → « … »
- « ................................................................................................» → « … »
- « ....................................................................................................................» → « … »
- «................................................................................................................» → « … »
- «................................................................................................................................ » → « … »

## numero

- «Nº » → «N°»
- «Nº» → «N°»
- «N° » → «N°»
- «N ° » → «N°»

## barras

- «|» → « »

## grado

- «artículo 44º» → «artículo 44°»
- «artículo 36º» → «artículo 36°»
- «artículo 19º» → «artículo 19°»
- «artículos 19º» → «artículos 19°»
- «artículo 69º» → «artículo 69°»
- «artículos 36º» → «artículos 36°»

## guion_corte

- «Sec- tor» → «Sector»
- «Excedi- do» → «Excedido»

