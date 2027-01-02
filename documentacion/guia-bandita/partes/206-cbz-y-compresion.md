# La Bandita 206 · CBZ y compresión de capítulos

*Un CBZ es un ZIP con imágenes dentro. Entenderlo permite comprimir, verificar y reparar capítulos sin herramientas propietarias.*

## 1 · Qué es

- CBZ = ZIP renombrado (Comic Book Zip).
- Contiene imágenes (jpg/png/webp) ordenadas por nombre (001.jpg, 002.jpg…).
- Algunas apps aceptan también CBR (RAR) o CBT (TAR), pero el estándar cómodo es CBZ.

## 2 · Ver y crear

```bash
unzip -l capitulo.cbz | head          # qué contiene
mkdir cap && unzip -q capitulo.cbz -d cap
zip -q -r capitulo-v2.cbz cap/* --out capitulo-v2.cbz 2>/dev/null || (cd cap && zip -q ../capitulo-v2.cbz *)
```

## 3 · Comprimir bien

- Las imágenes ya están comprimidas (jpg): recomprimir no ahorra mucho.
- Si conviertes a webp, guarda el original (parte 197).
- Renombra en orden: 001, 002… (con ceros a la izquierda: 010 antes que 9).

## 4 · Verificar un CBZ

```bash
unzip -t capitulo.cbz > /dev/null && echo "íntegro" || echo "roto"
sha256sum capitulo.cbz
```

## 5 · Las trampas

- Nombres sin ceros: 10.jpg antes de 2.jpg (páginas desordenadas).
- Carpetas dentro de carpetas (algunas apps no las leen).
- Imágenes gigantes (8.000 px): pesan en memoria al leer.
- Mezclar formatos dentro del cbz.

## 6 · En esta casa (medido)

- Un CBZ es un ZIP: el APK también, y por eso `unzip -l app.apk` funciona.
- Un ZIP truncado (78 MB de 267) se detectó comparando con la API: tamaño solo no basta.

## 7 · Ejercicio de hoy

```bash
unzip -l TU-CAPITULO.cbz | head -5
unzip -t TU-CAPITULO.cbz | tail -1
```
1. Imágenes: ______ 2. ¿Íntegro? ______ 3. Primera y última página: ______
