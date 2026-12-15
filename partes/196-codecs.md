# La Bandita 196 · Reproducir en cualquier dispositivo (codecs)

*Tienes el archivo, pero en el televisor no se ve. Casi siempre es el codec: el idioma en que está codificado el video.*

---

## 1 · La idea, con Feynman

Un codec es el idioma del video: H.264 es el más hablado; H.265 y AV1 los nuevos. Si tu reproductor no habla ese idioma, no hay imagen.
El contenedor (MP4, MKV) es el sobre; el codec, la carta.

## 2 · La tabla de compatibilidad

| Codec | Compatible en | Consejo |
|---|---|---|
| H.264 + AAC en MP4 | casi todo | el seguro para compartir |
| H.265 (HEVC) | modernos, no todos | menor peso, menos soporte |
| AV1 | reciente | no en televisores viejos |
| VP9 en WebM | navegadores | no en todos |
| MKV | PC, algunos TV | subtítulos múltiples |

## 3 · Convertir (sin perder el original)

```bash
ffmpeg -i original.mkv -c:v libx264 -crf 23 -c:a aac salida.mp4
```
- `-crf 23`: calidad buena (menor = mejor y más pesado).
- Conserva el original aparte.

## 4 · Ver qué tiene un archivo

```bash
ffprobe -v error -show_entries stream=codec_name,width,height -of csv original.mp4
```

## 5 · Las trampas

- Convertir una vez y borrar el original.
- Recomprimir el ya comprimido (pierde).
- Elegir AV1 para un televisor viejo.
- Subtítulos perdidos al convertir (MKV → MP4 puede perderlos: compruébalo).

## 6 · En esta casa (medido)

- `ffmpeg` está disponible en el entorno (verificado).
- Las piezas se conservan en su formato original y se derivan cuando hace falta.

## 7 · Ejercicio de hoy

```bash
ffprobe -v error -show_entries stream=codec_name -of csv=p=0 un_video_tuyo.mp4
```
1. Codec: ______ 2. ¿Se ve en tu televisor? ______ 3. ¿Convertirías? ______
