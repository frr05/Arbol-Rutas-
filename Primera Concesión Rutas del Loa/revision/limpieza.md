# Limpieza del documento único · LOA

Reglas deterministas (sin LLM) aplicadas solo al Markdown; el árbol y los chunks siguen literales.

- Diccionario: 0 palabras (modelo `spa` de Tesseract) — no disponible: la regla de vocabulario no corrió.
- Vocabulario de la concesión: 8,884 palabras; 0 frecuentes (≥ 3 y en el diccionario).

| Regla | Cambios |
|---|---:|
| barras | 7350 |
| numero | 824 |
| espacios | 436 |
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
- «31. Explotación u Operación: Comprende: (a) la Operación, Conservación, Mantenci» → «31. Explotación u Operación: Comprende: (a) la Operación, Conservación, Mantenci»
- «Para los efectos administrativos del Contrato de Concesión, las obras a ejecutar» → «Para los efectos administrativos del Contrato de Concesión, las obras a ejecutar»
- «Cuadro: Valor Total Garantía Explotación Sector*   Valor Total Garantía (UF) A  » → «Cuadro: Valor Total Garantía Explotación Sector* Valor Total Garantía (UF) A 120»
- «Los Antecedentes Referenciales que serán puestos a disposición de los Licitantes» → «Los Antecedentes Referenciales que serán puestos a disposición de los Licitantes»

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

