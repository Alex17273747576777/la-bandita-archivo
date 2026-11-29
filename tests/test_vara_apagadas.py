"""Pruebas de la distinción entre «en verde» y «en verde sin nada que vigilar» (✓ / ∅).

El 2026-11-29 este árbol tenía siete compuertas en ✓ con cero piezas, cero enlaces y cero
canales: G0, G6, G7, G8, G10, G12 y G13. Un verde sin objeto no es un verde, es una puerta
apagada, y el informe las pintaba igual que las que sí vigilan algo. Estas pruebas fijan la
diferencia para que no se vuelva a perder.
"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import vara  # noqa: E402


class TestLaCompuertaSabeSiHaMiradoAlgo(unittest.TestCase):
    def test_verde_con_objetos_es_verde(self) -> None:
        c = vara.Compuerta("GX", "prueba", "puerta", True, "3 cosas", [], vigilados=3)
        self.assertFalse(c.apagada)

    def test_verde_con_cero_objetos_esta_apagada(self) -> None:
        c = vara.Compuerta("GX", "prueba", "puerta", True, "0 cosas", [], vigilados=0)
        self.assertTrue(c.apagada)

    def test_sin_declarar_no_se_juzga(self) -> None:
        c = vara.Compuerta("GX", "prueba", "puerta", True, "no lo sé", [])
        self.assertIsNone(c.vigilados)
        self.assertFalse(c.apagada, "no declarar el recuento no es haber mirado cero")

    def test_roja_nunca_esta_apagada(self) -> None:
        c = vara.Compuerta("GX", "prueba", "puerta", False, "algo va mal", ["fallo"], vigilados=0)
        self.assertFalse(c.apagada)

    def test_el_informe_las_reune(self) -> None:
        informe = vara.InformeVara()
        informe.compuertas.append(vara.Compuerta("G1", "a", "puerta", True, "", [], vigilados=5))
        informe.compuertas.append(vara.Compuerta("G2", "b", "puerta", True, "", [], vigilados=0))
        informe.compuertas.append(vara.Compuerta("G3", "c", "puerta", False, "", ["x"], vigilados=0))
        self.assertEqual([c.codigo for c in informe.apagadas], ["G2"])


class TestElInformeLoDice(unittest.TestCase):
    def _main(self, compuertas: list) -> tuple[int, str]:
        def falsas(informe: vara.InformeVara) -> None:
            informe.compuertas.extend(compuertas)

        from unittest import mock

        salida = io.StringIO()
        with mock.patch.object(vara, "TODAS", [("falsa", falsas)]):
            with contextlib.redirect_stdout(salida):
                codigo = vara.main()
        return codigo, salida.getvalue()

    def test_una_apagada_se_nombra_y_no_tumba_la_salida(self) -> None:
        codigo, texto = self._main(
            [vara.Compuerta("G0", "piezas", "puerta", True, "0 piezas", [], vigilados=0)]
        )
        self.assertEqual(codigo, 0, "una puerta apagada se declara, no bloquea")
        self.assertIn("sin objeto que vigilar", texto)
        self.assertIn("G0 piezas", texto)
        self.assertIn("1 de 1", texto)

    def test_una_apagada_se_pinta_distinto_de_una_que_vigila(self) -> None:
        _, texto = self._main(
            [
                vara.Compuerta("G1", "con", "puerta", True, "2 cosas", [], vigilados=2),
                vara.Compuerta("G2", "sin", "puerta", True, "0 cosas", [], vigilados=0),
            ]
        )
        lineas = [l for l in texto.splitlines() if "G1" in l or "G2" in l]
        self.assertTrue(lineas[0].startswith("✓"), lineas[0])
        self.assertTrue(lineas[1].startswith("∅"), lineas[1])

    def test_si_todas_vigilan_no_hay_linea_de_apagadas(self) -> None:
        _, texto = self._main(
            [vara.Compuerta("G1", "con", "puerta", True, "2 cosas", [], vigilados=2)]
        )
        self.assertNotIn("sin objeto que vigilar", texto)


class TestLasCompuertasRealesDeclaranSuRecuento(unittest.TestCase):
    """Que cada una diga cuántos objetos ha mirado, con un árbol de verdad, vacío y lleno."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.publicaciones = Path(self._tmp.name)
        self._previo = vara.PUBLICACIONES
        vara.PUBLICACIONES = self.publicaciones

    def tearDown(self) -> None:
        vara.PUBLICACIONES = self._previo
        self._tmp.cleanup()

    def _canal(self, nombre: str, archivos: dict[str, str]) -> None:
        canal = self.publicaciones / nombre
        canal.mkdir(parents=True, exist_ok=True)
        for f, contenido in archivos.items():
            (canal / f).write_text(contenido, encoding="utf-8")

    def _correr(self, fn) -> vara.Compuerta:
        informe = vara.InformeVara()
        fn(informe)
        return informe.compuertas[0]

    def test_arbol_vacio_todas_apagadas(self) -> None:
        self.publicaciones.mkdir(exist_ok=True)
        for fn, codigo in [
            (vara.g0_piezas, "G0"),
            (vara.g7_enlaces, "G7"),
            (vara.g12_firma_literal, "G12"),
        ]:
            c = self._correr(fn)
            self.assertEqual(c.vigilados, 0, f"{codigo} debería declarar 0 y no {c.vigilados}")
            self.assertTrue(c.apagada, codigo)

    def test_con_una_pieza_y_un_enlace_ya_vigila(self) -> None:
        self._canal(
            "prueba",
            {
                "2026-11-29-pieza.md": "# Pieza\n\nEscrito el 2026-11-29. Ver https://example.org\n\nLa Bandita informa 💓\n",
            },
        )
        g7 = self._correr(vara.g7_enlaces)
        self.assertEqual(g7.vigilados, 1)
        self.assertFalse(g7.apagada)
        g12 = self._correr(vara.g12_firma_literal)
        self.assertEqual(g12.vigilados, 1)
        g0 = self._correr(vara.g0_piezas)
        self.assertEqual(g0.vigilados, 1)

    def test_un_enlace_binario_cierra_la_puerta_y_cuenta_el_enlace(self) -> None:
        self._canal(
            "prueba",
            {"2026-11-29-pieza.md": "Descarga directa: https://example.org/app.apk\n"},
        )
        g7 = self._correr(vara.g7_enlaces)
        self.assertFalse(g7.pasa)
        self.assertEqual(g7.vigilados, 1, "cuenta el enlace aunque esté mal, porque lo ha mirado")


if __name__ == "__main__":
    unittest.main()
