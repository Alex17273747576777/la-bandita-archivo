#!/usr/bin/env python3
"""contar_herramientas.py · la cifra de herramientas sale de un archivo, no de memoria.

Qué hace : cuenta los ficheros `.py` de un directorio y los clasifica por la única
            regla que se puede comprobar sin leer cada cuerpo: herramienta es el que
            tiene bloque `if __name__ == "__main__"` (se puede ejecutar); el resto
            son módulos (se importan).
Qué no hace: no juzga si una herramienta sirve, ni cuenta subcarpetas, ni se cuenta
            a sí misma (para que la cifra describa el taller sin el contador).
Uso      : contar_herramientas.py [DIRECTORIO]   (por defecto, junto a este fichero)
Salida   : una línea, `N programas + M módulos`.
"""
from __future__ import annotations

import pathlib
import sys

_RAIZ_PROPIA = pathlib.Path(__file__).resolve()


def _es_programa(texto: str) -> bool:
    return 'if __name__ == "__main__":' in texto or "if __name__ == '__main__':" in texto


def contar(directorio: pathlib.Path) -> tuple[int, int]:
    """(programas, módulos) entre los `.py` del directorio, sin contarse a sí misma."""
    programas = 0
    modulos = 0
    for f in sorted(directorio.glob("*.py")):
        if f.name == _RAIZ_PROPIA.name:
            continue
        if _es_programa(f.read_text(encoding="utf-8", errors="replace")):
            programas += 1
        else:
            modulos += 1
    return programas, modulos


def main(argv: list[str]) -> int:
    directorio = pathlib.Path(argv[0]) if argv else _RAIZ_PROPIA.parent
    programas, modulos = contar(directorio)
    print(f"{programas} programas + {modulos} módulos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
