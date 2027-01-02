#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""site/piezas/: la página de una pieza tiene que llevar la pieza dentro.

Hasta el 2026-12-01 la página individual de cada pieza era una tarjeta de cuatro líneas —título,
canal, caracteres y hash— con un enlace al `.md`, y además abría dos `<body>` en el mismo documento.
En la web pública eso significa que quien entra a leer no puede leer: tiene que descargarse el
fichero. Un archivo que archiva publica lo que archiva.

Estas pruebas fijan lo contrario, sobre el generador y sobre lo generado.
"""
import pathlib
import sys
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import sitio  # noqa: E402


class Conversor(unittest.TestCase):
    def test_titulos_parrafos_y_listas(self):
        html = sitio.markdown_ligero("# Título\n\nUn párrafo.\n\n## Sección\n\n- uno\n- dos\n")
        self.assertIn("Un párrafo.", html)
        self.assertIn("<h3>Sección</h3>", html)   # h1 es el del documento, # baja a h2… y ## a h3
        self.assertEqual(html.count("<li>"), 2)

    def test_tablas_y_citas(self):
        html = sitio.markdown_ligero("| a | b |\n|---|---|\n| 1 | 2 |\n\n> una cita\n")
        self.assertIn("<table>", html)
        self.assertIn("<td>1</td>", html)
        self.assertIn("<blockquote>una cita</blockquote>", html)

    def test_la_fila_de_guiones_no_se_publica(self):
        html = sitio.markdown_ligero("| a | b |\n|---|---|\n| 1 | 2 |\n")
        self.assertNotIn("<td>---", html)

    def test_html_del_documento_se_escapa(self):
        html = sitio.markdown_ligero("Un <script>alert(1)</script> cualquiera.\n")
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_negritas_cursivas_y_codigo(self):
        html = sitio.markdown_ligero("**fuerte** y *suave* y `code`\n")
        for trozo in ("<strong>fuerte</strong>", "<em>suave</em>", "<code>code</code>"):
            self.assertIn(trozo, html)


class PaginaDeLaPieza(unittest.TestCase):
    def test_la_pagina_generada_lleva_la_pieza_entera(self):
        PUBLICACIONES = RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES"
        if not PUBLICACIONES.exists():
            self.skipTest("este clon no trae las piezas vivas")
        pieza = next((PUBLICACIONES / "es-dominicano").glob("03-*MAESTRO-*.md"), None)
        if pieza is None:
            self.skipTest("no está la pieza 03")
        sitio.PIEZAS_DIR.mkdir(parents=True, exist_ok=True)
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            viejo = sitio.PIEZAS_DIR
            sitio.PIEZAS_DIR = pathlib.Path(d)
            try:
                sitio.generar_fichas([{
                    "canal": "es-dominicano", "archivo": pieza.name,
                    "titulo": pieza.stem, "fecha": "2026-11-29",
                    "caracteres": len(pieza.read_text(encoding="utf-8")),
                    "hash": "000000000000",
                }])
            finally:
                sitio.PIEZAS_DIR = viejo
            html = (pathlib.Path(d) / f"{pieza.stem}.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("<body>"), 1, "dos <body> en el mismo documento no es HTML")
        self.assertGreater(len(html), 15000, "la página de una pieza de 17.974 car. no puede pesar 2 KB")
        self.assertIn('<main class="pieza">', html)
        # Las tres primeras secciones de la 03 aparecen dentro de la página.
        for letrero in ("En una página", "Los treinta"):
            if letrero in pieza.read_text(encoding="utf-8"):
                self.assertIn(letrero, html)
        self.assertNotIn("Ver pieza original (Markdown)", html)


if __name__ == "__main__":
    unittest.main()
