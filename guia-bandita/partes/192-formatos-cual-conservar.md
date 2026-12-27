# La Bandita 192 · Formatos: cuál conservar (y cuál convertir)

*El formato decide si tu archivo se verá dentro de diez años. La regla es simple: conserva el original; convierte para repartir, no para archivar.*

---

## 1 · La idea, con Feynman

Un archivo es como una fotocopia: cada conversión puede perder algo. La primera copia es la buena; las siguientes se alejan. Convierte para el uso (reproducir en el teléfono), guarda el original para el archivo.

## 2 · La tabla de decision

| Tipo | Original (conservar) | Derivado (usar) |
|---|---|---|
| Imagen | PNG / RAW / el original | JPG/WebP para compartir |
| Video | el que descargaste | MP4 H.264 para ver |
| Audio | FLAC/WAV/OGG original | MP3/M4A para el coche |
| Texto | TXT/MD/PDF del autor | lo que necesites imprimir |
| Cómic | CBZ/CBR | PNG si lo editas |
| Libro | EPUB original | PDF solo para imprimir |

## 3 · Cómo convertir sin perder el original

```bash
cp original.webp original.webp.bak        # respaldo
ffmpeg -i original.webm salida.mp4        # video
magick original.png salida.jpg            # imagen
```
Siempre: original intacto, derivado con otro nombre.

## 4 · Los formatos de video, en claro

- H.264 (MP4): el más compatible.
- H.265 (HEVC): mejor compresión, menos soporte.
- AV1: moderno, más lento de decodificar.
- MKV: contenedor con subtítulos múltiples.
Regla: H.264 para compartir; guarda el original.

## 5 · Los metadatos

Tus archivos llevan dentro (a veces) fecha, dispositivo, geolocalización. Antes de compartir una foto: `exiftool foto.jpg` (si existe). Lo que se publica no siempre se quiere.

## 6 · Las trampas

- Convertir el original y borrarlo.
- Recomprimir el JPG (pierde cada vez).
- Convertir video varias veces (se degrada).
- Guardar solo el derivado en la nube.

## 7 · En esta casa (medido)

- Las piezas viejas se conservan como HTML original y se rehacen en Markdown (el original no se borra).
- Los respaldos son ZIP de los originales, no de conversiones.
- El archivo de la casa pesa 267 MB con sus binarios y textos: los originales, completos.

## 8 · Ejercicio de hoy

Toma un archivo y decide:
1. Original: ______ 2. ¿Para qué lo convertirías? ______ 3. Derivado: ______
Y comprueba: el original sigue ahí: sí/no.
