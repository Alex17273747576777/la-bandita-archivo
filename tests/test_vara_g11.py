#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G11: la compuerta del manual v3.0 deja de ser un adorno.

Hasta el 2026-11-30 devolvía `pasa=True` siempre y publicaba una cifra escrita a mano («5/5 piezas
VERDE») mientras `manual_gate --verificar` decía 10 textos vivos. No leía nada: era una línea verde
en el informe. Estas pruebas fijan lo contrario:

  · con una pieza que incumple el manual, G11 se pone ROJA (y nombra la pieza);
  · sin piezas que evaluar, G11 no se pone verde: verde por vacío no es verde;
  · con las piezas de verdad, el número que publica es el que cuenta `manual_gate`, no otro.
"""
import pathlib
import sys
import unittest
from unittest import mock

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import manual_gate as mg  # noqa: E402
import vara  # noqa: E402

PIEZA = "03-Los-estrenos-que-si-firman-es-dominicano-MAESTRO-2026-11-29.md"


def _correr() -> vara.Compuerta:
    informe = vara.InformeVara()
    vara.g11_manual_v3(informe)
    return informe.compuertas[-1]


class G11NoEsUnAdorno(unittest.TestCase):
    def test_una_pieza_roja_pone_la_compuerta_en_rojo(self):
        roja = mg.ResultadoPieza(ruta="Arena-Reimagined/01-PUBLICACIONES/es-dominicano/x.md", rojo=True)
        verde = mg.ResultadoPieza(ruta="Arena-Reimagined/01-PUBLICACIONES/es-dominicano/y.md", verde=True)
        with mock.patch.object(mg, "_evaluar_carpeta", return_value=[roja, verde]):
            c = _correr()
        self.assertFalse(c.pasa)
        self.assertEqual(len(c.fallos), 1)
        self.assertIn("x.md", c.fallos[0])
        self.assertIn("ROJO 1", c.detalle)
        self.assertEqual(c.vigilados, 2)

    def test_sin_piezas_no_se_pone_verde(self):
        with mock.patch.object(mg, "_evaluar_carpeta", return_value=[]):
            c = _correr()
        self.assertFalse(c.pasa)
        self.assertIn("verde por vacío", c.fallos[0])

    def test_ventana_es_aviso_y_no_fallo(self):
        ventana = mg.ResultadoPieza(ruta="a.md", ventana=True)
        with mock.patch.object(mg, "_evaluar_carpeta", return_value=[ventana]):
            c = _correr()
        self.assertTrue(c.pasa)
        self.assertIn("VENTANA 1", c.detalle)

    def test_la_cifra_que_publica_es_la_que_cuenta_el_manual(self):
        if not (RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES").exists():
            self.skipTest("este clon no trae las piezas vivas")
        c = _correr()
        resultados = mg._evaluar_carpeta(mg.PUBLICACIONES, mg._cargar_bandas())
        verdes = sum(1 for r in resultados if r.verde)
        rojos = sum(1 for r in resultados if r.rojo)
        self.assertIn(f"{len(resultados)} textos vivos", c.detalle)
        self.assertIn(f"VERDE {verdes}", c.detalle)
        self.assertIn(f"ROJO {rojos}", c.detalle)
        self.assertEqual(c.pasa, rojos == 0)

    def test_una_pieza_de_verdad_sin_firma_se_caza(self):
        """La mutación que importa: quitarle la firma a la pieza 03 la pone roja."""
        fuente = mg.PUBLICACIONES / "es-dominicano" / PIEZA
        if not fuente.exists():
            self.skipTest("este clon no trae las piezas vivas")
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            (d / "es-dominicano").mkdir()
            texto = fuente.read_text(encoding="utf-8")
            (d / "es-dominicano" / PIEZA).write_text(
                texto.replace("💓", "").replace("La Bandita informa", ""), encoding="utf-8")
            viejo_raiz, viejo_pub = mg.RAIZ, mg.PUBLICACIONES
            mg.RAIZ, mg.PUBLICACIONES = d, d
            try:
                c = _correr()
            finally:
                mg.RAIZ, mg.PUBLICACIONES = viejo_raiz, viejo_pub
        self.assertFalse(c.pasa, "sin firma tiene que ser ROJO")
        self.assertIn(PIEZA, c.fallos[0])


if __name__ == "__main__":
    unittest.main()
