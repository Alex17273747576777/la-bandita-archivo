#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""contar_herramientas · la cifra de herramientas se mide con una sola regla.

Regla del acta del 2026-12-12: herramienta es el `.py` con bloque `__main__`;
lo demás son módulos. Y el contador no se cuenta a sí mismo, para que la
cifra describa el taller sin el contador.
"""
import pathlib
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import contar_herramientas  # noqa: E402


class Contar(unittest.TestCase):
    def _dir(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return pathlib.Path(tmp.name)

    def test_cuenta_programas_y_modulos(self):
        d = self._dir()
        (d / "corre.py").write_text('if __name__ == "__main__":\n    pass\n', encoding="utf-8")
        (d / "tambien.py").write_text("if __name__ == '__main__':\n    pass\n", encoding="utf-8")
        (d / "modulo.py").write_text("LO = 1\n", encoding="utf-8")
        self.assertEqual(contar_herramientas.contar(d), (2, 1))

    def test_no_se_cuenta_a_si_misma(self):
        d = self._dir()
        (d / "contar_herramientas.py").write_text(
            'if __name__ == "__main__":\n    pass\n', encoding="utf-8")
        (d / "otra.py").write_text('if __name__ == "__main__":\n    pass\n', encoding="utf-8")
        self.assertEqual(contar_herramientas.contar(d), (1, 0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
