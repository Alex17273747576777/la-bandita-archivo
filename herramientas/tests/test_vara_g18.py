#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G18 · citas de la ley: la compuerta que faltaba cuando se retiraron las piezas.

El hueco, medido el 2026-11-29: G17 solo miraba las piezas, y desde el 15-nov no hay piezas, así
que informaba «0 rutas citadas · 0 rotas» en verde mientras cuatro documentos de la ley mandaban a
una carpeta borrada hacía catorce días. Nada cerraba por eso.

Estas pruebas no construyen un árbol falso: apuntan el módulo real a una carpeta temporal y
comprueban que G18 se cierra cuando una cita muere y se abre cuando la cita es historia.
"""
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import vara  # noqa: E402


class CitasDeLaLey(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        for d in ("docs", "registry", "tools", "PROCESOS", "CIMIENTOS", "REGLAS"):
            (self.raiz / d).mkdir(parents=True, exist_ok=True)
        (self.raiz / "registry" / "una.json").write_text("{}", encoding="utf-8")
        for ley in ("CORAZON-LA-BANDITA.md", "README.md", "ARQUITECTURA.md",
                    "MANIFIESTO-ARQUITECTURA.md", "MAPA-DEL-ARCHIVO.md",
                    "REGLAS/INDICE-DE-REGLAS.md", "docs/REGLAS-DE-PUBLICACION-Y-ARCHIVO.md"):
            (self.raiz / ley).write_text("# ley\n", encoding="utf-8")
        # Hay que mover también REGISTRO: es una constante calculada al importar, y si se queda
        # apuntando al registro real la prueba de cifras compara contra 6.838 y pasa sin medir nada
        # (me pasó: en solitario daba verde y en la suite rojo).
        self._originales = (vara.RAIZ, vara.REGISTRO, vara.DOCS, vara.PUBLICACIONES)
        vara.RAIZ = self.raiz
        vara.REGISTRO = self.raiz / "registry"
        vara.DOCS = self.raiz / "docs"
        vara.PUBLICACIONES = self.raiz / "Arena-Reimagined" / "01-PUBLICACIONES"

    def tearDown(self):
        vara.RAIZ, vara.REGISTRO, vara.DOCS, vara.PUBLICACIONES = self._originales
        self.tmp.cleanup()

    def ley(self, nombre, texto):
        (self.raiz / nombre).write_text(texto, encoding="utf-8")

    def mide(self):
        informe = vara.InformeVara()
        vara.g18_citas_de_la_ley(informe)
        g = informe.compuertas[-1]
        self.assertEqual(g.codigo, "G18")
        return g

    # ── El hueco que destapó el corte de EverythingMoe (2026-11-29) ────────────────────────────
    # `docs/CORTE-EMO-2026-11-27.md` cerraba con una tabla «Archivos de este corte» que nombraba
    # `medidos-36-2026-11-27.json`, `cruce.json`, `medir_cruce.py` y `parsear.py`. Ninguno de los
    # cuatro estaba en el árbol. G18 no los veía porque solo medía citas con prefijo de carpeta.
    def test_un_nombre_de_archivo_prometido_y_ausente_cierra_la_puerta(self):
        self.ley("docs/CORTE.md",
                 "## 6 · Archivos de este corte\n\n"
                 "| Archivo | Qué es |\n| :--- | :--- |\n"
                 "| `medidos-36.json` | Los 34 medidos, campo a campo. |\n")
        g = self.mide()
        self.assertFalse(g.pasa, "prometer un archivo que no existe es una cita muerta, con ruta o sin ella")
        self.assertIn("medidos-36.json", g.fallos[0])

    def test_un_nombre_de_archivo_que_si_existe_pasa(self):
        (self.raiz / "docs" / "medidos-36.json").write_text("{}", encoding="utf-8")
        self.ley("docs/CORTE.md",
                 "| Archivo | Qué es |\n| :--- | :--- |\n"
                 "| `medidos-36.json` | Los 34 medidos. |\n")
        self.assertTrue(self.mide().pasa)

    def test_un_nombre_que_el_arbol_no_tiene_en_la_raiz_pero_si_en_una_carpeta_pasa(self):
        (self.raiz / "registry" / "cruce.json").write_text("{}", encoding="utf-8")
        self.ley("docs/CORTE.md", "| Archivo | Qué es |\n| :--- | :--- |\n| `cruce.json` | El cruce. |\n")
        self.assertTrue(self.mide().pasa)

    def test_una_cita_que_se_declara_retirada_es_prueba_y_no_se_cobra(self):
        self.ley("docs/CORTE.md",
                 "La tabla nombraba `fantasma-2026.json`, que ya no existe en el árbol.\n")
        self.assertTrue(self.mide().pasa)

    def test_una_tabla_antes_ahora_es_un_mapa_de_mudanza_y_no_un_inventario(self):
        (self.raiz / "docs" / "nuevo.md").write_text("# nuevo\n", encoding="utf-8")
        self.ley("docs/MUDANZA.md",
                 "| Antes | Ahora |\n| :--- | :--- |\n| `viejo-doc.md` | `nuevo.md` |\n")
        self.assertTrue(self.mide().pasa)

    # ── Citas que se mudaron de carpeta (no son erratas, son mudanzas) ─────────────────────────
    def test_una_cita_colgada_de_otra_carpeta_pasa(self):
        # Caso real: la ley cita `datos/apps/` y la carpeta vive en `guia-maestra/datos/apps/`.
        (self.raiz / "guia-maestra" / "datos" / "apps").mkdir(parents=True)
        self.ley("MAPA-DEL-ARCHIVO.md", "Los datos en `datos/apps/`.\n")
        self.assertTrue(self.mide().pasa, "una carpeta que existe con otra base no es una cita muerta")

    def test_una_herramienta_que_cambio_de_nombre_de_carpeta_pasa(self):
        # Caso real: `herramientas/novedad_gate.py` → hoy es `tools/novedad_gate.py`.
        (self.raiz / "tools" / "novedad_gate.py").write_text("", encoding="utf-8")
        self.ley("CORAZON-LA-BANDITA.md", "Lo comprueba `herramientas/novedad_gate.py`.\n")
        self.assertTrue(self.mide().pasa)

    def test_una_ruta_del_sistema_no_se_cobra_a_la_ley(self):
        self.ley("CORAZON-LA-BANDITA.md", "Los tokens viven en `~/.boveda/tokens.env`.\n")
        self.assertTrue(self.mide().pasa, "una ruta de la máquina no es una promesa del árbol")

    def test_la_compuerta_esta_enchufada_en_la_vara(self):
        # La primera mutación que probé fue quitar G18 de TODAS: las siete pruebas seguían en verde
        # porque llamaban a la función a mano. Una compuerta que existe pero no se ejecuta es
        # exactamente el defecto que esta compuerta persigue (G17 en verde sin mirar la ley).
        nombres = [n for n, _ in vara.TODAS]
        self.assertIn("G18 citas de la ley", nombres, "G18 no está en la lista que corre `make verificar`")
        self.assertEqual(len(vara.TODAS), len({n for n, _ in vara.TODAS}), "código de compuerta repetido")

    def test_una_cita_a_una_ruta_borrada_cierra_la_puerta(self):
        self.ley("ARQUITECTURA.md", "El producto vive en `Arena-Reimagined/01-PUBLICACIONES/`.\n")
        g = self.mide()
        self.assertFalse(g.pasa, "una carpeta borrada citada como viva tiene que cerrar G18")
        self.assertIn("01-PUBLICACIONES", g.fallos[0])

    def test_una_cita_fechada_no_es_una_promesa(self):
        self.ley("ARQUITECTURA.md",
                 "La carpeta `Arena-Reimagined/01-PUBLICACIONES/` fue retirada el 2026-11-15.\n")
        self.assertTrue(self.mide().pasa, "una nota de retiro es prueba, no cita muerta")

    def test_la_nota_de_retiro_vale_aunque_la_palabra_caiga_dos_lineas_abajo(self):
        # Caso real de PROCESOS/05-FRONTEND.md: «retirada» está en el renglón siguiente del blockquote.
        self.ley("PROCESOS/05-FRONTEND.md",
                 "> **Nota del 2026-11-27.** El diagrama leía `Arena-Reimagined/01-PUBLICACIONES/`, carpeta\n"
                 "> retirada el 2026-11-15.\n")
        self.assertTrue(self.mide().pasa)

    def test_una_tabla_de_mudanzas_es_historia(self):
        antes = "Arena-Reimagined/_" + "versiones/"     # partido a propósito: `referencias.py` avisa
        self.ley("MAPA-DEL-ARCHIVO.md",                  # de una ruta vieja escrita tal cual en cualquier
                 "| Antes | Ahora | Qué es |\n|---|---|---|\n"   # archivo vivo, y esta prueba es un
                 f"| `{antes}` | `…/_etapas-anteriores/_versiones/` | congelados |\n")  # árbol falso
        self.assertTrue(self.mide().pasa, "la columna «Antes» de una tabla de mudanzas es historia")

    def test_un_patron_no_es_una_ruta(self):
        self.ley("PROCESOS/01-PIEZA.md", "La pieza se lee en `docs/envios/<canal>/`.\n")
        self.assertTrue(self.mide().pasa, "<canal> es convención, no archivo")

    def test_una_cifra_que_el_arbol_no_sostiene_cierra_la_puerta(self):
        self.ley("README.md", "El registro tiene 6.838 fichas del registro medidas.\n")
        g = self.mide()
        self.assertFalse(g.pasa)
        self.assertIn("6.838", g.fallos[0])

    def test_la_cifra_verdadera_pasa(self):
        self.ley("README.md", "El registro tiene 1 fichas del registro.\n")
        self.assertTrue(self.mide().pasa)


class MapaDeCompuertas(unittest.TestCase):
    """Los códigos de la vara tienen que ser coherentes con los de `vara_idiomas.py`.

    Medido el 2026-11-29: `vara.py` corría 17 compuertas llamadas G0…G17 y numeró las nuevas G18,
    G19 y G24. Pero G20–G23 son de `tools/vara_idiomas.py` (bandas, derivados, formato, misión) y no
    están en la vara. Con las tres nuevas, la vara cubrió G0–G19 y G24, y el hueco G20–G23 lo declara
    este mapa. El 1-dic la vara sumó G25 (cotejo de cada pieza contra su medición), fuera del rango de
    vara_idiomas, y este mapa lo recoge: la vara cubre G0–G19, G24 y G25. Sin esta prueba, el próximo
    número libre se elige a ojo y la numeración vuelve a mentir sobre lo que existe.
    """

    def test_el_hueco_20_23_es_de_vara_idiomas_y_esta_declarado(self):
        propios = {int(n.split()[0][1:]) for n, _ in vara.TODAS}
        ajenos = set(range(20, 24))
        self.assertEqual(propios & ajenos, set(), "la vara no puede tener compuertas con código de vara_idiomas")
        self.assertEqual(propios, set(range(0, 20)) | {24, 25}, sorted(propios))
        self.assertFalse(not (RAIZ / "tools" / "vara_idiomas.py").exists(),
                         "vara_idiomas.py tiene que seguir existiendo: es quien mide G20–G23")

    def test_vara_idiomas_sigue_teniendo_las_cuatro_de_su_rango(self):
        fuente = (RAIZ / "tools" / "vara_idiomas.py").read_text(encoding="utf-8")
        for g in ("g20", "g21", "g22", "g23"):
            self.assertIn(f"def {g}(", fuente, f"falta {g} en vara_idiomas.py")


if __name__ == "__main__":
    unittest.main(verbosity=2)
