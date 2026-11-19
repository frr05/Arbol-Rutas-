"""Revisión de la fase 1 (después de `actos` y `bases`, ANTES de pagar `relaciones`). Sin LLM, en segundos.

`python main.py revisar --proyecto CN [--muestra 10] [--semilla 7] [--articulos 2.4.3.1,1.6.2]`

1. Chequeos por reglas: actos sin fecha o número, actos embebidos, numeración de las Bases (saltos, duplicados),
   instrucciones de circular dentro de las Bases, artículos desproporcionados y páginas de visión truncadas o en bucle.
2. Vista previa de los incisos: cómo quedarán agrupados los párrafos ORIGINALES de cada artículo (las mismas reglas
   de `arbol`: `_parrafos_logicos` + `revision/incisos_correcciones.csv`).
3. Muestra al azar ("control policial"): artículos elegidos al azar, con más probabilidad los que tienen muchos
   incisos. Cada uno con sus páginas del PDF en PNG (`revision/muestra/`) y su vista previa, para comparar a ojo.
   El agente `revisor-incisos` lee este informe, mira las imágenes y anota en `incisos_correcciones.csv` las líneas
   que forman un solo párrafo.

Salida: `revision/revision_fase1.md`.
"""
from __future__ import annotations

import json
import random
import re
import statistics
from pathlib import Path

from . import config
from .indice import Proyecto

MUESTRA_DPI = config.env_int("MUESTRA_DPI", 100)
MUESTRA_TABLAS = 6                # páginas de tabla al azar (imagen + JSON) para el revisor
MAX_PAGINAS = 3                   # páginas renderizadas por artículo de la muestra
CORTO = 60                        # caracteres: un inciso más corto cuenta como "chico"
_RE_INSTR = re.compile(r"^\s*\d{1,3}\s*[.)\-]\s*En\s+(?:el\s+)?(?:art[íi]culo\s+|numeral\s+)?[\dIVXA]+(?:\.\d+)+.*"
                       r"se\s+(?:rectifica|reemplaza|agrega|elimina|modifica|adiciona)", re.I)


def _vista_previa(p: Proyecto) -> tuple[list, dict, list[dict]]:
    """(secciones con sus incisos de vista previa, líneas del PDF de las Bases por índice, estructura)."""
    from .arbol import _parrafos_logicos, agrupar_manual, leer_agrupaciones
    from .bases import documento_bases, leer_estructura
    from .consolidar import Estado
    from .texto import leer_lineas

    bases = documento_bases(p)
    lineas = leer_lineas(p, bases.id)
    estructura = leer_estructura(p)
    estado = Estado(p.id, bases.id, estructura, lineas)
    grupos = leer_agrupaciones(p)
    salida = []
    for s in estado.secciones:
        incisos = agrupar_manual(_parrafos_logicos(s.parrafos), grupos.get(s.numero, []))
        salida.append((s, incisos))
    return salida, {ln["i"]: ln for ln in lineas}, estructura["secciones"]


def _paginas(s, incisos, por_i: dict) -> list[int]:
    ids = list(s.titulo_lineas) + [i for par in incisos for seg in par.segmentos for i in seg["lineas"]]
    return sorted({por_i[i]["pag"] for i in ids if i in por_i})


def _render(p: Proyecto, doc_ruta: Path, numero: str, paginas: list[int]) -> list[str]:
    from .ocr import renderizar

    carpeta = p.dir_revision / "muestra"
    carpeta.mkdir(parents=True, exist_ok=True)
    rutas = []
    for n in paginas[:MAX_PAGINAS]:
        ruta = carpeta / f"{numero.replace('.', '_')}_p{n:04d}.png"
        if not ruta.exists():
            renderizar(doc_ruta, n, MUESTRA_DPI).save(ruta, optimize=True)
        rutas.append(str(ruta))
    return rutas


def _seccion_tablas(p: Proyecto, azar: random.Random, avisos: list[str]) -> list[str]:
    """Páginas de tabla por motivo y estado, tablas descartadas al leer (timbres, casi vacías) y una muestra al azar
    de páginas con su imagen y su JSON, para que el revisor compare."""
    import csv
    from collections import Counter

    from .tablas import _descartable, _formulario, _limpiar, _ruta_json

    ruta = p.dir_revision / "paginas_tabla.csv"
    if not ruta.exists():
        return ["## Tablas", "", "Sin `paginas_tabla.csv` (no se corrió `tablas`).", ""]
    with ruta.open(encoding="utf-8-sig", newline="") as fh:
        filas = list(csv.DictReader(fh, delimiter=";"))
    vacias, descartadas, total, con_datos = [], 0, 0, []
    for f in filas:
        r = _ruta_json(p, f["documento"], int(f["pagina"]))
        if not r.exists():
            continue
        datos = json.loads(r.read_text(encoding="utf-8"))
        tablas = [_formulario(_limpiar(t)) for t in datos.get("tablas", [])]
        total += len(tablas)
        malas = sum(_descartable(t) for t in tablas)
        descartadas += malas
        if not tablas and datos.get("estado") != "rechazada":
            vacias.append(f"{f['documento']} p{f['pagina']}")
        if len(tablas) > malas:
            con_datos.append((f, datos))
    estados = Counter(f["json"] for f in filas)
    if estados.get("rechazada"):
        avisos.append(f"{estados['rechazada']} páginas con tabla rechazada por la validación (texto sí está en el árbol)")
    md = ["## Tablas", "",
          f"{len(filas)} páginas con tabla · por motivo: "
          + ", ".join(f"{k} {v}" for k, v in Counter(f["motivos"] for f in filas).most_common())
          + f" · JSON: " + ", ".join(f"{k} {v}" for k, v in estados.most_common()), "",
          f"{total} tablas leídas · {descartadas} descartadas al leer (timbres o casi vacías) · "
          f"{len(vacias)} páginas sin ninguna tabla (falsos positivos de la detección)"
          + (f": {', '.join(vacias[:20])}" if vacias else ""), ""]
    muestra = azar.sample(con_datos, min(MUESTRA_TABLAS, len(con_datos)))
    if muestra:
        md += ["### Muestra de tablas", "", "Compara la imagen con el JSON: columnas corridas, filas que faltan, "
               "timbres o formularios en blanco que pasaron, tablas partidas o duplicadas.", ""]
    for f, datos in muestra:
        doc = p.doc(f["documento"])
        imgs = _render(p, doc.ruta, f"tabla_{doc.id}", [int(f["pagina"])]) if doc.ruta.exists() else []
        md += [f"#### {doc.id} p{f['pagina']} · motivo {f['motivos']}", ""] + [f"- imagen: `{i}`" for i in imgs]
        for t in datos.get("tablas", []):
            t = _formulario(_limpiar(t))
            marca = " (se descarta al leer)" if _descartable(t) else ""
            md.append(f"- tabla{marca}: {len(t['filas'])} filas × {len(t['encabezados'])} columnas · encabezados: "
                      + " | ".join(t["encabezados"])[:200])
            md += [f"  - {' | '.join(fila)[:200]}" for fila in t["filas"][:3]]
        md.append("")
    return md


def revisar(p: Proyecto, muestra: int = 10, semilla: int | None = None,
            articulos: list[str] | None = None) -> Path:
    from .actos import leer_actos
    from .bases import documento_bases
    from .numerales import clave_numero
    from .texto import variedad

    avisos: list[str] = []
    md = [f"# Revisión fase 1 · {p.nombre} ({p.id})", ""]

    # --- 1a. actos ---------------------------------------------------------------------------------------
    actos = leer_actos(p)
    sin_fecha = [a["acto"] for a in actos if not a["fecha"]]
    sin_numero = [a["acto"] for a in actos if not a["numero"] and re.search(r"circular|decreto|resoluci|convenio", a["tipo"])
                  and a.get("origen") != "embebido"]
    embebidos = [a for a in actos if a.get("origen") == "embebido"]
    circulares = [a for a in actos if "circular" in a["tipo"] and a["numero"].isdigit()]
    nums = sorted({int(a["numero"]) for a in circulares})
    faltan_circ = [n for n in range(1, max(nums) + 1) if n not in nums] if nums else []
    if sin_fecha:
        avisos.append(f"actos sin fecha (quedan al final de su etapa): {', '.join(sin_fecha)}")
    if sin_numero:
        avisos.append(f"actos sin número: {', '.join(sin_numero)}")
    if faltan_circ:
        avisos.append(f"faltan circulares en la secuencia: N° {', '.join(map(str, faltan_circ))}")
    md += ["## Actos", "", f"{len(actos)} actos · {len(circulares)} circulares numeradas (N° {', '.join(map(str, nums))})"
           + (f" · {len(embebidos)} embebidos" if embebidos else ""), "",
           "| Acto | Págs. | Fecha | Tipo | N° | Origen |", "|---|---|---|---|---|---|"]
    md += [f"| {a['acto']} | {a['pag_inicio']}–{a['pag_fin']} | {a['fecha'] or '**?**'} | {a['tipo']} | "
           f"{a['numero'] or '—'} | {a['origen']} |" for a in actos] + [""]

    # --- 1b. visión ---------------------------------------------------------------------------------------
    vlm = [json.loads(f.read_text(encoding="utf-8")) for f in p.dir_vlm.glob("*/p*.json")]
    malas = [f"{r['documento']} p{r['pagina']}" + (" (truncada)" if r.get("truncado") else " (en bucle)")
             for r in vlm if r.get("truncado") or variedad(r.get("texto_vlm", "")) < 0.5]
    if malas:
        avisos.append(f"{len(malas)} páginas de visión truncadas o en bucle: {', '.join(malas[:10])}")
    md += ["## Visión", "", f"{len(vlm)} páginas · truncadas o en bucle: {len(malas)}"
           + (f" ({', '.join(malas[:20])})" if malas else ""), ""]

    # --- 1c. Bases ----------------------------------------------------------------------------------------
    secciones, por_i, crudas = _vista_previa(p)
    numeros = [s.numero for s, _ in secciones]
    duplicados = sorted({n for n in numeros if numeros.count(n) > 1})
    saltos, ultimo = [], {}
    for n in numeros:
        partes = n.split(".")
        if len(partes) > 1 and partes[-1].isdigit():
            padre, k = ".".join(partes[:-1]), int(partes[-1])
            if padre in ultimo and k != ultimo[padre] + 1:
                saltos.append(f"{padre}.{ultimo[padre]}→{n}")
            ultimo[padre] = k
    instr = [(s.numero, par.texto.splitlines()[0][:90]) for s, incs in secciones for par in incs
             if any(_RE_INSTR.match(ln) for ln in par.texto.splitlines())]
    largos = [len(par.texto) for _, incs in secciones for par in incs]
    n_inc = [(s, incs) for s, incs in secciones]
    grandes = sorted(n_inc, key=lambda x: -len(x[1]))[:12]
    med_inc = statistics.median([len(i) for _, i in n_inc if i]) if n_inc else 0
    muchas_pags = [(s.numero, len(_paginas(s, incs, por_i))) for s, incs in secciones
                   if len(_paginas(s, incs, por_i)) > 30]
    if duplicados:
        avisos.append(f"numerales duplicados en las Bases: {', '.join(duplicados[:10])}")
    if saltos:
        avisos.append(f"{len(saltos)} saltos en la numeración de las Bases: {', '.join(saltos[:10])}")
    if len(instr) >= 3:
        avisos.append(f"{len(instr)} instrucciones de circular dentro de las Bases (¿acto embebido?): "
                      + ", ".join(sorted({n for n, _ in instr}))[:200])
    if muchas_pags:
        avisos.append("artículos de más de 30 páginas (¿otro texto colgado?): "
                      + ", ".join(f"{n} ({k} págs.)" for n, k in muchas_pags))
    chicos = sum(l < CORTO for l in largos)
    md += ["## Bases", "",
           f"{len(secciones)} secciones · duplicados: {len(duplicados)} · saltos: {len(saltos)} · "
           f"instrucciones de circular dentro: {len(instr)}", "",
           f"**Vista previa de incisos**: {len(largos)} incisos · mediana {statistics.median(largos) if largos else 0:.0f} "
           f"caracteres · < {CORTO} caracteres: {chicos} ({100 * chicos / max(1, len(largos)):.0f} %) · "
           f"mediana de incisos por artículo: {med_inc:.0f}", "",
           "| Artículo con más incisos | Incisos | < 60 car. | Págs. |", "|---|---:|---:|---:|"]
    md += [f"| {s.numero} {s.titulo[:60]} | {len(incs)} | {sum(len(i.texto) < CORTO for i in incs)} | "
           f"{len(_paginas(s, incs, por_i))} |" for s, incs in grandes] + [""]
    if saltos:
        md += ["Saltos: " + ", ".join(saltos), ""]
    if instr:
        md += ["Instrucciones dentro de las Bases:", ""] + [f"- {n}: «{t}»" for n, t in instr[:15]] + [""]

    # --- 2. muestra al azar ---------------------------------------------------------------------------------
    semilla = semilla if semilla is not None else random.randrange(10 ** 6)
    azar = random.Random(semilla)
    candidatos = [(s, incs) for s, incs in secciones if len(incs) >= 3]
    elegidos: list = []
    if articulos:
        claves = {clave_numero(a) for a in articulos}
        elegidos = [(s, incs) for s, incs in secciones if s.numero in claves]
    else:
        pesados = list(candidatos)
        for _ in range(min(muestra // 2 + muestra % 2, len(pesados))):     # mitad: más peso a los con más incisos
            k = azar.choices(range(len(pesados)), weights=[len(i) for _, i in pesados])[0]
            elegidos.append(pesados.pop(k))
        resto = [c for c in candidatos if c not in elegidos]
        elegidos += azar.sample(resto, min(muestra - len(elegidos), len(resto)))   # mitad: uniforme
    doc = documento_bases(p)
    md += ["## Muestra al azar", "",
           f"Semilla {semilla} (repetir: `--semilla {semilla}`). Por artículo: imágenes de sus páginas (hasta "
           f"{MAX_PAGINAS}) y la vista previa de sus incisos con el rango de líneas (`L desde–hasta`, índice `i` de "
           f"`cache/texto/{doc.id}.json`). Para unir: `revision/incisos_correcciones.csv` "
           "(`articulo;desde;hasta;nota`).", ""]
    for s, incs in elegidos:
        pags = _paginas(s, incs, por_i)
        imgs = _render(p, doc.ruta, s.numero, pags) if doc.ruta.exists() else []
        md += [f"### {s.numero} · {s.titulo[:90]}", "",
               f"{len(incs)} incisos · págs. {pags[0] if pags else '?'}–{pags[-1] if pags else '?'}", ""]
        md += [f"- imagen: `{i}`" for i in imgs] + [""]
        for k, par in enumerate(incs, 1):
            ls = [i for seg in par.segmentos for i in seg["lineas"]]
            marca = "" if not (par.acto or par.cita) else " (modificado)"
            texto = re.sub(r"\s+", " ", par.texto)[:140]
            md.append(f"- i{k} `L{min(ls) if ls else '?'}–{max(ls) if ls else '?'}` ({len(par.texto)} car.){marca}: {texto}")
        md.append("")

    md += _seccion_tablas(p, azar, avisos)

    md[2:2] = (["## Avisos por reglas", ""] + [f"- ⚠ {a}" for a in avisos] + [""] if avisos
               else ["## Avisos por reglas", "", "- Sin avisos.", ""])
    # con --articulos no se pisa el informe de la muestra al azar (el revisor lo sigue usando)
    ruta = p.dir_revision / ("revision_fase1_articulos.md" if articulos else "revision_fase1.md")
    ruta.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"  {p.id}: {len(avisos)} avisos · {len(largos)} incisos (vista previa, {chicos} chicos) · "
          f"muestra de {len(elegidos)} artículos (semilla {semilla}) → {ruta}")
    for a in avisos:
        print(f"    ⚠ {a}")
    return ruta
