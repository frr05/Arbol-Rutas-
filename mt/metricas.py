"""Métricas de una concesión procesada y comparación entre concesiones. No usa LLM: lee lo que dejaron las etapas.

- `revision/metricas.json` y `.md` (por concesión): páginas, visión, actos, artículos, fragmentos, relaciones,
  quién respondió las consultas de nodos (Spark, respaldo de OpenRouter o sin respuesta), destinos de `vincular`,
  nodos del árbol, verificación, y tiempo, llamadas, tokens y US$ por etapa (desde `uso_etapas.csv`).
- `COMPARACION_CONCESIONES.csv` y `.md` (raíz del repo): una fila por concesión con `metricas.json`. El tipo de cada
  concesión (urbana/interurbana, reforma, estado) sale de `concesiones.csv`, que se edita a mano.

El tiempo y el costo son **acumulados**: suman todas las corridas registradas de cada etapa (una etapa interrumpida y
repetida cuenta las dos; lo que salió de caché no gasta).
"""
from __future__ import annotations

import csv
import json
import re
import time
from collections import Counter
from pathlib import Path

from .config import RAIZ
from .indice import Proyecto

GRUPOS = {"vision": ("vlm", "texto", "tablas"),
          "nodos": ("actos", "bases", "fragmentos", "relaciones", "vincular")}   # el resto: árbol y salidas
RUTA_CONCESIONES = RAIZ / "concesiones.csv"
COLUMNAS = ["codigo", "nombre", "tipo", "reforma", "estado", "documentos", "paginas", "paginas_vision",
            "paginas_truncadas", "tablas", "actos", "articulos", "fragmentos", "relaciones_aplicadas",
            "relaciones_pendientes", "articulos_modificados", "nodos", "versiones", "nodos_modificados",
            "consultas_nodos", "pct_spark", "pct_respaldo", "pct_sin_respuesta", "verificacion",
            "min_vision", "min_nodos", "min_arbol", "min_total", "min_por_100_pags", "llamadas", "tokens_entrada",
            "tokens_salida", "usd_total", "usd_por_100_pags", "fecha"]


def _csv(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def _paginas_pdf(p: Proyecto) -> int | None:
    import pypdfium2 as pdfium

    from .ocr import leer_registro

    total = 0
    for d in p.documentos:
        if not d.ruta.exists():                          # sin el PDF: lo que registró el OCR, si se hizo
            reg = leer_registro(p, d)
            if not reg:
                return None
            total += reg["paginas"]
            continue
        pdf = pdfium.PdfDocument(d.ruta)
        try:
            total += len(pdf)
        finally:
            pdf.close()
    return total


def _vision(p: Proyecto) -> dict:
    from .texto import variedad

    paginas = [json.loads(f.read_text(encoding="utf-8")) for f in p.dir_vlm.glob("*/p*.json")]
    return {"paginas": len(paginas), "truncadas": sum(bool(r.get("truncado")) for r in paginas),
            "en_bucle": sum(variedad(r.get("texto_vlm", "")) < 0.5 for r in paginas),
            "modelos": dict(Counter(r.get("modelo_usado") or r.get("modelo") for r in paginas))}


def _arbol(p: Proyecto) -> dict:
    ruta = p.carpeta / "nodos_versionados.json"
    if not ruta.exists():
        return {}
    nodos = json.loads(ruta.read_text(encoding="utf-8"))["nodos"]
    con_versiones = [n for n in nodos if n.get("versiones")]
    return {"nodos": len(nodos), "por_tipo": dict(Counter(n["tipo"] for n in nodos).most_common()),
            "versiones": sum(len(n["versiones"]) for n in con_versiones),
            "modificados": sum(len(n["versiones"]) > 1 for n in con_versiones),
            "tablas": sum(n["tipo"] == "tabla" for n in nodos)}


def _verificacion(p: Proyecto) -> dict:
    ruta = p.dir_revision / "verificacion.md"
    if not ruta.exists():
        return {"estado": "sin correr"}
    texto = ruta.read_text(encoding="utf-8")
    estado = re.search(r"\*\*(OK|CON PROBLEMAS)\*\*", texto)
    salida = {"estado": estado[1] if estado else "?"}
    for clave, patron in (("faltan", r"Líneas sin aparecer: (\d+)"), ("repetidas", r"Líneas repetidas: (\d+)"),
                          ("no_literales", r"Versiones con texto no literal: (\d+)"),
                          ("lineas", r"(\d+) líneas no marginales")):
        if m := re.search(patron, texto):
            salida[clave] = int(m[1])
    return salida


def _uso(p: Proyecto) -> dict:
    """Por etapa: corridas, segundos, llamadas, tokens y US$ acumulados, y modelos usados."""
    corridas: dict[tuple[str, str], float] = {}
    etapas: dict[str, dict] = {}
    for f in _csv(p.dir_revision / "uso_etapas.csv"):
        etapa = f["etapa"].split(" (")[0]                       # "relaciones (interrumpida: …)" → relaciones
        e = etapas.setdefault(etapa, {"corridas": 0, "segundos": 0.0, "llamadas": 0, "tokens_entrada": 0,
                                      "tokens_salida": 0, "tokens_razonamiento": 0, "costo_usd": 0.0,
                                      "modelos": {}})
        if (f["fecha"], f["etapa"]) not in corridas:            # una corrida tiene una fila por modelo
            corridas[(f["fecha"], f["etapa"])] = float(f["segundos"])
            e["corridas"] += 1
            e["segundos"] += float(f["segundos"])
        for k in ("llamadas", "tokens_entrada", "tokens_salida", "tokens_razonamiento"):
            e[k] += int(float(f[k] or 0))
        e["costo_usd"] += float(f["costo_usd"] or 0)
        if f["modelo"] != "-":
            e["modelos"][f["modelo"]] = e["modelos"].get(f["modelo"], 0) + int(float(f["llamadas"] or 0))
    return etapas


def calcular(p: Proyecto) -> dict:
    relaciones = _csv(p.dir_revision / "relaciones.csv")
    proveedor = _csv(p.dir_revision / "nodos_proveedor.csv")
    fragmentos = sum(len(json.loads(f.read_text(encoding="utf-8"))["fragmentos"])
                     for f in (p.carpeta / "cache" / "fragmentos").glob("*.json"))
    uso = _uso(p)
    grupos = {g: sum(e["segundos"] for k, e in uso.items() if k in etapas) for g, etapas in GRUPOS.items()}
    grupos["arbol"] = sum(e["segundos"] for k, e in uso.items() if not any(k in v for v in GRUPOS.values()))
    por_tarea: dict[str, Counter] = {}
    for f in proveedor:
        por_tarea.setdefault(f["tarea"], Counter())[f["estado"]] += 1
    return {
        "codigo": p.id, "nombre": p.nombre, "fecha": time.strftime("%Y-%m-%d %H:%M"),
        "documentos": len(p.documentos), "paginas": _paginas_pdf(p), "vision": _vision(p),
        "actos": len(_csv(p.dir_revision / "actos.csv")),
        "articulos": sum(f.get("origen") != "sintetica" for f in _csv(p.dir_revision / "estructura_bases.csv")),
        "fragmentos": fragmentos,
        "relaciones": dict(Counter(f["estado"] for f in relaciones).most_common()),
        "articulos_modificados": len({f["articulo"] for f in relaciones if f["estado"] == "aplicada" and f["articulo"]}),
        "pendientes": len(_csv(p.dir_revision / "pendientes.csv")),
        "proveedor_nodos": {t: dict(c) for t, c in sorted(por_tarea.items())},
        "vinculos": dict(Counter(f["tipo"] for f in _csv(p.dir_revision / "vinculos.csv")).most_common()),
        "arbol": _arbol(p), "verificacion": _verificacion(p), "uso": uso,
        "segundos": {**grupos, "total": sum(grupos.values())},
        "llamadas": sum(e["llamadas"] for e in uso.values()),
        "tokens_entrada": sum(e["tokens_entrada"] for e in uso.values()),
        "tokens_salida": sum(e["tokens_salida"] for e in uso.values()),
        "costo_usd": round(sum(e["costo_usd"] for e in uso.values()), 4),
    }


def _fila(m: dict, tipos: dict) -> dict:
    t = tipos.get(m["codigo"], {})
    prov = Counter()
    for c in m["proveedor_nodos"].values():
        prov.update(c)
    consultas = sum(prov.values())
    pct = lambda k: round(100 * prov[k] / consultas, 1) if consultas else ""
    pags = m["paginas"] or 0
    seg = m["segundos"]
    return {"codigo": m["codigo"], "nombre": t.get("nombre") or m["nombre"], "tipo": t.get("tipo", ""),
            "reforma": t.get("reforma", ""), "estado": t.get("estado", ""), "documentos": m["documentos"],
            "paginas": m["paginas"] if m["paginas"] is not None else "", "paginas_vision": m["vision"]["paginas"],
            "paginas_truncadas": m["vision"]["truncadas"], "tablas": m["arbol"].get("tablas", ""),
            "actos": m["actos"], "articulos": m["articulos"], "fragmentos": m["fragmentos"],
            "relaciones_aplicadas": m["relaciones"].get("aplicada", 0), "relaciones_pendientes": m["pendientes"],
            "articulos_modificados": m["articulos_modificados"], "nodos": m["arbol"].get("nodos", ""),
            "versiones": m["arbol"].get("versiones", ""), "nodos_modificados": m["arbol"].get("modificados", ""),
            "consultas_nodos": consultas, "pct_spark": pct("spark"), "pct_respaldo": pct("respaldo"),
            "pct_sin_respuesta": pct("sin_respuesta"), "verificacion": m["verificacion"]["estado"],
            "min_vision": round(seg["vision"] / 60, 1), "min_nodos": round(seg["nodos"] / 60, 1),
            "min_arbol": round(seg["arbol"] / 60, 1), "min_total": round(seg["total"] / 60, 1),
            "min_por_100_pags": round(seg["total"] / 60 / pags * 100, 1) if pags else "",
            "llamadas": m["llamadas"], "tokens_entrada": m["tokens_entrada"], "tokens_salida": m["tokens_salida"],
            "usd_total": m["costo_usd"], "usd_por_100_pags": round(m["costo_usd"] / pags * 100, 4) if pags else "",
            "fecha": m["fecha"]}


def _md_concesion(m: dict) -> str:
    v, a, s = m["vision"], m["arbol"], m["segundos"]
    md = [f"# Métricas · {m['nombre']} ({m['codigo']})", "", f"Calculado el {m['fecha']} desde los archivos de la "
          "concesión (sin LLM). Tiempo y costo acumulados de todas las corridas registradas en `uso_etapas.csv`.", "",
          "## Resumen", "", "| | |", "|---|---:|",
          f"| Documentos | {m['documentos']} |", f"| Páginas (PDF) | {m['paginas'] if m['paginas'] is not None else '—'} |",
          f"| Páginas leídas con visión | {v['paginas']} (truncadas {v['truncadas']}, en bucle {v['en_bucle']}) |",
          f"| Actos | {m['actos']} |", f"| Artículos de las Bases | {m['articulos']} |",
          f"| Fragmentos | {m['fragmentos']} |", f"| Artículos modificados por circulares | {m['articulos_modificados']} |",
          f"| Operaciones pendientes | {m['pendientes']} |", f"| Nodos | {a.get('nodos', '—')} |",
          f"| Versiones de texto | {a.get('versiones', '—')} |", f"| Nodos con más de una versión | {a.get('modificados', '—')} |",
          f"| Tablas | {a.get('tablas', '—')} |",
          f"| Verificación | {m['verificacion']['estado']} (faltan {m['verificacion'].get('faltan', '—')}, "
          f"repetidas {m['verificacion'].get('repetidas', '—')}) |",
          f"| Tiempo | {s['total'] / 60:.1f} min (visión {s['vision'] / 60:.1f} · nodos {s['nodos'] / 60:.1f} · "
          f"árbol y salidas {s['arbol'] / 60:.1f}) |",
          f"| Llamadas · tokens entrada / salida | {m['llamadas']:,} · {m['tokens_entrada']:,} / {m['tokens_salida']:,} |",
          f"| US$ | {m['costo_usd']:.4f} |", ""]
    md += ["## Visión", "", "| Modelo | Páginas |", "|---|---:|"]
    md += [f"| {k} | {n} |" for k, n in v["modelos"].items()] + [""]
    md += ["## Relaciones por estado", "", "| Estado | Operaciones |", "|---|---:|"]
    md += [f"| {k} | {n} |" for k, n in m["relaciones"].items()] + [""]
    md += ["## Consultas de nodos por proveedor", "",
           "`spark` = respondió Spark · `respaldo` = Spark falló y respondió OpenRouter · `sin_respuesta` = ninguno "
           "(detalle en `nodos_proveedor.csv`).", "", "| Tarea | spark | respaldo | sin_respuesta |", "|---|---:|---:|---:|"]
    md += [f"| {t} | {c.get('spark', 0)} | {c.get('respaldo', 0)} | {c.get('sin_respuesta', 0)} |"
           for t, c in m["proveedor_nodos"].items()] or ["| (sin consultas a Spark) | | | |"]
    md += ["", "## Destino de los fragmentos (`vincular`)", "", "| Tipo | Fragmentos |", "|---|---:|"]
    md += [f"| {k} | {n} |" for k, n in m["vinculos"].items()] + [""]
    md += ["## Nodos por tipo", "", "| Tipo | Nodos |", "|---|---:|"]
    md += [f"| {k} | {n} |" for k, n in a.get("por_tipo", {}).items()] + [""]
    md += ["## Etapas", "", "| Etapa | Corridas | Tiempo | Llamadas | Tokens entrada | Tokens salida | US$ | Modelos |",
           "|---|---:|---:|---:|---:|---:|---:|---|"]
    for k, e in m["uso"].items():
        modelos = ", ".join(f"{x} ({n})" for x, n in e["modelos"].items() if n) or "—"
        md.append(f"| {k} | {e['corridas']} | {e['segundos'] / 60:.1f} min | {e['llamadas']} | {e['tokens_entrada']:,} | "
                  f"{e['tokens_salida']:,} | {e['costo_usd']:.4f} | {modelos} |")
    return "\n".join(md) + "\n"


def _md_comparacion(filas: list[dict]) -> str:
    md = ["# Comparación entre concesiones", "",
          f"Generado el {time.strftime('%Y-%m-%d %H:%M')} con `python main.py metricas`. Una fila por concesión con "
          "`revision/metricas.json`; el tipo sale de `concesiones.csv` (editable). Tiempo y US$ acumulados de todas "
          "las corridas registradas. Detalle de cada concesión en su `revision/metricas.md`.", ""]
    grupos: dict[tuple, list[dict]] = {}
    for f in filas:
        grupos.setdefault((f["tipo"] or "sin clasificar", f["reforma"] or "—"), []).append(f)
    for (tipo, reforma), fs in sorted(grupos.items()):
        md += [f"## {tipo} · reforma: {reforma}", "",
               "| Concesión | Estado | Docs | Págs. | Págs. visión | Nodos | Versiones | Modificados | Relaciones aplicadas / pendientes | % Spark / respaldo | Verificación | Tiempo (min) | min/100 págs. | US$ | US$/100 págs. |",
               "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|"]
        for f in fs:
            md.append(f"| {f['nombre']} ({f['codigo']}) | {f['estado'] or '—'} | {f['documentos']} | {f['paginas']} | "
                      f"{f['paginas_vision']} | {f['nodos']} | {f['versiones']} | {f['nodos_modificados']} | "
                      f"{f['relaciones_aplicadas']} / {f['relaciones_pendientes']} | {f['pct_spark']} / {f['pct_respaldo']} | "
                      f"{f['verificacion']} | {f['min_total']} | {f['min_por_100_pags']} | {f['usd_total']} | "
                      f"{f['usd_por_100_pags']} |")
        md.append("")
    md += ["## Tiempo por grupo de etapas (min)", "", "| Concesión | Visión | Nodos | Árbol y salidas | Total |",
           "|---|---:|---:|---:|---:|"]
    md += [f"| {f['codigo']} | {f['min_vision']} | {f['min_nodos']} | {f['min_arbol']} | {f['min_total']} |" for f in filas]
    return "\n".join(md) + "\n"


def comparar(proyectos: list[Proyecto]) -> list[dict]:
    """Rehace COMPARACION_CONCESIONES.csv/.md con todas las concesiones que tienen revision/metricas.json."""
    tipos = {f["codigo"]: f for f in _csv(RUTA_CONCESIONES)}
    filas = []
    for p in proyectos:
        ruta = p.dir_revision / "metricas.json"
        if ruta.exists():
            filas.append(_fila(json.loads(ruta.read_text(encoding="utf-8")), tipos))
    with (RAIZ / "COMPARACION_CONCESIONES.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNAS, delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    (RAIZ / "COMPARACION_CONCESIONES.md").write_text(_md_comparacion(filas), encoding="utf-8")
    return filas


def metricas(p: Proyecto) -> dict:
    m = calcular(p)
    p.dir_revision.mkdir(parents=True, exist_ok=True)
    (p.dir_revision / "metricas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    (p.dir_revision / "metricas.md").write_text(_md_concesion(m), encoding="utf-8")
    return m
