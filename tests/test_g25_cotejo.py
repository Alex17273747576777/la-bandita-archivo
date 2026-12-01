# -*- coding: utf-8 -*-
"""G25 muerde: si una pieza publica una cifra que su medición no respalda, la compuerta se cierra.

La regla de la casa dice que una compuerta sin prueba se puede vaciar sin que nadie lo note. Esta
prueba monta un árbol de mentira —una pieza con una cifra inventada y su medición de verdad— y
comprueba que G25 la caza. Sin esto, G25 sería una línea verde más.
"""
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
import vara  # noqa: E402


def montar(tmp_path, cifra_en_la_pieza: int):
    publicaciones = tmp_path / "Arena-Reimagined" / "01-PUBLICACIONES" / "es-dominicano"
    publicaciones.mkdir(parents=True)
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "MEDICION-PIEZA-09-2026-12-01.json").write_text(json.dumps({
        "filas": [{"repo": "a/b", "estrellas": 1234, "forks": 56}],
    }), encoding="utf-8")
    (publicaciones / "09-Una-pieza-de-prueba-es-dominicano-MAESTRO-2026-12-01.md").write_text(
        f"# Pieza\n\nEl proyecto tiene {cifra_en_la_pieza} estrellas y 56 bifurcaciones.\n",
        encoding="utf-8")
    return publicaciones.parent, docs


def correr(tmp_path, cifra):
    publicaciones, docs = montar(tmp_path, cifra)
    antes = (vara.PUBLICACIONES, vara.DOCS)
    vara.PUBLICACIONES, vara.DOCS = publicaciones, docs
    try:
        informe = vara.InformeVara()
        vara.g25_cotejo(informe)
        return informe.compuertas[-1]
    finally:
        vara.PUBLICACIONES, vara.DOCS = antes


def test_una_cifra_que_la_medicion_respalda_pasa(tmp_path):
    c = correr(tmp_path, 1234)
    assert c.pasa, c.fallos
    assert "1 piezas cotejadas" in c.detalle, "si no coteja ninguna, el verde no significa nada"


def test_una_cifra_inventada_cierra_la_compuerta(tmp_path):
    c = correr(tmp_path, 4321)
    assert not c.pasa
    assert any("4321" in f for f in c.fallos), c.fallos
