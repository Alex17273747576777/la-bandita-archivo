# La Bandita 179 · Capturas y grabación: formatos, peso y privacidad

*Una captura de pantalla parece inocente: puede contener tu correo, tu nombre, un token. Y pesa más de lo que crees.*

---

## 1 · Formatos

| Formato | Para qué | Peso típico |
|---|---|---|
| PNG | capturas (texto nítido) | medio-alto, sin pérdida |
| JPG | fotos | menor, con pérdida |
| WebP | capturas modernas | menor que PNG |
| MP4/H.264 | grabación de pantalla | alto |
| GIF | clips cortos | muy alto |

Regla: captura → PNG/WebP; grabación → MP4.

## 2 · Lo que puede llevar una captura sin que lo veas

- La barra de estado (hora, batería, notificaciones).
- Tu nombre de cuenta o correo.
- Un token en un campo de texto.
- Metadatos (algunos formatos llevan fecha y dispositivo).

Antes de compartir: recorta la barra y tapa lo sensible.

## 3 · Cómo tapar (sin depender de apps raras)

- Editor de fotos del sistema: recortar y pixelar.
- En terminal: `magick` (ImageMagick) para recortar; si no, el editor de la galería.
- Nunca: subrayar con un color transparente (el texto de debajo se puede recuperar).

## 4 · Peso: cómo reducirlo

```bash
magick captura.png -resize 50% captura-small.png
ffmpeg -i grabacion.mp4 -crf 28 grabacion-small.mp4
```

Para una captura de texto, no reduzcas la resolución: corta el área útil.

## 5 · La grabación de pantalla y la batería

Grabar consume CPU y batería: para clips cortos y con la pantalla al mínimo. Un video de 5 min en 1080p puede pesar 200 MB.

## 6 · Las trampas

- Subir una captura con tu correo visible.
- Grabar con notificaciones privadas saliendo.
- Guardar capturas de todo (llenan el almacenamiento).
- Compartir el GIF de 20 MB cuando un MP4 de 2 MB hacía lo mismo.

## 7 · En esta casa (medido)

- Los tokens nunca se imprimen; las capturas de logs se limpian antes de publicarse.
- Un zip de respaldo de 92 MB se generó y verificó (unzip -t) antes de guardarlo.

## 8 · Ejercicio de hoy

Haz una captura y pásala por tres preguntas:
1. ¿Se ve algo personal? ______
2. ¿Pesa más de 1 MB? ______
3. ¿La compartirías tal cual? ______
Si la 1 o la 3 son «no sé», recorta antes.
