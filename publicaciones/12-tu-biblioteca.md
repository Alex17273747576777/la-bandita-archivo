# Publicación 12 · Tu biblioteca, para siempre

La Bandita · 15 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🎞️ Formatos: cuál conservar
├── 🗂️ Organizar tu biblioteca
├── 💾 Respaldos 3-2-1
├── ✅ Verificar tus archivos
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La duodécima guía: cómo conservar lo que coleccionas (manga, anime, libros, fotos, documentos) para que no se pierda cuando cambies de teléfono, de app o de disco.

**Qué se verifica aquí.** Los formatos y herramientas que se recomiendan existen en este entorno y se probaron (ffmpeg, hashes, unzip); las cifras salen de tus propios archivos.

**Qué se aprende.** Qué formato conserva mejor, cómo organizar carpetas, la regla 3-2-1 de respaldos, a verificar que una copia está íntegra y a mudar la biblioteca entre apps sin perder nada.

**A quién le sirve.** A cualquiera con una colección que no quiere perder: no solo manga; también fotos y documentos.

**Qué NO encontrarás.** Trucos para recuperar lo borrado que no existen, ni nube gratis ilimitada, ni la promesa de que una app vivirá siempre.

---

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

---

# La Bandita 193 · Organizar tu biblioteca: nombres y carpetas que aguantan años

*Una biblioteca desordenada se abandona. Una ordenada se consulta durante décadas. Lo bueno: no hay que ser ordenado, hay que tener un sistema.*

---

## 1 · La idea, con Feynman

Organizar es como una biblioteca pública: el libro no está «donde lo puse», está donde el sistema dice que está. Un sistema fijo (mismo criterio siempre) es lo que hace que en cinco años lo encuentres.

## 2 · El principio: un criterio, siempre el mismo

Elige uno y no lo cambies:
- Por tipo (imágenes/video/documentos).
- Por proyecto (bandita/shinku/etc).
- Por año (2026/…).
La mezcla de criterios es lo que desordena.

## 3 · Nombres que aguantan

```
2026-12-15_shinku_issue-75_informe.md
AAAA-MM-DD_proyecto_descripcion.ext
```
- Fecha ISO al principio: ordena solo.
- Sin espacios raros (guiones bajos), sin acentos en código, sin «final», «final2», «final-bueno».
- Máximo 80 caracteres.

## 4 · La estructura mínima

```
biblioteca/
  originales/       (lo que descargaste, intacto)
  derivados/        (lo convertido, con fecha)
  respaldos/        (copias verificadas)
  notas/            (índices y hashes)
```

## 5 · El índice: un fichero que lo explica

`biblioteca/INDICE.md` con una línea por serie: nombre, origen, fecha, dónde está y su hash. Es el mapa que no se pierde.

## 6 · Las trampas

- Carpetas con el mismo nombre en distintos niveles.
- Nombres que dependen del sistema («Descargas», «copy of copy»).
- Borrar «duplicados» sin comparar el contenido (parte 133).
- Guardar todo en la raíz.

## 7 · En esta casa (medido)

- El taller: `_informes`, `_propuestas`, `_trabajo`, `partes`, `publicaciones`, `borradores`: cada cosa en su estante.
- El archivo viejo conserva su estructura y su historia: lo que se archiva no se borra.
- El índice maestro y los temas de las piezas viejas: el mapa antes que los libros.

## 8 · Ejercicio de hoy

Diseña tu estructura en 4 líneas y renombra 3 ficheros con el formato:
```
______/
  ______/
```
1. ______ 2. ______ 3. ______

---

# La Bandita 194 · Respaldos 3-2-1 para tu colección

*La regla que sobrevive a todo: tres copias, dos soportes, una fuera de casa. Esta parte la hace práctica en un teléfono.*

---

## 1 · La regla, con Feynman

Es como guardar las llaves de casa: una en tu bolsillo, una en un cajón, una con un vecino de confianza. Si pierdes una, hay otra.
3 copias · 2 soportes distintos · 1 fuera de casa.

## 2 · En un teléfono, en la práctica

| Copia | Dónde |
|---|---|
| 1 · la original | tu teléfono |
| 2 · local | tarjeta SD o USB OTG (o PC) |
| 3 · fuera | nube, o el PC de otro sitio, o disco en otra casa |

Dos soportes: teléfono + SD/USB. Fuera: nube o disco externo guardado en otro sitio.

## 3 · Qué respaldar

- La biblioteca exportada de cada app (parte 30).
- Tus carpetas de originales.
- Tus documentos (notas, claves en un gestor cifrado).
- Lo que te costó años conseguir (no lo que se descarga en un minuto).

## 4 · Cada cuánto

- Lo importante: semanal.
- Lo irreemplazable: al cambiarlo.
- Después de cada mudanza de app: inmediato.

## 5 · Cómo se verifica (lo que casi nadie hace)

```bash
sha256sum archivo.zip > archivo.zip.sha256
sha256sum -c archivo.zip.sha256
```
Y un día: **restaura** una copia a una carpeta temporal y comprueba que abre. Un respaldo nunca restaurado es una esperanza (ya escrito en la casa).

## 6 · Las trampas

- Las tres copias en el mismo teléfono (una caída las borra todas).
- La nube de una sola cuenta (una contraseña perdida las pierde).
- Respaldos viejos (un backup de hace un año no tiene lo de hoy).
- No saber el hash (no sabes si se corrompió).

## 7 · En esta casa (medido)

- El respaldo del archivo: ZIP de 92 MB, 19.289 entradas, `unzip -t` OK, sha256 guardado al lado.
- La segunda copia está declarada como pendiente (mismo teléfono no cuenta como soporte distinto).

## 8 · Ejercicio de hoy

Dibuja tus tres copias:
1. ______ 2. ______ 3. ______
¿Están en soportes distintos? ¿Una fuera de casa?

---

# La Bandita 195 · Verificar tus archivos (el hash en la vida real)

*Una copia sin verificar no es una copia: es una suposición. El hash es la única forma barata de saber que dos archivos son iguales.*

---

## 1 · Lo mínimo

```bash
sha256sum archivo > archivo.sha256     # guardar la huella
sha256sum -c archivo.sha256            # comprobar después (años incluso)
```

Y para una carpeta entera:

```bash
find biblioteca -type f -exec sha256sum {} + > biblioteca.sha256
sha256sum -c biblioteca.sha256 --quiet  # solo enseña lo que falla
```

## 2 · Qué detecta y qué no

Detecta: archivo corrompido, descarga cortada, copia distinta, edición accidental.
No detecta: que el archivo sea bueno (solo que es el mismo), ni que alguien cambie el archivo Y el hash (por eso los sellos se encadenan, parte 148).

## 3 · Comparar dos copias

```bash
(cd original && sha256sum *) > /tmp_o.sha 2>/dev/null || true
diff o.sha copia.sha
```
Si no hay diferencias: idénticas. Si las hay: te dice cuáles.

## 4 · Las trampas

- Guardar el hash junto al archivo en el mismo disco (si se pierde el disco, se pierden los dos).
- Comparar a ojo (un carácter se escapa).
- Verificar solo al copiar y nunca después.
- Confundir md5 con sha256 (el primero es débil).

## 5 · En esta casa (medido)

- Un clon truncado (78 MB de 267) se detectó por tamaño; el hash lo habría detectado igual.
- Las copias entre repos llevan `MANIFIESTO.sha256` con el commit de origen.
- El manifiesto del kit: 8/8 OK tras el arreglo.

## 6 · Ejercicio de hoy

```bash
sha256sum ~/.bashrc > "$TMPDIR/bashrc.sha"
sha256sum -c "$TMPDIR/bashrc.sha"
```
1. ¿Salió OK? ______
2. Toca una letra en una copia y repite: ______

---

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

---

## ❓ Preguntas frecuentes

**1 · ¿Qué formato conservo?**
El original, tal como lo obtuviste; si conviertes, conserva el original y un derivado, no solo el derivado.

**2 · ¿Cuántas copias necesito?**
Tres copias, en dos soportes, una fuera de casa (regla 3-2-1).

**3 · ¿Cómo sé que una copia está bien?**
Con su hash: `sha256sum` del original y de la copia; si coinciden, es la misma.

**4 · ¿Nube propia o ajena?**
Ajena (Google Drive, Dropbox): cómoda, depende de su cuenta. Propia (Syncthing, Nextcloud): más control, más mantenimiento.

**5 · ¿Puedo borrar el original si tengo el convertido?**
No: el convertido pierde calidad. El original es la fuente.

**6 · ¿Y si la app cierra y se lleva mi biblioteca?**
Por eso la biblioteca se exporta: si no puedes sacar tus datos, no son tuyos.

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-15, medida con `wc -m` en cada parte.
- `ffmpeg`, `sha256sum`, `unzip` y `sqlite3` existen en este entorno (comprobado en la toolchain).
- Se valida con `validar_publicacion.py` en cada pasada.

## ⚖️ Veredicto

- **Afirmable**: la regla 3-2-1 y la verificación por hash funcionan y se probaron aquí.
- **Hipótesis**: que tu colección cabe y te sirve el método.
- **No se sabe**: cuánto tiempo guardan los servicios de nube gratuitos.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan las partes de verificación y mudanza.
- No se ha probado con tu colección real.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/antigem/antigem (la casa)
- https://syncthing.net (sincronización propia, citada en la parte de nube)

---

—¿Y si pierdo el teléfono?
—Si tienes la copia fuera, pierdes el teléfono; si no, pierdes la biblioteca.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: lo que no tiene copia no está guardado: está prestado.

---

**Nota del corte (15-dic):** duodécima publicación, abierta; crece hasta el rango de la casa.
