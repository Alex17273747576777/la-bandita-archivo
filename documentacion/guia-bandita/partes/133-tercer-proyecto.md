# La Bandita 133 · Tercer proyecto: un buscador de duplicados

*Un proyecto con un problema real (y que ya existe en las apps que usas): encontrar ficheros repetidos sin borrar nada por error.*

---

## 1 · Qué hace

```
$ python dupes.py "$HOME/Descargas"
2 grupos de duplicados (4 ficheros, 18,2 MB recuperables)
  a.jpg = b.jpg   (9,1 MB)
  c.pdf = d.pdf   (9,1 MB)
```

Solo informa: no borra. El borrado es decisión humana (esa es la lección de la casa).

## 2 · El código

```python
import hashlib, pathlib, sys
from collections import defaultdict

def huella(f, bloque=1 << 20):
    h = hashlib.sha256()
    with open(f, "rb") as fh:
        while trozo := fh.read(bloque):
            h.update(trozo)
    return h.hexdigest()

def grupos(carpeta):
    por_tam = defaultdict(list)
    for f in pathlib.Path(carpeta).rglob("*"):
        if f.is_file(): por_tam[f.stat().st_size].append(f)
    dup = defaultdict(list)
    for tam, fs in por_tam.items():
        if len(fs) < 2: continue
        for f in fs: dup[huella(f)].append(f)
    return {h: fs for h, fs in dup.items() if len(fs) > 1}

if __name__ == "__main__":
    g = grupos(sys.argv[1])
    total = sum(f.stat().st_size for fs in g.values() for f in fs[1:])
    print(f"{len(g)} grupos de duplicados ({sum(len(fs) for fs in g.values())} ficheros, {total/1e6:.1f} MB recuperables)")
    for h, fs in g.items(): print(" ", " = ".join(x.name for x in fs), f"({fs[0].stat().st_size/1e6:.1f} MB)")
```

## 3 · Por qué está bien hecho

- **Primero por tamaño**: comparar solo los del mismo tamaño ya quita casi todos.
- **Hash solo cuando hace falta**: caro pero exacto.
- **Streaming del hash**: no carga el fichero entero (los ficheros grandes).
- **No borra**: informa.

## 4 · Las tramas de este proyecto

- Comparar nombres (dos ficheros distintos pueden llamarse igual).
- Cargar ficheros enteros en memoria.
- Borrar automáticamente (nunca sin confirmar).
- Olvidar los enlaces simbólicos (puede contar dos veces).

## 5 · En esta casa (medido)

- La fusión de duplicados de las apps se reportó como issue: la detección por subcadena daba 5 falsos positivos y 1 falso negativo en 8 pares reales.
- En el taller: dos ficheros idénticos se detectan por su sha256 (mismo hash, mismo contenido).

## 6 · Ejercicio de hoy

Corre `dupes.py` en una carpeta con fotos repetidas:
1. Grupos: ______
2. MB recuperables: ______
3. ¿Qué harías con ellas? ______ (si dices «borrar», primero una copia)
