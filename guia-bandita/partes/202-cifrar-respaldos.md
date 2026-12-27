# La Bandita 202 · Cifrar tus respaldos (y no perder la llave)

*Un respaldo sin cifrar en la nube es tu vida privada en un cajón ajeno. Uno cifrado sin llave es un cajón que no abre nadie. Las dos mitades importan.*

---

## 1 · La idea, con Feynman

Cifrar es meter tus cosas en una caja fuerte; la contraseña es la llave. La caja fuerte se puede dejar en cualquier parte (nube), porque sin llave no se abre.
Pero si pierdes la llave, ni tú la abres: la llave va aparte (papel, gestor de contraseñas).

## 2 · Tres formas prácticas

1. **ZIP con contraseña (fácil)**:
   `zip -e respaldo.zip carpeta/` (te pide contraseña).
   Ojo: el AES fuerte según herramienta; usa `7z -p` si está (AES-256).
2. **restic (serio)**: respaldos incrementales cifrados.
   `restic init --repo "$HOME/nube/backup"` · `restic backup carpeta` · `restic restore latest --target restaurar`
3. **rclone con crypt (nube)**: cifra al vuelo lo que subes.

## 3 · La contraseña

- Larga (frase de 4–6 palabras) y única.
- Guardada en un gestor + una copia en papel.
- NUNCA dentro del mismo respaldo ni en el mismo sitio.

## 4 · Las trampas

- Cifrar con contraseña débil (el cifrado no salva una llave de juguete).
- Guardar la llave junto al respaldo en la nube.
- Formato propietario del que no sabes salir.
- No probar la restauración cifrada.

## 5 · En esta casa (medido)

- Las credenciales: ficheros 600, carpetas 700, fuera de los repos, nunca impresas.
- El respaldo del archivo: sha256 guardado junto al zip (para verificar que no cambió).
- Un backup sin verificación es una esperanza.

## 6 · Ejercicio de hoy

```bash
mkdir -p "$TMPDIR/prueba" && echo "hola secreto" > "$TMPDIR/prueba/a.txt"
zip -e "$TMPDIR/prueba.zip" "$TMPDIR/prueba/a.txt"   # pon una contraseña
unzip -l "$TMPDIR/prueba.zip"                          # ¿se ve el nombre?
unzip -P TU_CLAVE "$TMPDIR/prueba.zip" -d "$TMPDIR/salida" && cat "$TMPDIR/salida"/*/a.txt
```
1. Sin contraseña se puede listar: sí/no 2. Con contraseña se lee: sí/no
