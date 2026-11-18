# Limpieza del documento único · LOA

Reglas deterministas (sin LLM) aplicadas solo al Markdown; el árbol y los chunks siguen literales.

- Diccionario: 0 palabras (modelo `spa` de Tesseract) — no disponible: la regla de vocabulario no corrió.
- Vocabulario de la concesión: 8,884 palabras; 0 frecuentes (≥ 3 y en el diccionario).

| Regla | Cambios |
|---|---:|
| barras | 7710 |
| numero | 827 |
| espacios | 447 |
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
- «Tabla N°1: Sectores del Proyecto Sector   Descripción   Dm Inicio - Dm Fin   Lon» → «Tabla N°1: Sectores del Proyecto Sector Descripción Dm Inicio - Dm Fin Longitud »
- «Cuadro: Valor Total Garantía Explotación Sector*   Valor Total Garantía (UF) A  » → «Cuadro: Valor Total Garantía Explotación Sector* Valor Total Garantía (UF) A 120»
- «Tabla N°2: Antecedentes Referenciales Nº   Descripción   Consultor 1   Estudio d» → «Tabla N°2: Antecedentes Referenciales Nº Descripción Consultor 1 Estudio de Inge»

## grado

- «artículo 18º» → «artículo 18°»
- «artículo 28º» → «artículo 28°»
- «*» → «°»

## puntos_indice

- « ....» → « … »
- «.... » → « … »
- «....» → « … »
- «. ... » → « … »
- «. ....» → « … »
- «. ...» → « … »

