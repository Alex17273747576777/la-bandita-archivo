# Publicación 12 · Tu biblioteca, para siempre

⏱️ Tiempo estimado de lectura atenta: 43–46 minutos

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



**Para manga y cómic:** si tu biblioteca también incluye páginas en imagen o archivos CBZ, evalúa el lector por los formatos que abre y por la exportación. ShinKu es un lector Android que puedes revisar como ejemplo; no cambia la compatibilidad de códecs de vídeo descrita aquí.
# La Bandita 197 · Formatos de imagen: cuál conservar y por qué

*Cada formato guarda de una forma: unos pesan menos, otros no pierden nada, otros no envejecen. La regla simple: el original se conserva, el derivado se genera.*

---

## 1 · La idea, con Feynman

Guardar una imagen es como guardar la comida: fresca (sin comprimir) dura más calidad pero ocupa; en conserva (comprimida) ocupa menos pero cambia el sabor.
El original es la comida fresca: no se tira al hacer un plato.

## 2 · La tabla de decisión

| Formato | Pierde calidad al guardar | Bueno para |
|---|---|---|
| PNG | no (sin pérdida) | capturas, dibujos, transparencias |
| JPG | sí (cada vez más) | fotos, portadas |
| WebP | depende del modo | todo, más pequeño |
| AVIF | sí, pero muy eficiente | publicación web |
| JXL | no (o casi, según modo) | futuro archivo con calidad |
| CBZ | es un ZIP de imágenes | capítulos completos |

## 3 · Las reglas de la casa

1. **Conserva el original** tal como lo obtuviste (PNG/JPG/CBZ).
2. Si conviertes (por peso o compatibilidad), guarda el derivado **aparte**, con sufijo: `portada.webp` junto a `portada.jpg`.
3. Nunca sobrescribas un original con un derivado.
4. Documenta la conversión: `ffmpeg -i portada.png -quality 85 portada.jpg`.

## 4 · Las trampas

- Re-guardar un JPG 10 veces: se degrada.
- Convertir PNG con transparencia a JPG: fondo negro/ blanco.
- Borrar el original «porque ocupa»: pierdes lo irreemplazable.
- WebP «que no se ve en tal app»: ten el JPG también.

## 5 · En esta casa (medido)

- Una página de 2.000×3.000 ocupa ~24 MB en RGBA (4 bytes × píxel): el archivo comprimido es pequeño, la memoria no.
- El OOM al restaurar respaldos: el formato no era el problema, la carga completa en memoria sí.
- Un APK de 874.416 B generado con la plataforma 37.1: el tamaño se mide, no se estima.

## 6 · Ejercicio de hoy

Elige una imagen tuya:
1. Formato: ______ 2. Tamaño: ______ KB 3. ¿La conviertes? ¿guardas original? ______

---

# La Bandita 198 · Metadatos: lo que tus fotos dicen sin que las mires

*Una foto lleva dentro más que la imagen: fecha, modelo del teléfono, a veces dónde estabas. Los metadatos (EXIF) son esa libreta invisible. Se conservan o se quitan a propósito, nunca por accidente.*

---

## 1 · La idea, con Feynman

Una foto es una postal: por delante, la imagen; por detrás, la letra pequeña (dónde, cuándo, con qué cámara). Si la mandas a alguien sin mirar el dorso, mandas también la letra pequeña.
Los metadatos son el dorso.

## 2 · Qué suele llevar un EXIF

- Fecha y hora.
- Modelo de teléfono.
- Ajustes de cámara (ISO, apertura…).
- **Coordenadas GPS** (si la cámara tenía ubicación).
- Software de edición.

## 3 · Los comandos

```bash
exiftool foto.jpg | head -20           # ver todo
exiftool -GPS* foto.jpg                # solo ubicación
exiftool -all= foto.jpg                # quitar TODO (crea foto.jpg_original)
exiftool -gps:all= foto.jpg           # quitar solo GPS
```

## 4 · Cuándo conservar y cuándo quitar

- Conservar: archivo personal con fecha/lugar (es historia).
- Quitar: publicar, compartir, vender, mandar a un servicio.
- Casi siempre: quita GPS al publicar.

## 5 · Las trampas

- La app de mensajería a veces los quita y a veces no.
- Recortar una imagen no siempre borra el EXIF.
- Convertir a PNG/JPG según la app: puede conservarlo.
- Publicar con GPS sin querer: pasa a diario.

## 6 · En esta casa (medido)

- Los informes citan fecha y fuente; los ficheros guardan su mtime (fecha de modificación) que se usó para detectar residuos y procesos muertos.
- Los respaldos se fechan con nombre de lote (`lote-2026-12-12`): metadatos bien puestos.

## 7 · Ejercicio de hoy

```bash
exiftool alguna-foto.jpg | grep -iE "gps|date|model"
```
1. ¿Tiene GPS? ______ 2. ¿Qué fecha? ______ 3. ¿La publicarías tal cual? ______

---

# La Bandita 199 · Nombres y carpetas: una convención que sobrevive

*La biblioteca más grande se pierde con nombres malos. Una convención sencilla y consistente vale más que cualquier app.*

---

## 1 · La idea, con Feynman

Los nombres son etiquetas de estantería: si hoy pones «One Piece», mañana «onepiece_final» y pasado «OP (2)», nadie encuentra nada.
Una convención: qué, quién, cuándo — y siempre igual.

## 2 · La convención de la casa

```
Serie - Tomo 01 [Autor] (Estado).cbz
Serie - Tomo 01 [Autor] (Estado).jpg      # portada del tomo
Galeria/
  2026-12-15 - Tema - Autor/
```

- Mayúscula inicial de cada palabra clave.
- Tomo con dos dígitos (01, 02… 10).
- Sin acentos en el nombre de fichero (que no dé problemas en cualquier sistema).
- Fecha ISO al principio (ordena sola: 2026-12-15 antes que 2026-12-16).
- Un espacio alrededor de los guiones, consistente.
- Sin caracteres prohibidos: `/ \ : * ? " < > |`.

## 3 · Las trampas

- Misma serie con dos nombres distintos: se duplica.
- «final», «final2», «FINAL_final»: no hay convención.
- Caracteres raros que rompen scripts.
- Carpetas por persona y por tema mezcladas.

## 4 · Renombrar sin perder

1. Copia de seguridad primero.
2. Script de renombrado con vista previa (`--simular`).
3. Nunca renombrar con la app abierta.
4. Verifica: cuenta ficheros antes y después.

## 5 · En esta casa (medido)

- Los ficheros del taller llevan fecha o número en el nombre (`lote-2026-12-12`, `informe-2026-12-13.json`): se ordenan solos y se citan sin ambigüedad.
- Las publicaciones: `NN-tema.md` con NN de dos dígitos.

## 6 · Ejercicio de hoy

Renombra (en una carpeta de prueba) tres ficheros con la convención de la casa:
1. Antes: ______ → Después: ______
2. Antes: ______ → Después: ______
3. Antes: ______ → Después: ______

---

# La Bandita 200 · Duplicados en la biblioteca: encontrarlos con hash

*Mismo manga dos veces, misma foto con otro nombre. El hash lo resuelve sin abrir cada archivo a ojo.*

---

## 1 · Por qué por hash

El nombre miente (copia, (1), final) y el tamaño engaña (dos ficheros distintos pueden pesar igual). El hash dice si son el mismo contenido, byte a byte.

## 2 · El comando

```bash
find "$HOME/Descargas" -type f -exec sha256sum {} + | sort | awk '{print $1, $2}' | uniq -w 64 -D
```

- `sha256sum` calcula la huella de cada fichero.
- `sort` agrupa.
- `uniq -w 64 -D` muestra los grupos repetidos por los 64 primeros caracteres (el hash).

Para una vista bonita por grupos:

```bash
find . -type f -exec sha256sum {} + | sort | awk '{c[$1]++; f[$1]=f[$1]" "$2} END {for (h in c) if (c[h]>1) print c[h]" copias:"f[h]}'
```

## 3 · Antes de borrar

1. Revisa el grupo: ¿es de verdad la misma obra?
2. Conserva la mejor versión (mayor calidad, original).
3. Si son iguales exactas: puedes borrar las copias.
4. Si difieren en tamaño: no es duplicado exacto (mismo nombre, distinto contenido).
5. Mueve a una carpeta `revisar/` antes de borrar: una semana después se decide.

## 4 · Lo que el hash NO detecta

- La misma obra en distinta calidad (JPG 90 vs 70): distinto hash, son «parecidas».
- El mismo capítulo en CBZ vs carpeta: distinto.
- Texto con un carácter cambiado: distinto (para bien).

Para esos, se comparan por nombre y tamaño, o con herramientas de imagen similar.

## 5 · En esta casa (medido)

- Los 46 KB de muestras con el mismo párrafo repetido: el tamaño no lo delataba; la medición de repetición sí.
- Extensiones firmadas: mismo nombre de paquete, distinta firma → no son la misma app (issue real).
- Un clon truncado: mismo nombre, distinto contenido → detectado comparando con la API.

## 6 · Ejercicio de hoy

Ejecuta el comando en una carpeta:
1. Grupos duplicados: ______
2. Espacio recuperable: ______ MB
3. Qué harás con ellos: ______

---

# La Bandita 201 · Respaldo en la nube: sí, pero con reglas

*La nube es una copia más, no la copia. Con estas reglas, el respaldo en la nube es útil; sin ellas, es una ilusión con factura.*

---

## 1 · La idea, con Feynman

La nube es una segunda casa: si la primera se incendia, tienes la segunda; pero si la segunda está cerrada con una llave que pierdes, no tienes nada.
La regla 3-2-1: 3 copias, 2 soportes, 1 fuera de casa. La nube suele ser la «fuera».

## 2 · Lo que una nube debe cumplir

- **Privacidad**: cifrado de extremo a extremo (si no, el proveedor puede leer).
- **Salida**: puedes bajar todo cuando quieras.
- **Versiones**: guarda la versión anterior (no sobrescribe tu único respaldo).
- **Probada**: has restaurado una vez.
- **No única**: hay otra copia local.

## 3 · Opciones que existen

| Tipo | Ejemplo | Ojo |
|---|---|---|
| Nube comercial | Drive, Dropbox, OneDrive | cifrado no E2E por defecto |
| Nube privada | Nextcloud propio, Syncthing | tú eres el admin |
| Respaldo cifrado | restic, rclone + cifrado | la llave se guarda aparte |
| Repo remoto | GitHub/GitLab (texto) | público/privado |

## 4 · El procedimiento mínimo

1. Cifra el respaldo (zip con contraseña o herramienta como restic).
2. Sube la copia cifrada.
3. Guarda la llave/contraseña **fuera** de la nube (papel o gestor).
4. Prueba restaurar una vez al mes.
5. Ten también la copia local.

## 5 · Las trampas

- Subir la carpeta sin cifrar con fotos y documentos.
- Confiar en «sincronizar» como respaldo: si borras local, se borra en la nube.
- Perder la llave del cifrado: el respaldo es irrecuperable.
- No probar la restauración nunca.

## 6 · En esta casa (medido)

- El respaldo del archivo: zip verificado (19.289 entradas, sha256) guardado junto al fichero sumas.
- El clon git del archivo: copia íntegra de la historia.
- Las credenciales viven fuera de los repos, con permisos 600.

## 7 · Ejercicio de hoy

1. ¿Tienes tu biblioteca en la nube? sí/no
2. ¿Está cifrada? sí/no
3. ¿La has restaurado alguna vez? sí/no
Si la 3 es no: no tienes respaldo, tienes esperanza.

---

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

---

# La Bandita 203 · Probar la restauración (el paso que casi nadie hace)

*Un respaldo que nunca se restauró no es un respaldo: es una esperanza. Probarlo es lo que lo convierte en seguro.*

---

## 1 · La idea, con Feynman

Comprar un extintor y no probarlo es confiar en la suerte. Restaurar el respaldo una vez (en otro sitio, con otro teléfono o carpeta) es apretar el gatillo de prueba: si sale, funciona.

## 2 · El protocolo

1. Elige el respaldo más reciente.
2. Restáuralo en un lugar distinto (otra carpeta, otro teléfono, una instalación limpia).
3. Verifica por números:
   - series: antes ______ / después ______
   - capítulos leídos de una serie al azar: antes ______ / después ______
   - categorías y marcadores
4. Si algo no cuadra: anota qué se perdió y por qué (versión, formato, campo).
5. Repite el respaldo bueno, no el que falló.

## 3 · Las trampas

- Restaurar sobre la app con datos (no prueba nada: se mezcla).
- Probar solo el archivo (no la importación).
- Confiar en el tamaño (un zip válido puede estar incompleto).
- No anotar lo que se perdió.

## 4 · En esta casa (medido)

- El respaldo del archivo se verificó con `unzip -t` (integridad de las 19.289 entradas) y sha256 guardado.
- Un clon de repo se truncó (78 MB de 267) y se detectó comparando con la API: el tamaño solo no basta.
- El push se lee de vuelta: no se declara subido nada sin leerlo.

## 5 · La regla

Respaldo **verificado** = copia + restauración probada + números que cuadran. Las tres.

## 6 · Ejercicio de hoy

Hazlo una vez hoy con lo que sea (una nota, un JSON, una biblioteca):
1. Respaldo: ______
2. Restauración: ______
3. Cuadra: sí/no
4. Si no: qué faltó ______

---

# La Bandita 204 · Migrar de una app a otra sin perder la biblioteca

*Cambiar de lector es normal. Perder años de historial, no. Este es el orden que no falla.*

---

## 1 · El orden (no lo cambies)

1. **Respaldo completo en la vieja** (y anótalo: tamaño, fecha).
2. **Comprueba que la nueva importa ese formato** (su documentación o una prueba).
3. **Instala la nueva al lado** (si el paquete es distinto).
4. **Importa** en la nueva.
5. **Verifica** con números (series, capítulos, categorías).
6. **Usa la nueva una semana.**
7. **Solo entonces** desinstala la vieja (o guárdala).

## 2 · Qué se pierde casi siempre

- Campos propios de la app vieja (ajustes internos).
- Extensiones y fuentes instaladas (se reinstalan).
- Cache y descargas (a veces quedan en carpetas).
- Historial de fechas exactas (según formato).

## 3 · Qué se puede conservar

- Biblioteca, estado, capítulos leídos (formatos estándar).
- Categorías y marcadores (según formato).
- Descargas: copiando la carpeta de la app vieja, si la nueva usa la misma estructura.

## 4 · Las trampas

- Desinstalar antes de verificar.
- Importar dos veces (duplicados).
- Mezclar respaldos de versiones distintas.
- Suponer que el mismo nombre de formato = mismo contenido.

## 5 · En esta casa (medido)

- Los formatos de respaldo varían: `.tachibk` (protobuf), JSON/ZIP (Kototoro/Usagi), y el `applicationId` importa para convivir.
- Los issues propios lo miden: 156 campos de backup con `@SerialName` heredados que no se deben romper.
- Un respaldo de 200 MB puede matar la app al validarse (OOM medido): trocéalo si puedes.

## 6 · Ejercicio de hoy

Antes de migrar:
1. App vieja: ______ 2. Nueva: ______ 3. Formato: ______
4. Series ahora: ______ 5. Tras importar: ______

---

# La Bandita 205 · Una biblioteca enorme (40.000–100.000 entradas)

*Con miles de series, la app deja de ser «una app» y se vuelve una base de datos con pantalla. Estos son los cuellos de botella reales y qué pedir.*

---

## 1 · Los cuatro cuellos

1. **Consultas sin índice**: cada apertura de pantalla recorre toda la tabla.
2. **Memoria**: cargar la lista entera en imágenes.
3. **Respaldos gigantes**: el OOM ya medido.
4. **Actualizaciones masivas**: una por una en el hilo principal.

## 2 · Los números de la casa

- Al corte del 2026-12-31: ShinKu tiene 1.646 `.kt`; AniZen, 1.508 en `src/main` y 22 en `src/test`; búsquedas de issues abiertas (excluyen PR): AniZen 59, ShinKu 13.
- Un respaldo grande puede agotar un heap de 512 MB (medido).
- El decodificador de páginas trocea en bandas de ~4 MB (medido en el #75).

## 3 · Qué pedir a la app (como usuario)

- Que abra rápido con la biblioteca llena.
- Que los respaldos no la maten (streaming).
- Que la actualización de extensiones no congele la pantalla.
- Que fusione duplicados sin preguntar mal.

## 4 · Qué pedir al desarrollador (como tester)

- Medir con 50.000: arranque, apertura de serie, búsqueda, respaldo.
- Índices en las consultas de lista.
- Paginación de la biblioteca en pantalla.
- Trabajo pesado fuera del hilo principal.

## 5 · Las trampas

- Juzgar la app con 10 series y culparla con 50.000.
- Comprar un teléfono «mejor» cuando el problema era una caché de 483 MB.
- Usar respaldos enormes sin comprobar el espacio.

## 6 · Ejercicio de hoy

1. Tus series hoy: ______
2. Tiempo de apertura de la app (cronométralo): ______ s
3. Si tienes más de 1.000: ¿tarda más que con 100? ______

---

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

---



**Lector de manga/cómic:** ShinKu es una opción Android que puedes evaluar por compatibilidad con CBZ e imágenes y por sus opciones de exportación. Confirma soporte y permisos en su repositorio antes de mover archivos; conserva el respaldo explicado arriba.
# La Bandita 207 · Cuando un archivo está corrupto (y qué hacer)

*Un respaldo que no abre, un ZIP roto, un CBZ con una página en gris. Casi siempre hay algo que salvar y un método para saberlo.*

## 1 · Primero: ¿está corrupto?
```bash
unzip -t archivo.zip > /dev/null && echo íntegro || echo roto
sha256sum archivo.zip        # comparar con el publicado
file archivo.zip            # ¿es lo que dice ser?
```

## 2 · Los grados de corrupción
- **Truncado** (se cortó a mitad): el ZIP suele abrir parte. `unzip -FF` o `zip -FF`.
- **Bytes cambiados**: puede fallar una entrada; el resto sigue.
- **Cabecera dañada**: casi perdido, salvo que tengas otra copia.

## 3 · Intentar reparar (ZIP/CBZ)
```bash
zip -FF roto.zip --out reparado.zip
unzip -l reparado.zip | head
```
Se pierden las entradas dañadas; se conservan las sanas.

## 4 · Si es una imagen
- Reabrir con otra app (a veces es el lector).
- `ffmpeg -i rota.jpg fija.jpg` puede recomponer.
- Si el hash no coincide con el original: está cambiada.

## 5 · Lo importante: ¿tienes otra copia?
El mejor arreglo no es la herramienta: es el respaldo 3-2-1 (parte 201). Un archivo corrupto con respaldo es un fichero que restaurar; sin respaldo, una pérdida.

## 6 · En esta casa (medido)
- Un tarball truncado por timeout (78 MB de 267): se detectó por tamaño contra la API y se volvió a bajar.
- Un JSONL a medio escribir: las líneas inválidas se descartan y el resto sigue (en la sonda).
- El zip del archivo: 19.289 entradas verificadas con unzip -t.

## 7 · Ejercicio de hoy
1. Archivo a comprobar: ______
2. `unzip -t` / `sha256sum`: ______
3. ¿Tienes copia? ______

---

# La Bandita 208 · Inventario de tu biblioteca (con hash y fecha)

*Lo que no está inventariado no se sabe si está. Un inventario simple te dice qué tienes, cuánto pesa y si algo cambió.*

## 1 · Generarlo
```bash
cd "$HOME/biblioteca"
find . -type f -exec sha256sum {} + | sort > "$HOME/inventario-$(date -u +%F).txt"
wc -l "$HOME/inventario-"*.txt | tail -1
du -sh .
```

## 2 · Qué te dice
- Cuántos ficheros y su huella: si un día cambia uno, se nota.
- Cuánto pesa: espacio real.
- Qué falta: comparado con el inventario anterior (`comm -23 viejo nuevo`).

## 3 · Comparar dos inventarios
```bash
comm -23 inventario-viejo.txt inventario-nuevo.txt   # borrados o cambiados
comm -13 inventario-viejo.txt inventario-nuevo.txt   # nuevos
```

## 4 · En esta casa (medido)
- La armería: MANIFIESTO.sha256 por carpeta de copias (8/8 OK tras sincronizar).
- El sello de la-bandita: 14.538 archivos encadenados al lote anterior.
- El espejo: estado por repo con fecha de lectura.

## 5 · Las trampas
- Inventariar con el teléfono escribiendo (cambia a mitad).
- Guardar el inventario dentro de la carpeta inventariada (se incluye a sí mismo).
- No fecharlo.
- Borrar sin comparar.

## 6 · Ejercicio de hoy
1. Genera tu inventario: ______ ficheros
2. Tamaño total: ______
3. Algo que borrarías con la lista delante: ______

---

# La Bandita 209 · Automatizar tu respaldo (un script de 20 líneas)

*Un respaldo manual se olvida. Uno automático, con verificación, es el que de verdad te salva.*

## 1 · El script
```bash
#!/bin/bash
set -euo pipefail
ORIGEN="$HOME/biblioteca"
DESTINO="$HOME/respaldos"
FECHA=$(date -u +%F)
mkdir -p "$DESTINO"
Z="$DESTINO/biblioteca-$FECHA.zip"
[ -f "$Z" ] && { echo "ya existe $Z"; exit 0; }
zip -q -r "$Z" "$ORIGEN"
unzip -t "$Z" > /dev/null || { echo "ZIP ROTO: no se conserva"; rm -f "$Z"; exit 1; }
sha256sum "$Z" >> "$DESTINO/sumas-$FECHA.txt"
# conserva los 7 últimos
ls -1t "$DESTINO"/biblioteca-*.zip | tail -n +8 | xargs -r rm -v
echo "OK $Z ($(du -h "$Z" | cut -f1))"
```

## 2 · Por qué está bien hecho
- `set -euo pipefail`: falla en voz alta.
- No sobrescribe: si ya existe, sale.
- **Verifica** con `unzip -t` antes de dar por bueno.
- Guarda la huella (sha256) con fecha.
- Rota: no llena el disco.

## 3 · Programarlo
- En Linux: `crontab -e` → `0 3 * * * /ruta/respaldo.sh`.
- En Android/este entorno: no hay cron; se ejecuta al inicio de sesión (o desde `retomar.sh`).
- En GitHub Actions: un workflow diario.

## 4 · Las trampas
- Confiar en que «el script corre solo» sin mirar el log.
- No probar la restauración nunca (parte 203).
- Rotar demasiado pronto (borrar el bueno antes de hacer el nuevo).
- Guardar solo en el mismo teléfono.

## 5 · En esta casa (medido)
- El backup del taller: zip 92 MB, 19.289 entradas, `unzip -t` OK, sha256 guardado.
- El clon git: segunda copia independiente.
- La regla: el respaldo se lee de vuelta.

## 6 · Ejercicio de hoy
Adapta el script a una carpeta tuya, ejecútalo y anota:
1. Tamaño: ______ 2. unzip -t: ______ 3. sha256: ______

---

# La Bandita 210 · 3-2-1 en la práctica (con números)

*La regla 3-2-1 suena abstracta: 3 copias, 2 soportes, 1 fuera. Con números y ejemplos deja de ser un eslogan.*

## 1 · Tus copias, contadas
- Copia 1: el original (el teléfono).
- Copia 2: un disco o tarjeta (o el PC).
- Copia 3: la nube (o un disco en otra casa).

3 copias, 2 tipos de soporte (no dos copias en el mismo teléfono), 1 fuera de casa.

## 2 · Ejemplo concreto de la casa
| Copia | Dónde | Qué |
|---|---|---|
| 1 | el teléfono | la biblioteca viva |
| 2 | `~/respaldos` (zip + sha256) | el archivo y la guía |
| 3 | el repo GitHub privado/público | los textos versionados |

La 1 y la 2 están en el mismo aparato: por eso la 3 (el repo remoto) es la que hace la regla completa. Un apagón no quita GitHub.

## 3 · Qué NO cuenta como copia
- Dos carpetas en el mismo disco.
- Un respaldo que no se puede restaurar.
- «Sincronizar» la misma carpeta (si borras, se borra).

## 4 · Cuándo probar
- Una vez al mes: restaurar algo (parte 203).
- Tras cada cambio grande de la biblioteca.
- Antes de borrar o migrar (siempre).

## 5 · En esta casa (medido)
- zip del archivo (92 MB, 19.289 entradas, sha256) + clon git + repo remoto: tres copias y una fuera.
- Antes de tocar nada del archivo viejo, se verificó el respaldo.

## 6 · Ejercicio de hoy
Dibuja tus tres copias:
1. ______ 2. ______ 3. ______
¿Están en dos soportes? ¿Una fuera de casa? Si no, ¿cuál te falta?

---

# La Bandita 211 · Leer en cualquier dispositivo (sin atarte)

*Tu biblioteca y tus marcadores deberían seguirte al teléfono nuevo, a la tableta o al ordenador. Esto explica qué sí viaja y qué no.

## 1 · Qué viaja bien
- Archivos (CBZ, PDF, imágenes): copiándolos.
- Respaldos estándar (protobuf/JSON): entre apps compatibles.
- Rastreadores (AniList/MAL): tu progreso público.
- Texto y notas: en la nube que elijas.

## 2 · Qué no viaja
- Descargas internas de una app (su carpeta privada), sin copiarlas.
- Ajustes no exportados.
- Cachés (no hace falta).

## 3 · El plan sin ataduras
1. Biblioteca en formato estándar + archivos originales.
2. Respaldo cifrado en tu nube (parte 201).
3. Progreso también en un rastreador (opcional).
4. Una app nueva: importar y verificar.

## 4 · Las trampas
- Depender de una sola app (si muere, ¿qué queda?).
- Formatos raros sin exportación.
- Copiar solo la base de datos sin su clave.

## 5 · En esta casa (medido)
- Los respaldos entre apps compatibles existen pero con pérdidas declaradas (Kotatsu, Usagi, Kototoro).
- El formato `.tachibk` es de la familia Tachiyomi; JSON/ZIP de otras.
- applicationId distinto = dos apps instaladas al lado (parte 30).

## 6 · Ejercicio de hoy
1. App actual: ______ 2. ¿Exporta todo? ______
3. Dónde guardas la copia: ______ 4. La has probado en otra app: ______

---

# La Bandita 212 · Compartir tu biblioteca (con cuidado)

*Prestar un manga a un amigo es normal; compartir tu cuenta o tu carpeta entera, no. Esto separa lo uno de lo otro.*

## 1 · Qué se puede compartir
- Un fichero suelto (un capítulo) que sea tuyo o libre.
- Una lista de recomendaciones (no los archivos).
- Un respaldo **tuyo** en un dispositivo de confianza.
- Extensiones abiertas (sus repositorios públicos).

## 2 · Qué NO se comparte
- Tu cuenta de rastreador (es tuya: puede pausarse de un dispositivo).
- Tu biblioteca entera con cuentas y tokens (se filtra sin querer).
- Obras con derechos (compartir copias no autorizadas no es legal).
- Datos personales en capturas (nombres, correos, ubicación).

## 3 · Pasar un capítulo suelto
1. Comprueba que es legal (libre, tuyo o con permiso).
2. Quita metadatos si lleva datos personales (parte 198).
3. Envíalo por un canal que espere: el tamaño importa.
4. Di qué es (título, autor) para que el otro decida.

## 4 · Respaldar para otro dispositivo TUYO
- Cifrado (parte 202).
- Contraseña por otro canal (no junto al archivo).
- Restaurar y verificar (parte 203).

## 5 · Las trampas
- Compartir la carpeta de la app con tokens dentro.
- Mandar un ZIP sin contraseña a un chat público.
- Publicar un respaldo con tu nombre completo dentro.
- Instalar extensiones de un repo desconocido «de un amigo».

## 6 · En esta casa (medido)
- Los tokens viven fuera de los repos, con permisos 600/700, y nunca se imprimen.
- Un respaldo se lee de vuelta antes de declararlo hecho.
- Las extensiones son código de terceros: se evalúan como cualquier app (parte 89).

## 7 · Ejercicio de hoy
Antes de compartir algo hoy:
1. ¿Es legal lo que comparto? ______
2. ¿Lleva datos míos? ______
3. ¿Lo cifro? ______
4. ¿Lo he probado al recibirlo? ______

---

# La Bandita 213 · Mantener la biblioteca viva (rutina mensual de 30 minutos)

*Una biblioteca se mantiene como un jardín: poco y a menudo. Treinta minutos al mes evitan la tarde perdida.*

## 1 · La rutina (30 min)

1. **Respaldo del mes** (5 min): ejecuta el script (parte 209) y lee la salida.
2. **Restauración de prueba** (10 min): restaura en un dispositivo o carpeta limpia (parte 203) y compara números.
3. **Limpieza de duplicados** (5 min): hash (parte 200) y revisa antes de borrar.
4. **Actualizar apps** (5 min): lee qué cambia; no en automático sin respaldo.
5. **Inventario** (5 min): hash nuevo y compara con el del mes pasado (parte 208).

## 2 · Las señales de alarma
- El respaldo pesa menos que el mes pasado (¿se perdió algo?).
- Más de X duplicados nuevos en un mes (¿la app guarda dos veces?).
- Un error nuevo en el log al abrir.
- Una app sin actualizar hace meses (¿viva?, parte 17).

## 3 · Qué anotar
```
2026-12-15 · respaldo 92 MB OK · restauración: 350 series (antes 350) · duplicados: 12 → 3
```

Una línea al mes: en un año sabes exactamente cómo evolucionó tu biblioteca.

## 4 · En esta casa (medido)
- El archivo: respaldo verificado (19.289 entradas), clon git y sha256.
- La guía: versiones con fecha y validadores.
- El taller: retomar.sh al volver de cada pausa (verifica entorno y publicaciones).

## 5 · Las trampas
- Hacerlo «cuando haga falta» (nunca).
- Correr todo en una noche agotado.
- No anotar el resultado.
- Borrar sin revisar.

## 6 · Ejercicio de hoy
Agenda el día 1 de cada mes: «rutina de biblioteca». Pon una alarma ahora (es el único paso que falla).

---

# La Bandita 214 · Tu biblioteca, para siempre (el resumen)

*Cierre de la publicación: todo lo aprendido en una página que puedes releer en cinco minutos.*

## 1 · Los cinco mandamientos
1. **El original no se borra** (se convierte aparte).
2. **3-2-1**: tres copias, dos soportes, una fuera.
3. **El respaldo se prueba** (restaurar, con números).
4. **Cifra lo que sale** (y guarda la llave aparte).
5. **Anota**: una línea al mes con fecha y tamaño.

## 2 · El kit mínimo
- Un script de respaldo con verificación (parte 209).
- Un lugar fuera (nube o disco) (parte 201).
- Un inventario con hash (parte 208).
- Una rutina mensual (parte 213).

## 3 · La tabla de decisiones
| Situación | Haz |
|---|---|
| Voy a migrar de app | respaldo → instalar al lado → importar → verificar |
| Voy a borrar algo | hash + comparar + copia |
| Archivo raro | revisar antes de usar |
| Fichero corrupto | otra copia primero, reparar después |
| Compartir | legal, cifrado, sin datos personales |
| Nube | copia, no la única |

## 4 · Lo que esta serie midió
- 11 publicaciones de la guía, 10 completas en rango y la 06 declarada corta por falta de hechos.
- Todas con el molde (13 comprobaciones) y el comprobante de contenido.
- 267+ ficheros en el repo de la guía, leídos de vuelta al subir.

## 5 · La última regla
La biblioteca no se pierde por el desastre: se pierde por lo pequeño sin hacer (una copia, una fecha, una prueba). Haz lo pequeño hoy.

## 6 · Nota final de la serie

Esta biblioteca no es solo una carpeta: es tu memoria de lectura, tus marcadores, tus años. Cuidarla es una tarea pequeña y repetida: un respaldo, una fecha, una prueba.

Con eso, está a salvo de casi todo. Y si un día se pierde, la parte 217 tiene el plan de rescate: no borres, busca el respaldo, verifica los números y solo entonces decide.

Y una última cosa: este documento no es el final, es el principio de una costumbre. La biblioteca que se cuida una vez al mes dura más que cualquier app que la lea, y la costumbre de cuidarla es lo único que viaja contigo cuando cambias de teléfono.

Hoy, con esto, empieza.

---

# La Bandita 215 · Leer sin conexión (modo avión y viajes)

*Parte de tener biblioteca es poder leer donde no hay red: en el metro, en el avión, en el monte. Prepararse antes es todo.*

## 1 · Antes de salir
1. Descarga lo que vas a leer (capítulos completos).
2. Abre cada uno una vez con red (algunas apps cargan la portada al abrir).
3. Comprueba el modo avión: que siga leyendo.
4. Respaldo rápido (por si el viaje incluye accidentes).

## 2 · Qué suele fallar sin red
- Extensiones que necesitan el sitio (no hay capítulos nuevos).
- Carátulas que no se cachearon.
- Rastreadores (sin sincronizar; no pasa nada).
- Comentarios y comunidad (no cargan).
- Actualizaciones (mejor no).

## 3 · Qué sí funciona
- Capítulos descargados.
- Biblioteca local e historial.
- Marcadores y notas.
- Ajustes del lector.

## 4 · En un viaje largo
- Descarga el doble de lo que crees que leerás.
- Baja la calidad si el almacenamiento aprieta.
- Lleva un respaldo en la nube antes de irte.

## 5 · Las trampas
- Confiar en «streaming» sin red (no hay).
- Descargar solo la portada.
- Salir sin cargar el teléfono (obvio, pero pasa).

## 6 · En esta casa (medido)
- El modo avión se probó con la app de lectura: los capítulos descargados se leen sin red.
- La verificación de enlaces usa red: sin ella se declara «sin medir», no «muerto» (parte 170).

## 7 · Ejercicio de hoy
Antes de tu próximo viaje sin red:
1. Capítulos descargados: ______
2. Probados en modo avión: sí/no
3. Respaldo hecho: sí/no

---

# La Bandita 216 · Elegir lector: los criterios finales

*Has visto formatos, respaldos, duplicados y rutinas. Con todo eso, la decisión final en una tabla.*

## 1. Los siete criterios (con peso)
| Criterio | Peso | Cómo se mide |
|---|---|---|
| Lee tus formatos | alto | abre tu biblioteca real |
| Respaldos estándar | alto | exporta/importa hoy |
| Activo (hoy) | alto | último push, issues |
| Sin permisos raros | medio | manifest |
| Rápido con 10.000 | medio | tu cronómetro |
| Fuentes que usas | medio | su catálogo hoy |
| Comunidad | bajo | dónde preguntar |

## 2. La tabla de bolsillo
```
                    A     B
formatos            _     _
respaldos           _     _
activo              _     _
permisos            _     _
rápido              _     _
fuentes             _     _
comunidad           _     _
TOTAL               _     _
```

## 3. La regla de oro
Si dos empatan: la que exporte tus datos y sea open source. Esas dos no se negocian (te atan o te liberan).

## 4. Antes de decidir
- Instálala al lado si puedes (parte 30).
- Importa tu respaldo (parte 204).
- Úsala una semana.
- Solo entonces borra la otra.

## 5. En esta casa (medido)
- AniZen, ShinKu, Kototoro y kisara se audit-an con criterios, no con estrellas.
- El veredicto de AniZen: vivo y bien documentado, débil en pruebas (0 de 6 workflows las ejecutan).
- Kisara: inestable por R8 en beta/estable (documentado por el propio proyecto).

## 6. Ejercicio de hoy
Rellena la tabla con dos lectores que tengas o conozcas y decide:
1. Ganador por números: ______
2. ¿Cambiarías? ______
3. Primer paso seguro: ______

---

# La Bandita 217 · Emergencia: «mi biblioteca desapareció»

*El susto más grande: abres la app y no hay nada. Casi siempre se recupera. Estos son los pasos, en orden, sin hacer nada irreversible.*

## 1 · Primero: no hagas nada que borre
- No desinstales.
- No borres datos de la app.
- No la actualices ahora mismo.

## 2 · Comprueba lo básico
1. ¿Estás en el perfil/usuario correcto de la app?
2. ¿Cambió la app (actualización) justo antes?
3. ¿Es una categoría oculta o un filtro activo («solo leídos», «búsqueda vacía»)?
4. ¿Cambiaste de almacenamiento (SD) o de carpeta?

## 3 · Recupera con respaldo (el camino bueno)
1. Busca tu último respaldo (zip/tachibk/JSON) y su fecha.
2. Ajustes → Datos → Restaurar → elige el archivo.
3. Verifica los números (series, capítulos, categorías).
4. Si falla: prueba uno anterior (a veces el último está a medias).

## 4 · Si no hay respaldo
- Mira si la app guarda copias automáticas (muchas sí, en su carpeta).
- Revisa la carpeta de la app (con permisos) por ficheros .bak, .db, .zip.
- ¿Tienes la app en otro dispositivo con rastreador sincronizado? Importa desde el rastreador.
- Último recurso: recuperar la base de datos (sqlite) con herramientas de recuperación, si no está corrupta.

## 5 · Lo que NO se debe hacer
- Restaurar el respaldo de OTRA app esperando que funcione (a veces, pero puede mezclar).
- Instalar encima otra versión sin respaldo.
- Asumir «se borró todo» sin mirar carpeta y rastreador.

## 6 · Después: prevenir
- Respaldo automático mensual (parte 209).
- Restauración probada (parte 203).
- Progreso también en un rastreador (parte 28).

## 7 · En esta casa (medido)
- Un respaldo grande puede matar la app al restaurarse (OOM): usa respaldos más pequeños o una versión con streaming.
- Se comprobó que restaurar un respaldo entre apps compatibles funciona, con pérdidas declaradas.
- Los formatos más comunes: .tachibk (protobuf), JSON/ZIP.

## 8 · Ejercicio de hoy
Simula el susto (en una copia):
1. Copia tu biblioteca a un sitio seguro.
2. Borra un registro de prueba.
3. Restaura del respaldo.
4. Verifica que volvió.
Ese simulacro, hecho hoy, vale por mil tranquilidades mañana.

## 9 · Preguntas del susto

**¿Y si el respaldo también falla?**
Prueba con uno anterior: los respaldos se corrompen a veces y por eso se guardan varios. Si ninguno abre, recupera la base de datos de la app (con ayuda de alguien técnico) antes de desinstalar.

**¿La desinstalación arregla algo?**
Casi nunca: borra los datos que quieres recuperar. Solo después de tener todo importado.

**¿Cuánto tarda en recuperarse?**
Un respaldo normal, minutos. Si la app se cierra al restaurar (memoria), trocea o usa otra versión.

**¿Pierdo las descargas?**
Depende: suelen vivir en otra carpeta. Respáldalas aparte antes de tocar nada.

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
- syncthing.net (sincronización propia, citada en la parte de nube)

---

—¿Y si pierdo el teléfono?
—Si tienes la copia fuera, pierdes el teléfono; si no, pierdes la biblioteca.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: lo que no tiene copia no está guardado: está prestado.

---

**Nota del corte (15-dic):** duodécima publicación, abierta; crece hasta el rango de la casa.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 12 · Tu biblioteca, para siempre
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 12 · Tu biblioteca, para siempre
- 💾 **almacenamiento** · 1 vez/veces · primera vez en: Publicación 12 · Tu biblioteca, para siempre
- ✅ **comprobado o hecho** · 1 vez/veces · primera vez en: Publicación 12 · Tu biblioteca, para siempre
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 12 · Tu biblioteca, para siempre
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 12 · Tu biblioteca, para siempre
- 🧾 **constancia o recibo** · 1 vez/veces · primera vez en: 🧾 Lo que se probó
- ⚖️ **veredicto** · 1 vez/veces · primera vez en: ⚖️ Veredicto
- 🕳️ **hueco declarado** · 1 vez/veces · primera vez en: 🕳️ Huecos declarados
- 🔁 **actualización o repetición** · 1 vez/veces · primera vez en: 🔁 Actualización

Este índice se genera del texto de la pieza (`anotar_emojis.py`): no se copia de otra lista.


**Nota de la versión privada (15-dic):** 1 enlace(s) se citan por nombre por no ser fuente oficial; la lista completa está en la versión pública.

## Cobertura de formatos de lectura y video: manga, manhwa, manhua, doujinshi, comics, novelas ligeras, novelas visuales, anime, donghua, series, películas, doramas, +18 (animado y real)

Esta pieza **cuenta paquetes en español por sede, no formatos**: el índice de cada sede declara idioma (o nombre de idioma), no el formato de la obra. La distinción de formato se anota **solo cuando el propio índice o el nombre del paquete/fuente la declaran**, con la misma vara que el tipo de fuente: es una anotación de esta casa, no una certificación.

| Categoría | ¿Qué cubre en esta pieza? | Dónde se ficha | Nota metodológica |
|---|---|---|---|
| **Manga** | Obras de historieta japonesa (shonen, seinen, shojo, josei, kodomo, 4-koma, etc.) | Tabla manga (público, META, PRIVADA) | Formato genérico del catálogo; se anota **(manga)** solo cuando el nombre del paquete lo sugiere o el índice lo declara. |
| **Manhwa** | Historieta coreana (webtoon vertical, formato tradicional) | No declarado por ningún paquete en español al corte | Hueco: ningún paquete de la pieza declara *manhwa* en su nombre ni en `language`. Quien lo busque debe revisar la lista de fuentes de cada paquete. |
| **Manhua** | Historieta china | SamuraiScan (`manhuaonline`) | Único caso con **(manhua)** explícito en el nombre del paquete. |
| **Doujinshi** | Comics de aficionados, obras derivadas, fan-works (incl. adulto) | E-Hentai, Hitomi (sede menor Cursed) | Anotado **(doujinshi)** + contenido adulto declarado. No certifica autoría ni legalidad. |
| **Comics** | Cómics occidentales, indie, formato página | Mangas Sin Censura, Lector Hentai, orígenes MangaDex | Sin declarar salvo lo que diga el índice; **doujinshi son comics de aficionados** por definición. |
| **Novelas ligeras (LN)** | Texto fluido con ilustraciones, típicamente serializado | Tabla novelas (público, META, PRIVADA) | Índice LNReader no declara formato por plugin; se infiere del nombre del plugin. |
| **Novelas visuales (VN)** | Texto + imágenes + decisiones (ren'ai, ADV, NVL) | No hay plugins específicos declarados en español | Hueco: ningún plugin de novela declara *visual novel* en su identificador. |
| **Anime** | Animación japonesa (TV, OVA, ONA, película, especial) | Tabla anime (público, META, PRIVADA) | 45 paquetes dedicados `.es.` en Project Nox; formato implícito en `animeextension`. |
| **Donghua** | Animación china | MundoDonghua | Anotado **(fansub)** por ser animación; índice no distingue donghua vs anime. |
| **Series / Películas** | Video live-action, cine, TV general | Cine24h, CineCalidad, Cuevana, PelisPlusHD, etc. | Anotados **(agregador)** por ser video no-animado genérico. |
| **Doramas** | Drama live-action asiático (K-drama, J-drama, C-drama) | AsiaLiveAction, Doramasflix, Doramasyt, EnNovelas, Pandrama | Anotados **(agregador)**; no hay fansub dedicado en la pieza. |
| **+18 Animado** | Hentai, ecchi, animación adulta | Hentaijk, Hentaila, HentaiTk, Samato's Den, TioanimeH, VeoHentai | Anotados **(fansub)** + contenido adulto declarado. |
| **+18 Real** | Video adulto live-action | LocoPelis, MhdFlix, Latanime (parcial) | Anotados **(agregador)** + contenido adulto declarado. |

**Principios de esta casa:**
1. **Formato ≠ procedencia ≠ autorización.** La anotación de formato (ej. *manhua*) no certifica la región de la obra ni su licencia. Un paquete puede traer manhua chino traducido por un fansub español y publicarse en una sede sin licencia.
2. **Evidencia del índice.** Solo se anota lo que el índice declara (`language`, nombre de paquete, `content_type` si existe) o lo que el nombre del paquete/fuente hace explícito. La ausencia es un **hueco declarado**, no una afirmación negativa.
3. **Separación de columnas.** El formato se anota aparte del **tipo de fuente** (oficial/fansub/scanlation/agregador) y del **contenido adulto**, porque cada pregunta tiene su propia evidencia en el índice.
4. **Manhwa pendiente.** Al corte, **ningún paquete en español declara *manhwa* ni *webtoon coreano***. Quien lo busque debe inspeccionar la lista de fuentes de cada paquete o recurrir a lectores especializados (ej. Neko para MangaDex, que sí trae manhwa).
5. **Novelas visuales.** El catálogo LNReader no distingue LN de VN en sus plugins; se ficha todo como novela ligera salvo que el nombre del plugin declare *visual novel* (ninguno lo hace hoy).

## Censo del Proyecto Nox — Extensiones en español

**Corte:** 1 de enero de 2027, 07:45 AST · **Fuentes:** índices del día de ProjectNox-org (manga-extensoes, anime-extensoes, novel-extensoes).

### Resumen global
- Total en español, todos los índices de ProjectNox-org: manga **152** + anime **45** + novela **25** = **222**.
- Dedicadas (.es.): manga 143, anime 45, novela 25 → **213**
- Alcance general (.all.): manga 9, anime 0, novela 0 → **9**
- Adulto (nsfw=1): manga 37, anime 10, novela 0 → **47**
- Versiones: manga 1.6.0 a 1.6.9 · anime 16.115 a 16.86 · novela 1.0.0 a 2.5.0
- Idiomas de fuentes manga: es (155), en (7), pt-BR (5), fr (2), tr (1), ru (1), de (1), th (1). Anime: es (46). Novelas: Español (25).
- Fuentes por entrada (manga): mínimo 1, máximo 5, media 1.1.

Ver detalle completo por extensión en `25-censo-project-nox-espanol.md`.
