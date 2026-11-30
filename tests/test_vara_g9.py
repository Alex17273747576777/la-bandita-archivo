#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G9 · envíos congelados: la compuerta que decía «fallos: 0» sin mirar.

Hasta el 2026-11-30 `g9_envios` contaba archivos `.md` y escribía el cero a mano: la variable
`fallos` se inicializaba en 0 y no se tocaba nunca. Contaba lo que había, no si servía. Estas
pruebas fijan lo que ahora mide: firma en cada mensaje, tope de WhatsApp, maestro citado y huella
del maestro comparada con la de hoy.
"""
import hashlib
import pathlib
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import vara  # noqa: E402

FIRMA = "*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*"


class Envios(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = pathlib.Path(self.tmp.name)
        self.docs = self.raiz / "docs"
        self.pub = self.raiz / "Arena-Reimagined" / "01-PUBLICACIONES"
        (self.pub / "es-dominicano").mkdir(parents=True)
        (self.docs / "envios" / "07-2026-12-01").mkdir(parents=True)
        self.envio = self.docs / "envios" / "07-2026-12-01"
        self._orig = (vara.RAIZ, vara.DOCS, vara.PUBLICACIONES)
        vara.RAIZ, vara.DOCS, vara.PUBLICACIONES = self.raiz, self.docs, self.pub
        self.maestro = self.pub / "es-dominicano" / "07-un-tema-es-dominicano-MAESTRO-2026-12-01.md"
        self.maestro.write_text("# titular\n\n" + FIRMA + "\n", encoding="utf-8")

    def tearDown(self):
        vara.RAIZ, vara.DOCS, vara.PUBLICACIONES = self._orig
        self.tmp.cleanup()

    def leeme(self, texto):
        (self.envio / "LEEME.md").write_text(texto, encoding="utf-8")

    def mide(self):
        informe = vara.InformeVara()
        vara.g9_envios(informe)
        g = informe.compuertas[-1]
        self.assertEqual(g.codigo, "G9")
        return g

    def test_un_envio_entero_pasa(self):
        (self.envio / "07-Facebook.md").write_text("texto\n\n" + FIRMA + "\n", encoding="utf-8")
        h = hashlib.sha256(self.maestro.read_bytes()).hexdigest()
        self.leeme(f"- Pieza: `{self.maestro.name}` · sha256 `{h[:16]}…`\n")
        g = self.mide()
        self.assertTrue(g.pasa, g.fallos)
        self.assertIn("1 envíos congelados", g.detalle)
        self.assertIn("1 huellas de maestro verificadas", g.detalle)

    def test_un_mensaje_sin_firma_cierra_la_puerta(self):
        (self.envio / "07-Facebook.md").write_text("texto sin firma\n", encoding="utf-8")
        g = self.mide()
        self.assertFalse(g.pasa)
        self.assertIn("sin la firma", g.fallos[0])

    def test_un_whatsapp_que_pasa_del_tope_cierra_la_puerta(self):
        (self.envio / "07-WhatsApp.md").write_text("x" * 4200 + "\n" + FIRMA, encoding="utf-8")
        g = self.mide()
        self.assertFalse(g.pasa)
        self.assertIn("tope de WhatsApp", g.fallos[0])

    def test_un_whatsapp_partido_en_trozos_cortos_pasa(self):
        trozo = "y" * 1500 + "\n" + FIRMA
        (self.envio / "07-WhatsApp.md").write_text(("\n\n⸻\n\n").join([trozo] * 3), encoding="utf-8")
        self.assertTrue(self.mide().pasa)

    def test_un_leeme_que_cita_un_maestro_ausente_cierra_la_puerta(self):
        (self.envio / "07-Facebook.md").write_text(FIRMA, encoding="utf-8")
        self.leeme("- Pieza: `07-no-existe-MAESTRO-2026-12-01.md`\n")
        g = self.mide()
        self.assertFalse(g.pasa)
        self.assertIn("no está en el árbol", g.fallos[0])

    def test_un_maestro_que_cambio_despues_de_congelar_cierra_la_puerta(self):
        (self.envio / "07-Facebook.md").write_text(FIRMA, encoding="utf-8")
        self.leeme(f"- Pieza: `{self.maestro.name}` · sha256 `0000000000000000…`\n")
        g = self.mide()
        self.assertFalse(g.pasa)
        self.assertIn("cambió después de congelar", g.fallos[0])

    def test_las_instrucciones_del_envio_no_se_publican_y_no_se_les_pide_firma(self):
        (self.envio / "07-Facebook.md").write_text(FIRMA, encoding="utf-8")
        (self.envio / "COMO-SE-MANDA-07.md").write_text("pasos para quien publica\n", encoding="utf-8")
        (self.envio / "LEEME.md").write_text("esto es un sobre, no una carta\n", encoding="utf-8")
        self.assertTrue(self.mide().pasa)

    def test_un_envio_vacio_cierra_la_puerta(self):
        g = self.mide()
        self.assertFalse(g.pasa, "un envío congelado sin mensajes no es un envío")
        self.assertIn("sin un solo mensaje", g.fallos[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
