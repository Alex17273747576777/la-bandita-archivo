# La Bandita 275 · Códecs de audio: por qué una grabación se oye o no

*El fichero existe, pero no se oye. Casi siempre es el códec o el canal, no la app. Esto enseña a distinguirlos.*

---

## 1 · Qué es un códec, con Feynman

Un códec es el «idioma» en que se guarda el sonido. El reproductor tiene que hablar el mismo idioma.
- AAC/M4A: el más común en Android.
- MP3: el viejo conocido.
- WAV: el crudo (pesa mucho).
- Opus/OGG: moderno y eficiente.
- AMR: el de las grabadoras de llamada de antaño (calidad baja).

Si la app graba en AMR y tu reproductor solo lee MP3… silencio.

## 2 · Los dos problemas distintos

1. **No se oye nada** → canal vacío (se grabó el silencio) o códec no soportado.
2. **Se oye bajo** → canal de micrófono en vez de la llamada.

Cómo distinguir: abre el fichero en una app de audio (VLC, el reproductor del teléfono). Si también falla ahí, es el fichero. Si solo falla en un sitio, es el reproductor.

```bash
ffprobe -v error -show_entries format=format_name,duration -of default=nw=1 grabacion.m4a
```
(Con `ffmpeg` instalado: dice formato y duración sin reproducir.)

## 3 · Qué hacer

- Convertir con `ffmpeg -i in.amr out.m4a` (si el original tiene sonido).
- Elegir en la app el formato más compatible si lo permite.
- Si el canal está vacío: no es convertible, no hay sonido que convertir.

## 4 · Las trampas

- Culpar a la app de un códec que no soporta tu reproductor.
- Convertir un fichero sin sonido (sigue sin sonido).
- Confundir «pesa poco» con «está vacío».
- Borrar el original antes de comprobar la conversión.

## 5 · En esta casa (medido)

- `ffmpeg` existe en el taller (medido) y `ffprobe` también.
- Los ficheros grandes midieron 5 MB de JSON: el tamaño no es la calidad.

## 6 · Ejercicio de hoy

Con una grabación tuya (o un audio cualquiera):
```bash
ffprobe -v error -show_entries format=format_name,duration -of default=nw=1 audio.m4a
```
1. Formato: ______ 2. Duración: ______ 3. ¿Se oye al abrirlo? ______
