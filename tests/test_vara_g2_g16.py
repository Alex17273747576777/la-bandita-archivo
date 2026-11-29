"""Pruebas de G2 (frescura) y G16 (fecha respaldada) de `tools/vara.py`.

Cada prueba de aquí corresponde a un fallo real que estaba en el árbol el 2026-11-29:

* G2 contaba solo las fichas con bloque `frescura` y se pronunciaba con el 4 % del registro.
* G2 escribía la edad máxima y la mediana a mano en el texto del informe.
* G16 contaba como «fecha falsa» lo que en realidad era «objeto que dejó de existir» (404).

Las pruebas se apoyan en un registro de mentira, no en el de verdad: si mañana el registro
cambia de tamaño, estas pruebas siguen diciendo lo mismo.
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import vara  # noqa: E402


def _ficha(rid: str, **frescura) -> dict:
    return {"id": rid, "frescura": frescura} if frescura else {"id": rid}


class TestG2Frescura(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.registro = Path(self._tmp.name)
        self._original = vara.REGISTRO
        vara.REGISTRO = self.registro

    def tearDown(self) -> None:
        vara.REGISTRO = self._original
        self._tmp.cleanup()

    def _escribir(self, fichas: list[dict]) -> None:
        for d in fichas:
            (self.registro / f"{d['id']}.json").write_text(json.dumps(d), encoding="utf-8")

    def _g2(self) -> vara.Compuerta:
        informe = vara.InformeVara()
        vara.g2_frescura(informe)
        self.assertEqual(len(informe.compuertas), 1)
        return informe.compuertas[0]

    def test_ficha_sin_bloque_frescura_cuenta_como_desconocido(self) -> None:
        """El fallo original: 6 568 fichas sin veredicto no entraban en ningún contador."""
        self._escribir([_ficha("a", estado="vigente", dias=1), _ficha("b")])
        g2 = self._g2()
        self.assertIn("desconocido 1", g2.detalle)
        self.assertIn("total 2", g2.detalle)
        self.assertTrue(g2.pasa, "una ficha sin veredicto se declara, no tumba la compuerta")

    def test_las_seis_categorias_suman_el_total(self) -> None:
        self._escribir(
            [
                _ficha("a", estado="vigente", dias=1),
                _ficha("b", estado="por_vencer", dias=40),
                _ficha("c", estado="vencida", dias=400),
                _ficha("d", estado="sin_respaldo"),
                _ficha("e", estado="sin_objeto"),
                _ficha("f"),
            ]
        )
        g2 = self._g2()
        for palabra, cuantos in [
            ("vigentes", 1),
            ("por_vencer", 1),
            ("vencidas", 1),
            ("sin_respaldo", 1),
            ("sin_objeto", 1),
            ("desconocido", 1),
        ]:
            self.assertIn(f"{palabra} {cuantos}", g2.detalle)
        self.assertIn("total 6", g2.detalle)
        self.assertNotIn("INCOHERENTE", g2.detalle)

    def test_una_vencida_tumba_la_compuerta(self) -> None:
        self._escribir([_ficha("a", estado="vencida", dias=400)])
        g2 = self._g2()
        self.assertFalse(g2.pasa)
        self.assertIn("vencidas 1", g2.detalle)

    def test_edad_y_mediana_se_calculan(self) -> None:
        """Antes el informe decía «edad máxima 4 d · mediana 4 d» pasara lo que pasara."""
        self._escribir(
            [
                _ficha("a", estado="vigente", dias=2),
                _ficha("b", estado="vigente", dias=8),
                _ficha("c", estado="vigente", dias=26),
            ]
        )
        g2 = self._g2()
        self.assertIn("edad máx 26 d", g2.detalle)
        self.assertIn("mediana 8 d", g2.detalle)
        self.assertIn("n=3", g2.detalle)

    def test_mediana_par_promedia_los_dos_centrales(self) -> None:
        self._escribir(
            [
                _ficha("a", estado="vigente", dias=2),
                _ficha("b", estado="vigente", dias=4),
                _ficha("c", estado="vigente", dias=10),
                _ficha("d", estado="vigente", dias=20),
            ]
        )
        self.assertIn("mediana 7 d", self._g2().detalle)

    def test_sin_dias_se_dice_sin_datos_y_no_se_inventa_una_cifra(self) -> None:
        self._escribir([_ficha("a", estado="vigente"), _ficha("b", estado="sin_objeto")])
        g2 = self._g2()
        self.assertIn("sin datos", g2.detalle)
        self.assertNotIn("edad máx", g2.detalle)

    def test_un_estado_fuera_del_esquema_no_se_traga(self) -> None:
        self._escribir([_ficha("a", estado="inventado", dias=3)])
        g2 = self._g2()
        self.assertIn("desconocido 1", g2.detalle)

    def test_un_json_roto_cuenta_como_desconocido(self) -> None:
        (self.registro / "roto.json").write_text("{no es json", encoding="utf-8")
        g2 = self._g2()
        self.assertIn("desconocido 1", g2.detalle)
        self.assertIn("total 1", g2.detalle)

    def test_los_ficheros_de_guion_bajo_no_cuentan(self) -> None:
        self._escribir([_ficha("a", estado="vigente", dias=1)])
        (self.registro / "_vencimientos.json").write_text("{}", encoding="utf-8")
        self.assertIn("total 1", self._g2().detalle)


class TestG16FechaRespaldada(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.registro = Path(self._tmp.name)
        self._original = vara.REGISTRO
        vara.REGISTRO = self.registro

    def tearDown(self) -> None:
        vara.REGISTRO = self._original
        self._tmp.cleanup()

    def _escribir(self, fichas: list[dict]) -> None:
        for d in fichas:
            (self.registro / f"{d['id']}.json").write_text(json.dumps(d), encoding="utf-8")

    def _g16(self) -> vara.Compuerta:
        informe = vara.InformeVara()
        vara.g16_fecha_respaldo(informe)
        return informe.compuertas[0]

    def test_fecha_desmentida_por_la_evidencia_falla(self) -> None:
        self._escribir(
            [_ficha("a", estado="vigente", fecha_declarada_valida=False)]
        )
        g16 = self._g16()
        self.assertFalse(g16.pasa)
        self.assertIn("sin respaldo 1", g16.detalle)
        self.assertEqual(len(g16.fallos), 1)

    def test_objeto_inexistente_no_es_fecha_falsa(self) -> None:
        """Las 73 del 2026-11-29: 404, evidencia anterior, y G16 las llamaba falsas."""
        self._escribir(
            [
                _ficha("a", estado="sin_objeto", fecha_declarada_valida=None),
                _ficha("b", estado="sin_objeto", fecha_declarada_valida=None),
            ]
        )
        g16 = self._g16()
        self.assertTrue(g16.pasa, "no se puede medir lo que dejó de existir; no es un delito")
        self.assertIn("sin respaldo 0", g16.detalle)
        self.assertIn("no medibles 2", g16.detalle)
        self.assertEqual(g16.fallos, [])

    def test_una_falsa_de_verdad_no_se_esconde_entre_las_no_medibles(self) -> None:
        self._escribir(
            [
                _ficha("a", estado="vigente", fecha_declarada_valida=False),
                _ficha("b", estado="sin_objeto", fecha_declarada_valida=None),
            ]
        )
        g16 = self._g16()
        self.assertFalse(g16.pasa)
        self.assertIn("sin respaldo 1", g16.detalle)
        self.assertIn("no medibles 1", g16.detalle)

    def test_sin_el_campo_se_asume_lo_bueno(self) -> None:
        """Compatibilidad con fichas anteriores al campo: no se las acusa sin prueba."""
        self._escribir([_ficha("a", estado="vigente")])
        g16 = self._g16()
        self.assertTrue(g16.pasa)
        self.assertIn("sin respaldo 0", g16.detalle)


if __name__ == "__main__":
    unittest.main()


class TestElInformeNoPuedeMentir(unittest.TestCase):
    """El fallo más grave del árbol el 2026-11-29, y el último que se arregló.

    `make verificar` salía con código 0 e imprimía `fallos: NINGUNO` mientras la línea de
    arriba decía `✗ G2`. Una puerta puede cerrarse sin añadir un fallo a la lista (G2 cerraba
    por «hay fichas vencidas» sin nombrar ninguna). El resultado: la herramienta que existe
    para no creerse nada se creía a sí misma.
    """

    def test_una_puerta_cerrada_sin_fallos_nombrados_hace_fallar_la_salida(self) -> None:
        informe = vara.InformeVara()
        informe.compuertas.append(
            vara.Compuerta("G2", "frescura", "puerta", False, "vencidas 270", [])
        )
        self.assertEqual(informe.total_fallos, 0)
        self.assertFalse(informe.todas_pasan)

    def test_main_cuenta_las_puertas_cerradas(self) -> None:
        import contextlib
        import io
        from unittest import mock

        def puerta_falsa(informe: vara.InformeVara) -> None:
            informe.compuertas.append(
                vara.Compuerta("G2", "frescura", "puerta", False, "vencidas 270", [])
            )

        salida = io.StringIO()
        with mock.patch.object(vara, "TODAS", [("G2 frescura", puerta_falsa)]):
            with contextlib.redirect_stdout(salida):
                codigo = vara.main()
        self.assertEqual(codigo, 1, "una puerta en rojo no puede salir con 0")
        self.assertIn("1 puerta(s) en rojo sin detallar", salida.getvalue())
        self.assertIn("G2 frescura", salida.getvalue())

    def test_main_en_verde_sale_con_cero(self) -> None:
        import contextlib
        import io
        from unittest import mock

        def puerta_buena(informe: vara.InformeVara) -> None:
            informe.compuertas.append(
                vara.Compuerta("G1", "esquema", "puerta", True, "todo bien", [])
            )

        salida = io.StringIO()
        with mock.patch.object(vara, "TODAS", [("G1 esquema", puerta_buena)]):
            with contextlib.redirect_stdout(salida):
                codigo = vara.main()
        self.assertEqual(codigo, 0)
        self.assertIn("fallos: NINGUNO", salida.getvalue())
