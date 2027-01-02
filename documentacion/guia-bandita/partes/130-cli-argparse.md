# La Bandita 130 · Un CLI de verdad con argparse

*Tu agenda ya corre, pero `añadir "Marea" "123"` es frágil: si falta un argumento, revienta. `argparse` convierte eso en un programa que se explica solo.*

---

## 1 · La idea, con Feynman

`argparse` es el cartel de la puerta: dice qué se puede pedir, cómo, y contesta «no entendí» en vez de caerse.
Es la diferencia entre un menú impreso y un camarero que adivina.

## 2 · La agenda, con argparse

```python
import argparse

def main():
    ap = argparse.ArgumentParser(prog="agenda", description="Contactos simples")
    sub = ap.add_subparsers(dest="orden", required=True)
    a = sub.add_parser("añadir"); a.add_argument("nombre"); a.add_argument("telefono")
    sub.add_parser("lista")
    b = sub.add_parser("buscar"); b.add_argument("texto")
    d = sub.add_parser("borrar"); d.add_argument("nombre")
    args = ap.parse_args()
    print("orden:", args.orden, "·", vars(args))
```

- `subparsers`: cada orden con sus argumentos.
- `required=True`: no se puede ejecutar sin orden.
- Algo como `agenda añadir` sin teléfono imprime el uso y sale con código 2: sin crash.

## 3 · El `--help` gratis

```bash
python agenda.py --help
python agenda.py añadir --help
```

Ese texto lo genera argparse: documentación que no se desactualiza.

## 4 · Las trampas

- Validar a mano lo que argparse ya hace (faltan argumentos, tipos).
- Un `--flag` que cambia el comportamiento y no está documentado.
- `args` sin comprobar (el subcomando puede no venir).
- Códigos de salida todos en 0 (un error debe salir con ≠ 0).

## 5 · En esta casa (medido)

- `validar_publicacion.py --json --minimo N --maximo N`: opciones declaradas y probadas.
- `empujar_carpeta.py --autoprueba`: un modo seguro que se ejecuta sin efectos.
- La regla: si el uso está mal, se explica y se sale con código 2 (no traceback).

## 6 · Ejercicio de hoy

Migra tu agenda a argparse y comprueba:
1. `--help` muestra las órdenes: sí/no
2. Sin argumentos: ¿traceback o ayuda? ______
3. `añadir` sin teléfono: ______
