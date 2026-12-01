#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Los derivados de una pieza: el meme viaja a todas las plataformas, y al cierre.

Dos fallos reales del 2026-12-01, al derivar la pieza 04:

1. `con_meme` pegaba el meme del maestro **en la primera firma**, y en un texto largo —Facebook,
   Telegram— la primera firma está en el primer cuarto: el meme aparecía a mitad de la pieza.
2. El epígrafe de Instagram se recorta a 2.000 caracteres, y el meme del maestro va casi al final:
   se quedaba fuera del recorte y la compuerta M02 lo daba por ausente en el único derivado que no
   puede permitirse perderlo, porque es el que se lee sin abrir nada.

Estas pruebas fijan las dos cosas sobre un maestro sintético y sobre el maestro real de la 04.
"""
import pathlib
import sys
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import derivar_plataformas as D  # noqa: E402

FIRMA = D.FIRMA
MEME = "*Dos líneas de ingenio con su raya — y la segunda que remata la primera*"


def maestro_sintetico() -> str:
    relleno = "\n\n".join(f"Párrafo {i} con texto suficiente para que el recorte de dos mil caracteres "
                          f"tenga algo que recortar y no llegue nunca al final del documento." 
                          for i in range(60))
    return f"""*Titular de prueba: una pieza larga con su meme y su firma*

*La Bandita · lunes 1 de diciembre de 2026 · edición es-dominicano · pieza 99 maestra*

⏱️ *Lectura total: unos veinte minutos · treinta repositorios medidos*

*🗺️ Mapa de esta pieza*

- Uno
- Dos
- Tres
- Cuatro
- Cinco

## ⚡ En una página

{relleno}

{MEME}

{FIRMA}
"""


class ElMemeViaja(unittest.TestCase):
    def test_el_meme_va_al_cierre_y_no_a_la_primera_firma(self):
        txt = maestro_sintetico()
        der = D.derivar_es(txt)["Facebook"]
        i_meme = der.find("Dos líneas de ingenio")
        self.assertGreater(i_meme, 0, "el meme tiene que estar en Facebook")
        self.assertGreater(i_meme, len(der) * 0.6,
                           "el meme va al cierre: pegarlo en la primera firma lo deja a mitad de pieza")

    def test_el_epigrafe_de_instagram_lleva_el_meme_aunque_se_recorte(self):
        der = D.derivar_es(maestro_sintetico())["Instagram"]
        self.assertIn("Dos líneas de ingenio", der,
                      "el epígrafe se recorta a 2.000 car.: el meme se pone antes de las etiquetas")
        self.assertIn("#LaBandita", der)

    def test_whatsapp_lleva_la_firma_en_cada_mensaje(self):
        der = D.derivar_es(maestro_sintetico())["WhatsApp"]
        trozos = [t for t in der.split("⸻") if t.strip()]
        self.assertGreaterEqual(len(trozos), 2)
        for t in trozos:
            self.assertIn("La Bandita informa", t)
            self.assertLessEqual(len(t.strip()), 4000, "el tope de WhatsApp es 4.000 por mensaje")

    def test_un_maestro_sin_meme_no_inventa_uno(self):
        sin = maestro_sintetico().replace(MEME + "\n\n", "")
        for canal in ("Facebook", "Instagram", "Telegram", "WhatsApp"):
            self.assertNotIn("Dos líneas de ingenio", D.derivar_es(sin)[canal])


class LaPieza04DeVerdad(unittest.TestCase):
    def setUp(self):
        canal = RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES" / "es-dominicano"
        self.piezas = sorted(canal.glob("04-*")) if canal.exists() else []
        if not self.piezas:
            self.skipTest("este clon no trae la pieza 04")

    def test_los_cuatro_derivados_declaran_su_origen(self):
        self.assertEqual(len(self.piezas), 5, "la 04 son un maestro y cuatro derivados")
        for p in self.piezas:
            texto = p.read_text(encoding="utf-8")
            self.assertIn("La Bandita informa", texto, p.name)
            if "MAESTRO" not in p.name:
                self.assertIn("Derivado de", texto, p.name)

    def test_el_meme_del_maestro_esta_en_los_cuatro(self):
        maestro = next(p for p in self.piezas if "MAESTRO" in p.name).read_text(encoding="utf-8")
        m = D.MEME.search(maestro)
        self.assertIsNotNone(m, "la 04 tiene que llevar meme")
        for p in self.piezas:
            self.assertIn(m.group(1)[:30], p.read_text(encoding="utf-8"), p.name)


if __name__ == "__main__":
    unittest.main()
