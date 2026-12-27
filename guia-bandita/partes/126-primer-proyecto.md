# La Bandita 126 · Tu primer proyecto: la agenda de contactos

*Un proyecto pequeño y completo: guardar, listar, buscar y borrar contactos, con su prueba. Es el primer programa que sirve para algo.*

---

## 1 · Qué hace

```
$ python agenda.py añadir "Marea" "123"
añadido: Marea
$ python agenda.py lista
Marea · 123
$ python agenda.py buscar Marea
Marea · 123
$ python agenda.py borrar Marea
borrado: Marea
```

Guarda los contactos en `agenda.json` (para no perderlos al cerrar).

## 2 · El código, por partes

```python
import json, pathlib, sys
ARCHIVO = pathlib.Path("agenda.json")

def cargar():
    return json.loads(ARCHIVO.read_text()) if ARCHIVO.exists() else {}

def guardar(d):
    ARCHIVO.write_text(json.dumps(d, ensure_ascii=False, indent=1))

def main(argv):
    d = cargar()
    if not argv: print("uso: agenda.py añadir|lista|buscar|borrar"); return 2
    orden, *resto = argv
    if orden == "añadir" and len(resto) == 2:
        d[resto[0]] = resto[1]; guardar(d); print("añadido:", resto[0])
    elif orden == "lista":
        for n, t in sorted(d.items()): print(f"{n} · {t}")
    elif orden == "buscar":
        for n, t in d.items():
            if resto[0].lower() in n.lower(): print(f"{n} · {t}")
    elif orden == "borrar" and resto and resto[0] in d:
        d.pop(resto[0]); guardar(d); print("borrado:", resto[0])
    else:
        print("orden desconocida"); return 2
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## 3 · Por qué se hace así

- **Un fichero JSON**: simple, legible y portable (parte 74).
- **Funciones cortas**: cargar, guardar y main (no todo en un bloque).
- **`sys.exit` con código**: 0 si fue bien, 2 si hubo error.
- **Validación**: si falta un argumento, lo dice, no revienta.

## 4 · Su prueba

```python
def test_borrar(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    import agenda
    agenda.ARCHIVO = tmp_path/"agenda.json"
    agenda.ARCHIVO.write_text('{"Marea": "123"}')
    assert agenda.main(["borrar", "Marea"]) == 0
    assert not agenda.cargar()
```

- `tmp_path`: carpeta temporal (no ensucia tu árbol real).
- Comprueba el caso que importa: que borra de verdad.
- Se sabotea: si `main` no guarda, la prueba se pone roja.

## 5 · Las mejoras que lo hacen tuyo

1. Añadir teléfono con formato (validar).
2. Exportar a CSV.
3. Búsqueda por número.
4. Respaldo antes de borrar.

Cada mejora: una rama, una prueba, un commit (parte 118).

## 6 · Ejercicio de hoy

Escribe `agenda.py`, pruébala con tus datos de prueba y añade **una** mejora con su prueba. Cuando algo funcione, ya no eres principiante: eres alguien que ha publicado una herramienta.
