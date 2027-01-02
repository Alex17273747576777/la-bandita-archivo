# La Bandita 123 · Shell scripting: automatizar lo repetido

*El shell es el idioma del taller: un guion de 20 líneas ahorra horas. Estos son los patrones que no fallan.*

---

## 1 · Lo mínimo

```bash
#!/bin/bash
set -euo pipefail        # la regla de oro: falla rápido y no ocultes errores
for f in *.md; do
  echo "revisando $f"
done
```

- `set -euo pipefail`: si un comando falla, el guion para; si usas una variable vacía, avisa; si falla dentro de un pipe, se entera.
- Sin eso, un error silencioso pasa como éxito.

## 2 · Las piezas

```bash
echo "texto"                    # mostrar
VAR="valor"                     # variable (sin espacios en la asignación)
if [ -f "archivo" ]; then ... fi # si existe
while read -r l; do ...; done < fichero
$(comando)                      # salida de otro comando
comando > salida.txt 2>&1        # redirigir salida y errores
comando | grep texto            # encadenar
```

## 3 · Las trampas que cuestan horas

- `VAR = "x"` con espacios (error).
- Olvidar `"$VAR"` con comillas (rutas con espacios).
- `[ "$a" = "$b" ]` (comillas y espacios en el test).
- `cd` sin comprobar si falló.
- `rm -rf $DIR/` con DIR vacía: borra la raíz. Con `set -u` te salvas.
- Un `exit 0` fijo que oculta el fallo.

## 4 · Patrones útiles

```bash
# reintentar 3 veces
for i in 1 2 3; do comando && break || sleep 2; done

# candado (una sola ejecución)
mkdir lock 2>/dev/null || exit 1; trap 'rmdir lock' EXIT

# log con hora
echo "$(date -u +%FT%TZ) $msg" | tee -a log.txt
```

## 5 · En esta casa (medido)

- `sincronizar.sh`: con candado (dos a la vez no), `set -euo pipefail` y sha de cada fichero.
- `retomar.sh`: reanudar tras apagón con verificación en paralelo.
- `setsid` para que un proceso largo sobreviva la sesión: la toolchain terminó con EXIT=0 tras 5 intentos.

## 6 · Ejercicio de hoy

Escribe un guion de 10 líneas que cuente cuántos ficheros de una carpeta tienen más de 100 líneas:
```bash
#!/bin/bash
set -euo pipefail
n=0
for f in "$1"/*; do
  [ -f "$f" ] || continue
  [ "$(wc -l < "$f")" -gt 100 ] && n=$((n+1))
done
echo "$n ficheros largos"
```
Pruébalo con una carpeta y un fichero pequeño: debe decir 0. Luego añade uno largo: debe subir.
