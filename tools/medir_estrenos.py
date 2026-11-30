#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MEDIR ESTRENOS · los programas nacidos hace poco, medidos el día que se citan.

La regla de la casa (CORAZON, NOTA DE REGLA del 2026-11-29) es que toda cifra publicada deja su JSON
en el árbol. Este programa hace las dos cosas a la vez: mide y deja el JSON, con la hora del corte
dentro, para que la pieza se pueda reconstruir sin volver a creerle nada a nadie.

Qué mide, y por qué cada cosa:

  creado       fecha de nacimiento del repositorio: es lo que hace «estreno» a un estreno.
  estrellas    fama. Se anota, pero no decide nada por sí sola.
  licencia     si no hay licencia, no hay permiso. `NOASSERTION` se informa como lo que es.
  empujón      último movimiento del código. Un estreno quieto es un abandono temprano.
  entrega      última publicación y cuántos adjuntos trae: sin adjunto no hay nada que bajar.
  huella       se separa en dos, como aprendió el corte del 27-nov: lo que **publica el proyecto**
               (archivos .sha256, .asc, checksums…) y lo que solo calcula la API de GitHub. Llamar
               «checksum» a lo segundo infla la cifra.

Uso:
  GH_TOKEN=... python3 tools/medir_estrenos.py                      # descubre y mide 20
  GH_TOKEN=... python3 tools/medir_estrenos.py --desde 2026-08-01 --cuantos 20
  python3 tools/medir_estrenos.py --repos a/b,c/d                   # medir una lista a mano
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
API = "https://api.github.com"


def _cabeceras() -> dict[str, str]:
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
    c = {"Accept": "application/vnd.github+json", "User-Agent": "la-bandita-estrenos/1.0"}
    if t:
        c["Authorization"] = f"Bearer {t}"
    return c


def pide(ruta: str, intentos: int = 2) -> tuple[dict | list | None, str]:
    """GET a la API. Devuelve (dato, «») o (None, motivo). Un error no se convierte en cero."""
    for n in range(intentos):
        try:
            with urllib.request.urlopen(urllib.request.Request(API + ruta, headers=_cabeceras()),
                                        timeout=60) as r:
                return json.loads(r.read().decode("utf-8")), ""
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and n + 1 < intentos:
                time.sleep(5 * (n + 1))
                continue
            return None, f"error {e.code}"
        except Exception as e:                                  # noqa: BLE001
            if n + 1 < intentos:
                time.sleep(3)
                continue
            return None, f"error de red: {type(e).__name__}"
    return None, "error de red"


HUELLA = re.compile(r"(sha\d*|checksum|digest|\.asc$|\.sig$|\.minisig$|sums?\.txt)", re.I)


def mide_repo(nombre: str) -> dict:
    d, err = pide(f"/repos/{nombre}")
    if d is None:
        return {"repo": nombre, "estado": "sin medir", "motivo": err}
    rel, err_rel = pide(f"/repos/{nombre}/releases/latest")
    if err_rel == "error 404":
        err_rel = ""            # 404 en /releases/latest significa «no hay ninguna publicación»
        rel = None
    adjuntos = rel.get("assets", []) if isinstance(rel, dict) else []
    propias = [a["name"] for a in adjuntos if HUELLA.search(a.get("name", ""))]
    api_digest = [a["name"] for a in adjuntos if a.get("digest")]
    return {
        "repo": d.get("full_name", nombre),
        "estado": "vivo",
        "creado": (d.get("created_at") or "")[:10],
        "estrellas": d.get("stargazers_count"),
        "bifurcado": bool(d.get("fork")),
        "archivado": bool(d.get("archived")),
        "licencia": ((d.get("license") or {}).get("spdx_id") or "sin licencia"),
        "empujon": (d.get("pushed_at") or "")[:10],
        "lenguaje": d.get("language") or "—",
        "descripcion": (d.get("description") or "").strip(),
        "entrega": {
            "tag": (rel or {}).get("tag_name") or "",
            "fecha": ((rel or {}).get("published_at") or "")[:10],
            "adjuntos": len(adjuntos),
            "solo_digest_api": len(api_digest),
            "huella_del_proyecto": propias,
            "sin_entrega": isinstance(rel, dict) is False and not err_rel,
            "sin_medir": bool(err_rel),
            "motivo": err_rel,
        },
    }


def descubre(desde: str, cuantos: int, estrellas: str = ">400", extra: str = "") -> list[str]:
    """Repositorios nacidos después de `desde`, ordenados por estrellas, con licencia y sin archivar."""
    vistos: list[str] = []
    for pagina in (1, 2):
        q = (f"/search/repositories?q=created:>{desde}+stars:{estrellas}+fork:false{extra}"
             f"&sort=stars&order=desc&per_page=100&page={pagina}")
        d, err = pide(q)
        if not isinstance(d, dict):
            print(f"  descubrimiento interrumpido: {err}", file=sys.stderr)
            break
        for it in d.get("items", []):
            if it.get("archived") or it.get("fork"):
                continue
            if not (it.get("license") or {}).get("spdx_id"):
                continue
            vistos.append(it["full_name"])
        time.sleep(2)      # la búsqueda sin token permite 10 peticiones por minuto
    # se conserva el orden de estrellas y se corta
    return list(dict.fromkeys(vistos))[: cuantos * 4]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", default="2026-08-01")
    ap.add_argument("--cuantos", type=int, default=20)
    ap.add_argument("--repos", default="")
    ap.add_argument("--estrellas", default=">400", help="rango para la búsqueda, p. ej. 50..500")
    ap.add_argument("--extra", default="", help="trozo de consulta añadido, p. ej. +language:kotlin")
    ap.add_argument("--salida", default="")
    ap.add_argument("--fusionar", action="store_true",
                    help="añade los medidos al JSON de salida si ya existe (misma fecha, otra banda)")
    a = ap.parse_args()

    hoy = date.today()
    if a.repos:
        lista = [r.strip() for r in a.repos.split(",") if r.strip()]
    else:
        lista = descubre(a.desde, a.cuantos, a.estrellas, a.extra)

    medidos: list[dict] = []
    for nombre in lista:
        m = mide_repo(nombre)
        if m["estado"] == "vivo" and m["entrega"].get("sin_medir"):
            m["estado"] = "sin medir"          # el repositorio respondió, su entrega no: no se inventa
            m["motivo"] = "entrega " + m["entrega"]["motivo"]
        medidos.append(m)
        marca = "·" if m["estado"] == "vivo" else "✗"
        print(f"  {marca} {nombre}", file=sys.stderr)
        if m["estado"] == "vivo":
            rel = m["entrega"]
            # se descartan los que no tienen nada que bajar: una pieza sobre «mira este repo vacío» no
            # sirve. También los archivados y los bifurcados.
            if m["archivado"] or m["bifurcado"] or rel["sin_entrega"] or not rel["adjuntos"]:
                m["estado"] = "descartado"
                m["motivo"] = ("archivado" if m["archivado"] else "bifurcado" if m["bifurcado"]
                               else "sin entrega" if rel["sin_entrega"] else "entrega sin adjuntos")

    utiles = [m for m in medidos if m["estado"] == "vivo"][: a.cuantos]
    corte = datetime.now(timezone.utc).astimezone()
    salida = {
        "_nota": ("Medición de estrenos: repositorios nacidos después de la fecha pedida, medidos contra "
                  "la API de GitHub. Cada cifra de la pieza sale de aquí. La huella se separa en dos: lo "
                  "que publica el proyecto y lo que solo calcula la API."),
        "medido_en": corte.date().isoformat(),
        "medido_a_las": corte.strftime("%H:%M"),
        "zona": corte.tzname() or "",
        "desde": a.desde,
        "busqueda": {"estrellas": a.estrellas, "extra": a.extra},
        "pedidos": len(lista),
        "medidos": len([m for m in medidos if m["estado"] != "sin medir"]),
        "sin_medir": [m["repo"] for m in medidos if m["estado"] == "sin medir"],
        "descartados": [{"repo": m["repo"], "motivo": m.get("motivo", "")}
                        for m in medidos if m["estado"] == "descartado"],
        "estrenos": utiles,
        "resumen": {
            "con_huella_del_proyecto": len([m for m in utiles if m["entrega"]["huella_del_proyecto"]]),
            "solo_digest_api": len([m for m in utiles
                                    if not m["entrega"]["huella_del_proyecto"]
                                    and m["entrega"]["solo_digest_api"]]),
            "sin_huella": len([m for m in utiles if not m["entrega"]["huella_del_proyecto"]
                               and not m["entrega"]["solo_digest_api"]]),
            "estrellas": sum(m["estrellas"] or 0 for m in utiles),
            "dias_desde_entrega_max": max(
                [(date.fromisoformat(m["entrega"]["fecha"]) - date.today()).days * -1
                 for m in utiles if m["entrega"]["fecha"]], default=0),
        },
    }
    destino = Path(a.salida) if a.salida else DOCS / f"MEDICION-ESTRENOS-{corte.date().isoformat()}.json"
    if a.fusionar and destino.exists():
        previo = json.loads(destino.read_text(encoding="utf-8"))
        ya = {m["repo"] for m in previo.get("estrenos", [])}
        previo["estrenos"] = previo.get("estrenos", []) + [m for m in utiles if m["repo"] not in ya]
        previo.setdefault("bandas", []).append({"desde": a.desde, "estrellas": a.estrellas,
                                                "extra": a.extra, "medidos": len(utiles)})
        todos = previo["estrenos"]
        previo["resumen"] = {
            "con_huella_del_proyecto": len([m for m in todos if m["entrega"]["huella_del_proyecto"]]),
            "solo_digest_api": len([m for m in todos if not m["entrega"]["huella_del_proyecto"]
                                    and m["entrega"]["solo_digest_api"]]),
            "sin_huella": len([m for m in todos if not m["entrega"]["huella_del_proyecto"]
                               and not m["entrega"]["solo_digest_api"]]),
            "estrellas": sum(m["estrellas"] or 0 for m in todos),
            "dias_desde_entrega_max": max(
                [(date.fromisoformat(m["entrega"]["fecha"]) - date.today()).days * -1
                 for m in todos if m["entrega"]["fecha"]], default=0),
        }
        previo["sin_medir"] = sorted(set(previo.get("sin_medir", []) + salida["sin_medir"]))
        previo["descartados"] = previo.get("descartados", []) + salida["descartados"]
        previo["pedidos"] = previo.get("pedidos", 0) + salida["pedidos"]
        salida = previo
    destino.write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(utiles)} estrenos medidos · {salida['resumen']}")
    print(f"JSON en {destino.relative_to(RAIZ) if destino.is_relative_to(RAIZ) else destino}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
