#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G19 y G24: las dos compuertas que nacieron el 2026-11-29 sin ninguna prueba.

G19 vigila que lo declarado retirado lo esté, y que lo declarado vivo exista.
G24 vigila que ninguna herramienta de la casa escriba en el flujo de aprobación de un tercero.

Las dos salieron de hechos del mismo día: un `bandas.json` que declaraba 99 piezas inexistentes y
17 issues abiertos en un repositorio ajeno con la etiqueta que dispara su bot. Una compuerta sin
prueba es una compuerta que se puede borrar sin que nadie lo note.
"""
import json
import pathlib
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import vara  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = pathlib.Path(self.tmp.name)
        for d in ("docs", "registry", "tools", "REGLAS", "site"):
            (self.raiz / d).mkdir(parents=True, exist_ok=True)
        self._orig = (vara.RAIZ, vara.REGISTRO, vara.DOCS, vara.PUBLICACIONES, vara.BANDAS)
        vara.RAIZ = self.raiz
        vara.REGISTRO = self.raiz / "registry"
        vara.DOCS = self.raiz / "docs"
        vara.PUBLICACIONES = self.raiz / "Arena-Reimagined" / "01-PUBLICACIONES"
        vara.BANDAS = self.raiz / "docs" / "bandas.json"

    def tearDown(self):
        vara.RAIZ, vara.REGISTRO, vara.DOCS, vara.PUBLICACIONES, vara.BANDAS = self._orig
        self.tmp.cleanup()

    def bandas(self, datos):
        vara.BANDAS.write_text(json.dumps(datos), encoding="utf-8")

    def pieza(self, canal, nombre, texto="# pieza\n"):
        d = vara.PUBLICACIONES / canal
        d.mkdir(parents=True, exist_ok=True)
        (d / nombre).write_text(texto, encoding="utf-8")


class EstadoDeRetiro(Base):
    """G19 · estado de retiro."""

    def mide(self):
        inf = vara.InformeVara()
        vara.g19_estado_de_retiro(inf)
        g = inf.compuertas[-1]
        self.assertEqual(g.codigo, "G19")
        return g

    def test_un_canal_vivo_con_su_pieza_pasa(self):
        self.pieza("es-dominicano", "02-algo-MAESTRO-2026-11-29.md")
        self.bandas({"es-dominicano": {"min": 6000, "max": 45000, "_vivo": True,
                                       "piezas": {"02": {"maestro": "02-algo-MAESTRO-2026-11-29.md"}}}})
        self.assertTrue(self.mide().pasa)

    def test_un_canal_vivo_sin_su_pieza_cierra(self):
        self.pieza("es-dominicano", "otra.md")
        self.bandas({"es-dominicano": {"min": 6000, "max": 45000, "_vivo": True,
                                       "piezas": {"02": {"maestro": "02-no-existe-MAESTRO.md"}}}})
        g = self.mide()
        self.assertFalse(g.pasa, "declarar una pieza viva que no está es una promesa vacía")
        self.assertIn("02-no-existe", g.fallos[0])

    def test_una_pieza_historica_no_tiene_que_existir(self):
        self.pieza("es-dominicano", "02-algo-MAESTRO-2026-11-29.md")
        self.bandas({"es-dominicano": {"_vivo": True, "piezas": {
            "01": {"maestro": "01-vieja-MAESTRO-2026-11-14.md", "_retirada": "2026-11-15"},
            "02": {"maestro": "02-algo-MAESTRO-2026-11-29.md"}}}})
        self.assertTrue(self.mide().pasa, "lo retirado se conserva como historia y no se exige")

    def test_piezas_en_la_carpeta_con_todos_los_canales_muertos_cierra(self):
        # El estado real entre el 15-nov y el 29-nov, si la carpeta hubiera vuelto sin declararlo.
        self.pieza("es-dominicano", "02-algo-MAESTRO-2026-11-29.md")
        self.bandas({"es-dominicano": {"_vivo": False,
                                       "piezas": {"02": {"maestro": "02-algo-MAESTRO-2026-11-29.md"}}}})
        g = self.mide()
        self.assertFalse(g.pasa)
        self.assertIn("_vivo", g.fallos[0])

    def test_un_canal_vivo_sin_carpeta_cierra(self):
        self.bandas({"en-ingles": {"_vivo": True, "piezas": {}}})
        self.assertFalse(self.mide().pasa)

    def test_una_pieza_retirada_que_solo_vive_en_su_envio_congelado_se_acepta(self):
        env = vara.DOCS / "envios" / "whatsapp"
        env.mkdir(parents=True, exist_ok=True)
        (env / "01-vieja.md").write_text("congelada", encoding="utf-8")
        self.bandas({"whatsapp": {"_vivo": False, "piezas": {"01": {"archivo": "01-vieja.md"}}}})
        self.assertTrue(self.mide().pasa)


class FronteraDeLaCasa(Base):
    """G24 · frontera de la casa."""

    def mide(self):
        inf = vara.InformeVara()
        vara.g24_frontera_de_la_casa(inf)
        g = inf.compuertas[-1]
        self.assertEqual(g.codigo, "G24")
        return g

    def herramienta(self, nombre, cuerpo):
        (self.raiz / "tools" / nombre).write_text(cuerpo, encoding="utf-8")

    def test_una_herramienta_que_solo_lee_pasa(self):
        self.herramienta("mira.py",
                         'import urllib.request\n'
                         'url = "https://api.github.com/repos/otro/repo/issues?state=all"\n'
                         'urllib.request.urlopen(url)\n')
        self.assertTrue(self.mide().pasa)

    def test_una_herramienta_que_pone_la_etiqueta_de_aprobacion_cierra(self):
        # Es literalmente el error del 2026-11-29: POST a /issues con labels: ["approved"].
        self.herramienta("abre.py",
                         'import json, urllib.request\n'
                         'datos = {"title": "x", "body": "y", "labels": ["approved"]}\n'
                         'urllib.request.urlopen(urllib.request.Request(\n'
                         '    "https://api.github.com/repos/otro/repo/issues", '
                         'data=json.dumps(datos).encode()))\n')
        g = self.mide()
        self.assertFalse(g.pasa, "poner `approved` en un repo ajeno es apretar el botón de otro")
        self.assertIn("abre.py", g.fallos[0])

    def test_una_herramienta_que_quita_etiquetas_cierra(self):
        self.herramienta("limpia.py",
                         'url = "https://api.github.com/repos/otro/repo/issues/1/labels/approved"\n')
        self.assertFalse(self.mide().pasa)

    def test_una_herramienta_que_hace_merge_en_ajeno_cierra(self):
        self.herramienta("funde.py",
                         'url = "https://api.github.com/repos/otro/repo/pulls/7/merge"\n')
        self.assertFalse(self.mide().pasa)

    def test_la_compuerta_no_se_caza_a_si_misma(self):
        # Sin `_solo_codigo`, la compuerta marcaba `tools/vara.py` tres veces por contener los
        # patrones que definen qué es una escritura. Es el caso de la compuerta leyendo su propio
        # manual: hay que distinguir el código del patrón.
        (self.raiz / "tools" / "vara.py").write_text(
            'RUTA = re.compile(r"/labels/[A-Za-z]")   # /labels/approved en un comentario\n'
            '"""Un docstring que menciona POST /issues."""\n'
            'x = 1\n', encoding="utf-8")
        self.assertTrue(self.mide().pasa, "un patrón o un comentario no es una escritura")

    def test_las_dos_estan_enchufadas_en_la_vara(self):
        nombres = [n for n, _ in vara.TODAS]
        self.assertIn("G19 estado de retiro", nombres)
        self.assertIn("G24 frontera de la casa", nombres)


if __name__ == "__main__":
    unittest.main(verbosity=2)
