# La Bandita 60 · Almacenamiento y permisos de archivos

*Casi todos los «misterios» de apps que no ven sus descargas o no pueden escribir se resuelven entendiendo dos cosas: dónde está el archivo y quién puede tocarlo.*

---

## 1 · La idea, con Feynman

El almacenamiento es un edificio con habitaciones:
- tu habitación (datos de la app),
- la habitación compartida (DCIM, Downloads, tu carpeta),
- habitaciones del sistema (no se tocan).

Los permisos son las llaves de cada puerta: leer (r), escribir (w), abrir (x), y para quién (dueño, grupo, otros).

---

## 2 · Los números que ves: 600, 700, 644, 755

Son tres dígitos: dueño / grupo / otros.

| Número | Significa |
|---|---|
| 600 | dueño: leer y escribir. Otros: nada. (credenciales) |
| 700 | dueño: todo. Otros: nada. (carpeta privada) |
| 644 | dueño: leer y escribir; otros: solo leer. (documento público) |
| 755 | dueño: todo; otros: leer y abrir. (programa) |

Verlos: `ls -la archivo` → `-rw-------` = 600.

## 3 · Dónde vive cada cosa

- `$HOME` (tu carpeta): lo tuyo, persiste.
- `$TMPDIR`: lo temporal (en Android no hay `/tmp`).
- `/sdcard` o `~/storage`: lo compartido (fotos, descargas).
- Datos de la app: privado, invisible sin root.
- El sistema: no se toca.

## 4 · El problema clásico de Android moderno

Desde Android 10+, una app no puede escribir en cualquier sitio: usa "scoped storage" (su carpeta o las carpetas de medios con permiso). Por eso:
- descarga en su carpeta privada → no la ves en el gestor de archivos;
- o pide permiso para tus carpetas → la ves.

Cuando una app «no ve» sus descargas, primero: ¿dónde las guarda?

## 5 · Las trampas

- Dar 777 «para que funcione» → cualquiera puede escribir: inseguro.
- Guardar tokens en un fichero 644 → los puede leer cualquier app.
- Confundir «borrar caché» con «borrar datos» → la segunda borra la biblioteca.
- Mover archivos con la app abierta → la base puede quedar a medias.
- Rutas hardcodeadas (`/home/user`, `/tmp`) → no existen en Android.

## 6 · En esta casa (medido)

- Las llaves viven con permisos 600 y carpetas 700, y nunca se imprimen.
- Un script fallaba porque usaba `/tmp` (no existe en Android): se cambió a `TMPDIR`.
- El guardado del workspace omitía rutas en silencio al pasarse del tope: un problema de almacenamiento con consecuencia de pérdida.

## 7 · Ejercicio de hoy

En el terminal:
1. `ls -la ~/.bashrc` → permisos: ______
2. `ls -la ~/.config` → permisos: ______
3. Crea un fichero y protégelo: `touch secreto.txt; chmod 600 secreto.txt; ls -la secreto.txt` → ______

Con el 3° has hecho con tus manos lo que hace una buena app con sus tokens.
