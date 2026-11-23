# Limpieza del documento único · LOA

Reglas deterministas (sin LLM) aplicadas solo al Markdown; el árbol y los chunks siguen literales.

- Diccionario: 0 palabras (modelo `spa` de Tesseract) — no disponible: la regla de vocabulario no corrió.
- Vocabulario de la concesión: 8,884 palabras; 0 frecuentes (≥ 3 y en el diccionario).

| Regla | Cambios |
|---|---:|
| barras | 12716 |
| numero | 851 |
| espacios | 479 |
| puntos_indice | 17 |
| grado | 6 |

## numero

- «Nº » → «N°»
- «Nº» → «N°»
- «N° » → «N°»

## barras

- «|» → « »

## espacios

- «MINISTERIO DE HACIENDA OFICINA DE PARTES RECIBIDO SANTIAGO, 13 JUN 2012 CONTRALO» → «MINISTERIO DE HACIENDA OFICINA DE PARTES RECIBIDO SANTIAGO, 13 JUN 2012 CONTRALO»
- «– Que la Circular Aclaratoria N°1 de las Bases de Licitación de la obra pública » → «– Que la Circular Aclaratoria N°1 de las Bases de Licitación de la obra pública »
- «1.      Adjudicatario o Licitante Adjudicatario: El Licitante a quien se adjudiq» → «1. Adjudicatario o Licitante Adjudicatario: El Licitante a quien se adjudique el»
- «2.      Antecedente(s) Referencial(es): Corresponden a los antecedentes entregad» → «2. Antecedente(s) Referencial(es): Corresponden a los antecedentes entregados po»
- «31. Explotación u Operación: Comprende: (a) la Operación, Conservación, Mantenci» → «31. Explotación u Operación: Comprende: (a) la Operación, Conservación, Mantenci»
- «Para los efectos administrativos del Contrato de Concesión, las obras a ejecutar» → «Para los efectos administrativos del Contrato de Concesión, las obras a ejecutar»

## grado

- «artículo 18º» → «artículo 18°»
- «artículo 28º» → «artículo 28°»
- «*» → «°»

## puntos_indice

- « ....» → « … »
- «.... » → « … »
- «....» → « … »
- «. ...» → « … »
- «. ....» → « … »

