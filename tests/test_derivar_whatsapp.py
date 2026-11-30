#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Los tres defectos que el generador tenía y no medía nadie.

Salieron al derivar la primera pieza escrita después del retiro (2026-11-29). El generador
llevaba desde octubre sin producir un derivado de WhatsApp y sus errores no cerraban ninguna
compuerta: G22 medía Facebook, Instagram, X y Discord, pero no WhatsApp.
"""
import pathlib
import sys
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
sys.path.insert(0, str(RAIZ / "tools"))
import derivar_plataformas as dp  # noqa: E402
import vara_idiomas  # noqa: E402

MAESTRO = """# Un título de prueba que ocupa poco

Primer párrafo con **negrita** y una lista:

- uno
- dos

## Un subtítulo

Segundo párrafo. Lorem ipsum dolor sit amet, consectetur adipiscing elit.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
"""


class WhatsApp(unittest.TestCase):
    def test_los_mensajes_no_pasan_del_tope_de_la_casa(self):
        # La pieza 02 salía en un solo bloque de 8.604 caracteres. El tope de casa es 4.000 y el
        # corte de WhatsApp se come la firma: partir a tiempo no es estética.
        largo = MAESTRO + ("Relleno de prueba. " * 900)
        trozos = dp.partir_whatsapp(largo, dp.FIRMA).split("\n\n⸻\n\n")
        self.assertGreater(len(trozos), 1)
        for t in trozos:
            self.assertLessEqual(len(t), 4000, f"mensaje de {len(t)}")

    def test_la_firma_viaja_en_cada_mensaje(self):
        largo = MAESTRO + ("Relleno de prueba. " * 900)
        for t in dp.partir_whatsapp(largo, dp.FIRMA).split("\n\n⸻\n\n"):
            self.assertIn("💓", t)

    def test_salen_numerados(self):
        largo = MAESTRO + ("Relleno. " * 900)
        trozos = dp.partir_whatsapp(largo, dp.FIRMA).split("\n\n⸻\n\n")
        for i, t in enumerate(trozos, 1):
            self.assertTrue(t.startswith(f"*{i}/{len(trozos)}*"), t[:30])

    def test_no_queda_markdown_que_whatsapp_no_dibuja(self):
        t = dp.partir_whatsapp(MAESTRO, dp.FIRMA)
        self.assertNotIn("**", t, "WhatsApp no dibuja doble asterisco")
        self.assertNotIn("## ", t, "WhatsApp no dibuja encabezados")
        self.assertIn("*negrita*", t, "la negrita se convierte, no se pierde")

    def test_el_titulo_no_se_repite(self):
        # El título se quita del cuerpo porque el envío lo lleva en su cabecera (`docs/envios/`):
        # dejarlo dentro lo hacía salir dos veces en el primer mensaje.
        t = dp.partir_whatsapp(MAESTRO, dp.FIRMA)
        self.assertEqual(t.count("Un título de prueba que ocupa poco"), 0)

    def test_un_parrafo_gigante_sin_saltos_se_parte_igual(self):
        # Es el caso que rompía: `b` de 17.000 caracteres sin salto doble dentro. Antes se metía
        # entero en un mensaje porque solo se troceaba cuando no cabía en uno vacío.
        t = dp.partir_whatsapp("# t\n\n" + ("palabra " * 3000), dp.FIRMA)
        for trozo in t.split("\n\n⸻\n\n"):
            self.assertLessEqual(len(trozo), 4000)


class Compuerta(unittest.TestCase):
    def test_g22_cierra_con_un_whatsapp_sin_partir(self):
        with __import__("tempfile").TemporaryDirectory() as d:
            canal = pathlib.Path(d) / "es-dominicano"
            canal.mkdir()
            base = "02-Diez-"
            (canal / f"{base}-MAESTRO-2026-11-29.md").write_text(MAESTRO, encoding="utf-8")
            for p in ("Facebook", "Instagram", "Telegram"):
                (canal / f"{base}-{p}-2026-11-29.md").write_text(MAESTRO, encoding="utf-8")
            (canal / f"{base}-WhatsApp-2026-11-29.md").write_text("x" * 8000, encoding="utf-8")
            orig = vara_idiomas.RAIZ
            vara_idiomas.RAIZ = pathlib.Path(d)
            try:
                from subprocess import run
                r = run([sys.executable, str(RAIZ / "tools" / "vara_idiomas.py"), d],
                        capture_output=True, text=True)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn("WhatsApp sin partir", r.stdout)
            finally:
                vara_idiomas.RAIZ = orig


if __name__ == "__main__":
    unittest.main(verbosity=2)
