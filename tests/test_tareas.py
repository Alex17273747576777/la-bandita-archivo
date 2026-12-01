#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El tablero de tareas: las tres cosas que se rompieron de verdad el 30-nov.

1. `tareas.py` solo miraba dos carpetas por red (`Facebook-dominicano-ES`,
   `WhatsApp-dominicano-ES`) retiradas el 15-nov, así que no veía ninguna de las 10 piezas vivas
   y su guarda de vaciado se disparaba en cada `make libro`.
2. La CI se puso roja en el paso «Tablero íntegro» con «hay piezas vivas pero ninguna declara
   tareas #task», un fallo de contenido que no lo era: eran 10 piezas nuevas que todavía no
   declaran tareas, y un tablero histórico del 3-nov cuyas 28 piezas se retiraron.
3. El tablero publicado decía «90 tareas abiertas en 28 piezas vivas» y ninguna de esas piezas
   estaba en el árbol: ahora declara su fecha y no se vacía.

Lo que NO se prueba aquí: que las 90 tareas sigan siendo las correctas. Eso es leer el tablero.
"""
import json
import pathlib
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import tareas  # noqa: E402


class Canales(unittest.TestCase):
    def test_los_canales_de_hoy_son_los_del_arbol(self):
        publicaciones = RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES"
        if not publicaciones.exists():
            self.skipTest("este clon no trae las piezas vivas")
        arbol = tareas.canales_del_arbol()
        for carpeta in publicaciones.iterdir():
            if carpeta.is_dir():
                self.assertIn(carpeta.name, arbol, f"{carpeta.name} está en el árbol y la herramienta no la ve")
        # las viejas se conservan por si vuelven, pero ya no son las que se cosechan
        for viejo in tareas._LEGADO:
            self.assertNotIn(viejo, tareas.CANALES)

    def test_ve_las_piezas_vivas(self):
        if not (RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES").exists():
            self.skipTest("este clon no trae las piezas vivas")
        self.assertGreaterEqual(len(tareas.piezas()), 10)


class Origen(unittest.TestCase):
    def test_el_tablero_declara_de_donde_sale(self):
        origen = tareas.leer_origen()
        self.assertTrue(origen, "falta docs/TAREAS-ORIGEN.json")
        for clave in ("generado_en", "piezas", "tareas", "canales"):
            self.assertIn(clave, origen)
        self.assertEqual(origen["tareas"], tareas.tareas_publicadas())

    def test_sin_task_en_piezas_nuevas_se_declara_y_no_se_inventa_un_fallo(self):
        """Dos casos, y hay que poder distinguirlos.

        Mientras el tablero publicado tenía sus 28 piezas retiradas y ninguna viva declaraba `#task`,
        el silencio de las piezas era correcto y se declaraba con un aviso (era el caso del 29-nov).
        Desde el 1-dic la 03 sí declara tareas: si de golpe ninguna declara, es que se borraron o que
        cambió el formato, y entonces SÍ es un fallo. La prueba fija las dos ramas; antes fijaba solo
        la primera y se quedó mintiendo el día que el archivo cambió.
        """
        original = tareas.leer_origen
        origen = original()
        try:
            tareas.leer_origen = lambda: {**origen, "piezas_vivas_con_tareas": [], "piezas_retiradas": True}
            fallos, avisos = tareas.revisar([], hay_piezas=True)
            self.assertEqual(fallos, [], "con el tablero histórico y sin piezas que declaren, no es fallo")
            self.assertTrue(any("no declaran tareas" in a for a in avisos))
            tareas.leer_origen = lambda: {**origen, "piezas_vivas_con_tareas": ["03-…"]}
            fallos, _ = tareas.revisar([], hay_piezas=True)
            self.assertEqual(len(fallos), 1, "si ya había piezas declarando, el silencio total es un fallo")
            self.assertIn("cambió el formato", fallos[0])
        finally:
            tareas.leer_origen = original

    def test_sin_piezas_y_sin_origen_si_es_un_fallo(self):
        # el caso que la guarda protege: no hay piezas y no hay nada que declare el tablero
        with tempfile.TemporaryDirectory() as d:
            origen, salida = tareas.ORIGEN, tareas.SALIDA
            tareas.ORIGEN = pathlib.Path(d) / "no-existe.json"
            try:
                fallos, _ = tareas.revisar([], hay_piezas=True)
            finally:
                tareas.ORIGEN = origen
                tareas.SALIDA = salida
        self.assertEqual(len(fallos), 1)
        self.assertIn("cambió el formato", fallos[0])

    def test_la_cabecera_se_lee_en_las_dos_formas(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "TAREAS.md"
            salida = tareas.SALIDA
            tareas.SALIDA = p
            try:
                p.write_text("**TL;DR —** 90 tareas abiertas en 28 piezas vivas, numeradas", encoding="utf-8")
                self.assertEqual(tareas.piezas_declaradas_por_el_tablero(), 28)
                p.write_text("**TL;DR —** 90 tareas abiertas, numeradas dentro de cada pieza", encoding="utf-8")
                self.assertEqual(tareas.piezas_declaradas_por_el_tablero(), 0)
            finally:
                tareas.SALIDA = salida


class GuardaDeVaciado(unittest.TestCase):
    def test_no_vacia_el_tablero_cuando_no_hay_materia_prima(self):
        with tempfile.TemporaryDirectory() as d:
            salida = tareas.SALIDA
            tareas.SALIDA = pathlib.Path(d) / "TAREAS.md"
            tareas.SALIDA.write_text("| 001 | una tarea | WhatsApp · 05 | 2026-11-03 |\n", encoding="utf-8")
            try:
                with self.assertRaises(SystemExit) as c:
                    tareas.escribir([], [], [])
                self.assertIn("Vaciarlo no es cosechar", str(c.exception))
                self.assertIn("una tarea", tareas.SALIDA.read_text(encoding="utf-8"))
            finally:
                tareas.SALIDA = salida


if __name__ == "__main__":
    unittest.main()
