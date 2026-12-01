# -*- coding: utf-8 -*-
"""El cotejo no puede caerse porque la medición llame a sus fichas de otra manera.

La serie reabierta del 29-nov guarda sus fichas en `filas` y las llama `estrellas`,
`licencia`, `creado`; las mediciones viejas usan `fichas`/`repos` y `stars`/`lic`/`push`.
Antes, `coteja.py` leía solo `d["fichas"]` y se caía con KeyError: el cotejo no llegaba
a cotejar nada. Estas pruebas fijan las dos cosas: que entiende los dos dialectos y que
la pieza 04 —la única escrita con el dialecto nuevo— no tiene ni una cifra sin respaldo.
"""
import json
import pathlib
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
import coteja  # noqa: E402

MED = RAIZ / "docs" / "MEDICION-PIEZA-04-2026-12-01.json"
MAESTRO = next((RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES" / "es-dominicano").glob("04-*MAESTRO-*.md"))


def test_fichas_de_entiende_los_tres_nombres():
    assert coteja.fichas_de({"filas": [{"repo": "a/b"}]}) == [{"repo": "a/b"}]
    assert coteja.fichas_de({"fichas": [{"repo": "a/b"}]}) == [{"repo": "a/b"}]
    assert coteja.fichas_de({"repos": [{"repo": "a/b"}]}) == [{"repo": "a/b"}]
    assert coteja.fichas_de({}) == []


def test_normalizar_traduce_el_dialecto_de_la_serie_reabierta():
    f = coteja.normalizar({"repo": "a/b", "estrellas": 2006, "licencia": "MIT",
                           "creado": "2026-11-22",
                           "entrega": {"tag": "v1.0.2", "adjuntos": 7,
                                       "huella_del_proyecto": ["SHA256SUMS.txt"]}})
    assert f["stars"] == 2006 and f["lic"] == "MIT"
    assert f["adjuntos_ultima"] == 7 and f["huellas_ultima"] == 1
    assert isinstance(f["dias_nace"], int) and f["dias_nace"] > 0


def test_la_pieza_04_no_tiene_cifras_sin_respaldo():
    r = subprocess.run([sys.executable, str(RAIZ / "tools" / "coteja.py"),
                        "--pieza", str(MAESTRO), "--medicion", str(MED)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "0 fuera de la medición" in r.stdout


def test_la_medicion_declara_de_donde_sale_cada_cifra_de_la_familia():
    d = json.loads(MED.read_text(encoding="utf-8"))
    fam = d["familia_firmada"]
    assert len(fam["repos"]) == 6
    assert set(fam["estrellas_por_repo"]) == set(fam["repos"])
    assert set(fam["zip_bytes_por_repo"]) == set(fam["repos"])
    assert sum(fam["forks_por_repo"].values()) == fam["forks_de_la_familia"]
    assert fam["proporcion"]["familia_bifurcaciones"] == fam["forks_de_la_familia"]
