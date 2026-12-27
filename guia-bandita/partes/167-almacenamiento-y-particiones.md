# La Bandita 167 · Almacenamiento y particiones: qué hay y qué no tocar

*Dónde vive todo en Android, qué significa «borrar datos» y por qué las particiones del sistema no se tocan.*

---

## 1 · La idea, con Feynman

El teléfono es una casa con habitaciones cerradas con llave: tu cuarto (datos de usuario), el cuarto de tus fotos (almacenamiento compartido) y las paredes y el techo (sistema). Tocar las paredes sin ser albañil las tumba.

## 2 · Las zonas

| Zona | Qué hay | ¿Se toca? |
|---|---|---|
| `$HOME` (Termux) | tus cosas | sí |
| `/data/data/<app>` | datos de cada app | no a mano |
| `/sdcard` | fotos, descargas | sí, con cuidado |
| `/system`, `/vendor` | el sistema | **no** |
| `/boot` | el arranque | **jamás** |

## 3 · «Borrar caché» vs «borrar datos»

- **Caché**: lo que la app puede volver a generar (rápido, seguro).
- **Datos**: la biblioteca, los ajustes, la cuenta (se pierde; respaldo antes).

Medido en esta casa: las apps de lectura guardan la biblioteca en datos, no en caché.

## 4 · Espacio: los comandos

```bash
df -h "$HOME"        # cuánto queda
du -sh */ | sort -rh # qué ocupa
find ~ -size +100M   # los ficheros grandes
```

## 5 · Las trampas

- Llenar el disco: la app no puede escribir su base → se cierra.
- Usar `/tmp` (no existe): `$TMPDIR`.
- Borrar `/data` «para liberar espacio»: adiós a todo.
- Guardar clones enormes: fuera del workspace.

## 6 · En esta casa (medido)

El guardado del workspace omitía rutas en silencio al pasarse del tope: por eso las cachés van fuera (`GRADLE_USER_HOME=/var/tmp/...`) y se mide el espacio antes/después.

## 7 · Ejercicio de hoy

```bash
df -h "$HOME" | tail -1
du -sh "$HOME"/* 2>/dev/null | sort -rh | head -3
```
1. Libre: ______ 2. Lo que más ocupa: ______ 3. Qué borrarías: ______
