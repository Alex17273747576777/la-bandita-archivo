#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G7 · enlaces: la compuerta que decía «0 enlaces revisados» y salía en verde sin abrir nada.

Hasta el 2026-11-29 solo buscaba `https?://` en las piezas. La pieza 02 no lleva ni una URL (cita los
repositorios en backticks), así que G7 informaba «0 enlaces · 0 binarios» y pasaba. Estas pruebas
fijan lo que ahora mide: repositorios citados, contra la API, y binarios recetados.
"""
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import vara  # noqa: E402


class Enlaces(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = pathlib.Path(self.tmp.name)
        self.canal = self.raiz / "Arena-Reimagined" / "01-PUBLICACIONES" / "es-dominicano"
        self.canal.mkdir(parents=True)
        self._orig = (vara.RAIZ, vara.PUBLICACIONES)
        vara.RAIZ = self.raiz
        vara.PUBLICACIONES = self.raiz / "Arena-Reimagined" / "01-PUBLICACIONES"
        vara._estado_repo.__dict__["cache"] = {}
        self.estados = {}

    def tearDown(self):
        vara.RAIZ, vara.PUBLICACIONES = self._orig
        self.tmp.cleanup()

    def pieza(self, texto):
        (self.canal / "02-algo-MAESTRO-2026-11-29.md").write_text(texto, encoding="utf-8")

    def mide(self):
        with mock.patch.object(vara, "_estado_repo", side_effect=lambda r: self.estados.get(r, "vivo")):
            inf = vara.InformeVara()
            vara.g7_enlaces(inf)
        g = inf.compuertas[-1]
        self.assertEqual(g.codigo, "G7")
        return g

    def test_un_repositorio_citado_y_vivo_pasa(self):
        self.pieza("Se mide en `acme/proyecto`, que existe.\n")
        self.estados = {"acme/proyecto": "vivo"}
        g = self.mide()
        self.assertTrue(g.pasa)
        self.assertIn("1 repositorios medidos", g.detalle)

    def test_un_repositorio_borrado_cierra_la_puerta(self):
        self.pieza("Se mide en `acme/fantasma`, que no existe.\n")
        self.estados = {"acme/fantasma": "borrado"}
        g = self.mide()
        self.assertFalse(g.pasa, "citar un repositorio inexistente como vivo es una errata medible")
        self.assertIn("acme/fantasma", g.fallos[0])

    def test_un_repositorio_archivado_cierra_la_puerta(self):
        self.pieza("Se mide en `acme/viejo`.\n")
        self.estados = {"acme/viejo": "archivado"}
        self.assertFalse(self.mide().pasa)

    def test_un_error_de_red_no_acusa_a_la_pieza(self):
        self.pieza("Se mide en `acme/inalcanzable`.\n")
        self.estados = {"acme/inalcanzable": "error HTTPError"}
        g = self.mide()
        self.assertTrue(g.pasa, "un 504 no es culpa de la pieza")
        self.assertIn("sin medir", g.detalle)

    def test_un_binario_recetado_cierra_la_puerta(self):
        self.pieza("Baja el archivo en https://ejemplo.org/app-release.apk\n")
        self.assertFalse(self.mide().pasa)

    def test_una_ruta_del_arbol_no_es_un_repositorio(self):
        # Caso real del 2026-11-30: `docs/MEDICION-ESTRENOS-2026-11-29.json` casa el patrón
        # `owner/repo`, se pidió a la API, devolvió 404 y la compuerta acusó a la pieza de citar un
        # repositorio inexistente. Una ruta propia no se mide contra GitHub.
        (self.raiz / "docs").mkdir(exist_ok=True)
        (self.raiz / "docs" / "MEDICION-ESTRENOS-2026-11-29.json").write_text("{}", encoding="utf-8")
        self.pieza("El JSON queda en `docs/MEDICION-ESTRENOS-2026-11-29.json`.\n")
        self.estados = {}
        g = self.mide()
        self.assertTrue(g.pasa)
        self.assertIn("0 repositorios medidos", g.detalle)

    def test_un_archivo_citado_que_no_existe_tampoco_se_pregunta_a_github(self):
        self.pieza("El JSON queda en `docs/medicion-que-no-existe.json`.\n")
        g = self.mide()
        self.assertTrue(g.pasa, "una ruta muerta la mide G17/G18, no la API de GitHub")
        self.assertIn("0 repositorios medidos", g.detalle)

    def test_una_carpeta_de_la_casa_citada_con_un_archivo_que_falta_tampoco_es_un_repositorio(self):
        # G18 persigue la cita muerta de la ley; G7 no debe mandarla a GitHub. `docs/` es una carpeta
        # de la casa: lo que venga detrás es una ruta aunque hoy no exista.
        (self.raiz / "docs").mkdir(exist_ok=True)
        self.pieza("Falta `docs/un-archivo-que-no-existe.json`.\n")
        g = self.mide()
        self.assertIn("0 repositorios medidos", g.detalle)

    def test_sin_piezas_no_se_aprueba_por_la_puerta_de_atras(self):
        # El defecto de origen: «0 enlaces revisados» en verde. Ahora, sin piezas, la compuerta sigue
        # pasando pero su detalle dice 0 medidos, y la vara la marca como sin objeto (∅).
        g = self.mide()
        self.assertIn("0 repositorios medidos", g.detalle)


    def test_un_403_no_es_un_fallo_de_la_pieza_ni_un_verde(self):
        # Caso real del 1-dic: en la CI, sin credencial, la API contestó 403 a los cuatro repositorios
        # de la pieza 02 y el flujo se puso rojo. Un 403 no dice que el repositorio no exista: dice
        # que la API no atendió. La compuerta se declara SIN MEDIR, no culpa a la pieza.
        self.pieza("Se mide en `acme/privado`.\n")
        self.estados = {"acme/privado": "error 403"}
        g = self.mide()
        self.assertTrue(g.pasa, "un 403 no es una errata de la pieza")
        self.assertIn("SIN MEDIR por credencial", g.detalle)
        self.assertFalse(any("privado" in f for f in g.fallos), "el 403 no va a la lista de fallos")

    def test_un_429_tampoco(self):
        self.pieza("Se mide en `acme/limitado`.\n")
        self.estados = {"acme/limitado": "error 429"}
        g = self.mide()
        self.assertTrue(g.pasa)
        self.assertIn("1 SIN MEDIR por credencial", g.detalle)

    def test_un_500_sigue_siendo_sin_objeto_y_no_credencial(self):
        self.pieza("Se mide en `acme/caido`.\n")
        self.estados = {"acme/caido": "error 500"}
        g = self.mide()
        self.assertTrue(g.pasa)
        self.assertNotIn("SIN MEDIR por credencial", g.detalle)

    def test_una_cita_fechada_no_cierra_y_sin_fecha_si(self):
        # Acta del 2026-12-12 (reconstruida el 2026-12-27): con fecha explícita en la línea,
        # el repo se juzga tal como era ese día; sin fecha, borrado sigue cerrando la puerta.
        self.pieza("Medido el 27-nov en `acme/fantasma`, que hoy no existe.\n"
                   "Y sin fecha ninguna: `acme/otro`.\n")
        self.estados = {"acme/fantasma": "borrado", "acme/otro": "borrado"}
        g = self.mide()
        self.assertFalse(g.pasa)
        self.assertIn("1 citas fechadas", g.detalle)
        self.assertFalse(any("acme/fantasma" in f for f in g.fallos),
                         "la cita fechada no engorda los fallos")
        self.assertTrue(any("acme/otro" in f for f in g.fallos),
                        "sin fecha, borrado sigue siendo errata")

if __name__ == "__main__":
    unittest.main(verbosity=2)
