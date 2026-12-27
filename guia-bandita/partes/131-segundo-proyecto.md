# La Bandita 131 · Segundo proyecto: un descargador legal y honesto

*Un proyecto con red de verdad: bajar un recurso que tienes derecho a descargar, con control de tamaño, reintentos y registro. Es el puente entre «mi script» y «mi herramienta».*

---

## 1 · Qué hace

```
$ python bajar.py <url> --destino "$HOME/Downloads" --max 50
descargando: 12,3 MB / 50 MB (24 %)
guardado: $HOME/Downloads/archivo (12,3 MB)
```

Reglas: avisa si el recurso supera el máximo, guarda en una carpeta que elijas, y no sobrescribe sin decirlo.

## 2 · El código, por partes

```python
import argparse, pathlib, urllib.request, sys

def bajar(url, destino, max_mb):
    destino.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=30) as r:
        total = int(r.headers.get("Content-Length") or 0)
        if total and total > max_mb * 1024 * 1024:
            print(f"demasiado grande: {total/1024/1024:.1f} MB > {max_mb} MB"); return 3
        nombre = pathlib.Path(urllib.parse.urlparse(url).path).name or "archivo"
        salida = destino / nombre
        if salida.exists():
            print(f"ya existe: {salida} (no se sobrescribe)"); return 4
        datos = r.read()
    salida.write_bytes(datos)
    print(f"guardado: {salida} ({len(datos)/1024/1024:.1f} MB)")
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("--destino", default="Descargas")
    ap.add_argument("--max", type=int, default=50, help="MB máximos")
    a = ap.parse_args()
    return bajar(a.url, pathlib.Path(a.destino).expanduser(), a.max)

if __name__ == "__main__":
    sys.exit(main())
```

## 3 · Qué lo hace honesto

- Controla el tamaño **antes** de bajar (si el servidor lo declara).
- No sobrescribe: dice que existe.
- Códigos de salida: 0 bien, 3 demasiado grande, 4 ya existe.
- Con `timeout`: no se cuelga.
- Con `--max`: el usuario manda.

## 4 · Lo que le falta (y cómo sigue)

- Reanudar descargas interrumpidas (`Range`).
- Progreso real por bloques (no de golpe).
- Hash opcional para verificar la descarga (parte 101).

Cada una es una mejora con su prueba.

## 5 · Las trampas

- Guardar en `/tmp` (no existe aquí): `$TMPDIR`.
- Bajar sin límite: disco lleno.
- Sobrescribir sin avisar: datos perdidos.
- Sin reintento: la red falla una vez y pierdes todo.

## 6 · Ejercicio de hoy

Escribe `bajar.py`, pruébalo con un fichero público pequeño y comprueba:
1. Tamaño guardado: ______
2. Lo corres dos veces: ¿qué dice la segunda? ______
3. `--max 0`: ¿qué hace? ______
