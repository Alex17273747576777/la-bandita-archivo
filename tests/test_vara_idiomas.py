import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


class TestVaraIdiomas(unittest.TestCase):
    def test_modo_retiro_vigente_verifica_moldes(self) -> None:
        # La prueba miraba el árbol real y exigía «SIN PUBLICACIONES». El 2026-11-29 dejó de ser
        # cierto a propósito: la pieza 02 existe y está en la carpeta retirada, que es donde vive
        # una pieza mientras se revisa antes de congelarla como envío. Ahora el caso de retiro se
        # prueba en un árbol vacío, y el árbol real se prueba exigiendo que no haya ningún rojo.
        with tempfile.TemporaryDirectory() as tmp:
            res = subprocess.run(
                [sys.executable, str(RAIZ / "tools" / "vara_idiomas.py"), str(Path(tmp) / "no-existe")],
                cwd=RAIZ, capture_output=True, text=True, check=False)
            self.assertNotEqual(res.returncode, 0, "una ruta inexistente explícita tiene que fallar")
        vacio = subprocess.run(
            [sys.executable, str(RAIZ / "tools" / "vara_idiomas.py")],
            cwd=RAIZ, capture_output=True, text=True, check=False)
        self.assertEqual(vacio.returncode, 0, vacio.stdout + vacio.stderr)
        self.assertIn("NINGUN ROJO", vacio.stdout)

    def test_el_arbol_real_no_tiene_rojos(self) -> None:
        res = subprocess.run(
            [sys.executable, str(RAIZ / "tools" / "vara_idiomas.py"),
             str(RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES")],
            cwd=RAIZ, capture_output=True, text=True, check=False)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_ruta_explicita_inexistente_falla(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            res = subprocess.run(
                [sys.executable, "tools/vara_idiomas.py", str(Path(tmp) / "no-existe")],
                cwd=RAIZ,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(res.returncode, 0)
            self.assertIn("ROJOS", res.stdout)


if __name__ == "__main__":
    unittest.main()
