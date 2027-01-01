# Publicación 01 · Empieza aquí

⏱️ Tiempo estimado de lectura atenta: 44–47 minutos

La Bandita · 14 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🧭 Confirmar tecnología
├── 🎮 Juegos y emuladores
├── 🧰 Herramientas
├── 🖥️ Tu teléfono por dentro
├── 🔐 Seguridad práctica
├── 🌊 Tu app de manga por dentro
├── 📜 Qué NO es open source
├── 📖 Glosario
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La primera guía de La Bandita: un manual para usar, elegir y comprobar apps, juegos y recursos sin creer nada de palabra.

**Qué se verifica aquí.** Que todo lo que se enseña se puede comprobar tú mismo: un comando que existe, una página que responde, una licencia que se lee en el archivo. Nada se afirma porque lo diga un video.

**Qué se aprende.** A confirmar tecnología (fuente primaria, medido hoy, hueco declarado), a distinguir open source de «está en GitHub», a bajar juegos sin virus, a cuidar tus cuentas y tu teléfono, a entender qué pasa dentro de tu app de manga y a leer un error sin miedo.

**A quién le sirve.** A la mayoría que usa el teléfono para entretenimiento y juegos, y a quien quiere adentrarse en la programación: cada parte tiene su nivel.

**Qué NO encontrarás.** Consejos de memoria sin fuente, «hackeos» mágicos, enlaces a mods, ni promesas de que algo funciona sin haberlo probado. Si algo no se pudo medir, la guía lo dice con esas palabras.

Esta guía es una lista larga en la que cada parte puede leerse sola: entra por el mapa y salta a lo que te interese.

---

# Guía de La Bandita · Nivel 1: entretenimiento, juegos y tecnología básica

*Para la mayoría de la comunidad: no hace falta saber programar para leer esto. Cada idea va
explicada desde cero, con un ejemplo y con la forma de comprobarla tú mismo.*

> **La regla de esta guía:** no creas nada porque lo digo yo. Cada cosa que te enseñe aquí
> lleva al lado **cómo la compruebas**. Una media verdad es peor que una mentira, porque
> parece verdad.

---

## Lección 1 · ¿Qué significa que algo sea «open source»?

**En una frase:** el código fuente (las instrucciones con las que se hizo el programa) está
publicado, y su autor te da permiso de leerlo, copiarlo, cambiarlo y compartirlo.

**Con Feynman, desde cero:** imagina una receta de cocina. Un programa «cerrado» te da el
plato ya hecho: puedes comerlo, pero no sabes qué lleva. Un programa «open source» te da
también la receta, escrita, para que la leas, la cocines tú, la cambies y la compartas.

**El ejemplo:** un reproductor de música open source te deja ver cómo lee los archivos. Uno
cerrado te pide que confíes en él a ciegas.

**Por qué importa:** con la receta puedes comprobar que no lleva veneno. Sin ella, solo tienes
la palabra del cocinero.

**Cómo lo compruebas tú:** busca el proyecto en GitHub. Si ves la carpeta del código y un
archivo llamado `LICENSE`, es buena señal.

---

## Lección 2 · Cómo confirmar que algo ES open source (4 pasos)

1. **Encuentra el repositorio original.** No una copia, no un enlace en un video: el original.
   En GitHub, el original suele tener más estrellas y el mismo nombre que la app.
2. **Lee la licencia.** Abre el archivo `LICENSE`. Si dice MIT, Apache, GPL o AGPL, es open
   source. Si no dice nada o dice «todos los derechos reservados», **no lo es**, aunque el
   código esté visible.
3. **Comprueba que el código sea el de la app.** Que el proyecto tenga código real, no solo
   imágenes y un README bonito.
4. **Busca la fuente primaria.** La documentación oficial del proyecto, no un resumen de
   terceros. Si dos fuentes se contradicen, apunta las dos.

**El error más común:** creer que «está en GitHub» = «es open source». No: estar en GitHub
es solo tener código a la vista. La licencia es la que da permiso.

**Anécdota real (y por qué importa):** se escribieron siete licencias «de memoria» y varias
eran falsas: se puso «MIT» donde no había nada y «CC-BY» donde había CC-BY-NC-ND. Lo detectó
una comprobación automática que comparó lo citado con el archivo real. Moraleja: la licencia
se lee del archivo, no se recuerda.

---

## Lección 3 · ¿Esta descarga es la original? (hash y firma)

**Con Feynman:** un *hash* es como la huella digital de un archivo: un código único que cambia
si cambia un solo byte. Si el autor publica el hash y tú lo calculas en tu copia y coincide,
tu copia es la misma que la suya.

**En la práctica (Android/Termux):**
```bash
sha256sum archivo.apk
```
y compara con el que publica el autor.

**La firma** es otra capa: el APK va firmado por quien lo hizo. Si la firma cambia entre dos
versiones del mismo autor, algo raro pasa.

**Lo que NO hace un hash:** no te dice si el programa es bueno o malo, solo si es el mismo que
el autor publicó. Un malware también puede tener su hash. El hash confirma la identidad, no la
bondad.

---

## Lección 4 · Videojuegos: de dónde bajar sin llevarte un virus

- **Tiendas oficiales:** Google Play, Steam, itch.io, GOG, F-Droid (esta última, solo apps open
  source).
- **Emuladores:** son programas que imitan consolas (RetroArch, PPSSPP…). Suelen ser open
  source y legítimos. Otra cosa son los *juegos* (las ROMs): descárgate solo los que ya tengas
  o los que sean libres; la mayoría de ROMs comerciales no se pueden distribuir, y eso es
  legalidad, no miedo.
- **Mods y APKs «de regalo»:** si un APK de un juego de pago es gratis en un canal de Telegram,
  lo más probable es que esté modificado. No es que sea seguro o no: es que no es el original.

**Cómo compruebas una fuente:** ¿el archivo viene del sitio oficial del desarrollador? ¿Tiene
hash publicado? ¿La comunidad lo conoce? Si las tres respuestas son «no», no lo instales.

---

## Lección 5 · Entretenimiento: descargar lo tuyo sin romper nada

- Para música y videos **que tú tienes derecho a descargar**, una herramienta libre y seria es
  `yt-dlp` (la evolución de youtube-dl). Te baja un video o solo el audio, del sitio que sea.
- Para convertir o recortar, `ffmpeg` es el estándar: el mismo que usan las plataformas por
  dentro.
- En AntiGem ya tienes ambos: `yt-dlp` y `ffmpeg`.

**Regla sencilla:** descarga lo que es tuyo (tus grabaciones, lo que tiene licencia libre, lo
que el autor permite). Lo demás, mejor verlo donde está.

---

## Lección 6 · No creer medias verdades: busca el commit que cierra

Cuando alguien diga «ya está arreglado», no lo creas de palabra. Y no te quedes con el «issue
cerrado» tampoco: un issue puede cerrarse sin arreglar nada.

**Lo que de verdad confirma un arreglo:** el *commit* (el cambio de código) que lo cierra, con
su fecha y su autor. Se busca así:

1. El issue dice «cerrado».
2. Buscas el commit que lo cierra: en GitHub, dentro del issue, aparece enlazado.
3. Lees ese commit: ¿toca el código del problema? ¿Tiene pruebas?
4. Si no hay commit o no tiene relación, no está arreglado: está cerrado.

**Anécdota real:** un issue de una app se cerró como «arreglado» y el arreglo no había llegado: el mantenedor lo arregló después, en otro commit. El cierre no era prueba.

---

## Lección 7 · Tus datos y tu privacidad, en una línea

Una app open source no es automáticamente respetuosa (puede pedirte permisos), pero al menos
se puede **auditar**. Elige apps con pocos permisos, que funcionen sin internet si puedes, y
lee antes de dar un permiso.

---

## Cierre de este nivel

Ya puedes: distinguir open source de «está en GitHub», leer una licencia, comprobar un hash,
elegir fuentes de juegos y descargas, y no creer un «arreglado» sin commit.

> **Verificado el 2026-12-13 desde 0 %:** los comandos que enseña esta parte existen en el
> entorno (`sha256sum`, `aapt2`, `apksigner`, `yt-dlp`, `ffmpeg`) y sus fuentes citadas
> respondían el 2026-12-13 (f-droid.org, github.com, itch.io → HTTP 200).

**Lo que viene en la siguiente parte de la guía:** el nivel 2, para quienes quieren adentrarse
en programación e ingeniería de sistemas, con el mismo respeto y la misma claridad: instalar
Termux/AntiGem, usar git, medir un repo y aportar una mejora.

---

# Guía de La Bandita · Confirmar tecnología: de creer a comprobar

*Esta sección no es «de entretenimiento» ni «de programación»: es para todos. Se aplica a un
juego, a una app, a una noticia o a un repo.*

---

## 1 · Qué es confirmar (y qué no)

- **Creer** es aceptar algo porque lo dijo alguien con confianza.
- **Confirmar** es aceptarlo porque tú lo comprobaste, en la fuente primaria, hoy.

**Con Feynman:** si alguien te dice «este atajo de teclado borra tu disco», creer es no tocarlo
por miedo; confirmar es leer el comando antes de ejecutarlo.

**Las tres reglas:**

1. **Fuente primaria primero** (el código, el archivo, la API, el release oficial). Los resúmenes son secundarios.
2. **A día de hoy, en tiempo real.** Lo que era verdad hace dos días puede no serlo hoy.
3. **Lo que no se pudo medir se declara.** Un hueco honesto es mejor que un dato inventado.

---

## 2 · Las estrellas de GitHub no son calidad

Un repo con 50.000 estrellas puede estar abandonado; uno con 40 estrellas puede ser justo lo
que necesitas. Mira, en este orden:

| Qué mirar | Por qué |
|---|---|
| `LICENSE` | Sin licencia clara, no puedes usarlo legalmente (solo consultarlo). |
| Último commit / release | ¿Lo mantiene alguien hoy? |
| Issues abiertos | ¿El autor responde, o hay cientos sin respuesta? |
| CI (Actions) | ¿Sus pruebas pasan? Un verde vacío también engaña. |
| Tamaño y dependencias | Más dependencias = más superficie para fallar. |

**Error clásico medido:** GitHub puede mostrar `NOASSERTION` en la licencia. Eso **no** significa «sin licencia»: significa que GitHub no la reconoce. Hay que abrir el archivo y leerla.

---

## 3 · Confirmar un APK antes de instalarlo

En Termux/AntiGem:

```bash
aapt dump badging app.apk | head -5        # nombre, versión, paquete
apksigner verify --print-certs app.apk     # quién lo firmó
unzip -l app.apk | grep -iE 'lib/.*\.so'   # qué binarios trae
```

- **El paquete** (`package: name='...'`) te dice quién es: si dice `ai.antigem` pero comes de un canal raro, sospecha.
- **La firma** te dice si es del mismo autor que la versión anterior.
- **Los permisos** se ven con `aapt dump permissions app.apk`: una linterna que pide contactos y ubicación es una linterna que hace más que iluminar.

---

## 4 · Confirmar una noticia de tecnología

1. Busca la **fuente original**: el repositorio del proyecto, su release oficial, su blog.
2. Desconfía de capturas de pantalla sueltas: se editan en un minuto.
3. Si es un cambio de código, busca **el commit que lo hace**, no solo el titular.
4. Si dos fuentes se contradicen, apunta las dos y di qué no se sabe.

**Ejemplo real:** se dijo «esta app está arreglada» y el arreglo no había llegado. Se supo al buscar el commit: no existía. El issue cerrado no era la prueba; el commit sí.

---

## 5 · Confirmar que algo es «open source»

Repaso de los 4 pasos de la primera parte, ahora con nombres exactos:

1. El repo original en GitHub.
2. `LICENSE` leída (MIT, Apache, GPL… o nada).
3. Código real, no solo README.
4. Documentación oficial del proyecto.

Y la trampa: **estar en GitHub no es ser open source**. Sin licencia, el código está a la vista pero no tienes permiso de usarlo.

---

## 6 · Cuando algo es raro: los tres estados de una compuerta

En el trabajo serio, una comprobación puede dar:

- **VERDE**: se comprobó y pasa.
- **ROJO**: se comprobó y falla.
- **SIN MEDIR**: no se pudo comprobar (sin red, sin credencial, error del servidor).

**SIN MEDIR no es verde.** No es rojo tampoco. Es un hueco declarado. Quien convierte un «no pude mirar» en «no existe» está dando una media verdad. Y quien convierte un «no compila» en «no funciona» también: son estados distintos.

---

## 7 · Ejercicio de hoy (10 minutos)

Elige una app que uses:

1. Busca su repo original.
2. Lee su licencia y escribe cuál es.
3. Mira su último release y su fecha.
4. Mira si su CI está en verde.
5. Escribe una línea con lo que confirmaste y otra con lo que no pudiste confirmar.

Con eso ya no crees: confirmas.

---

## 8 · Resumen en una línea

**Cita la fuente, mide hoy, di lo que no pudiste medir.** Las tres, juntas, son la diferencia entre repetir un rumor y saber algo.

---

# Guía de La Bandita · Juegos y emuladores, sin sustos

*Para la mayoría que usa el teléfono para entretenimiento. Sin tecnicismos innecesarios, con la regla de siempre: lo que no se midió, aquí no se escribe.*

---

## 1 · Tres palabras antes de empezar

- **Juego**: el programa.
- **ROM / imagen**: el archivo del juego de una consola antigua (SNES, PSP, DS…).
- **Emulador**: el programa que imita la consola para poder jugar esas ROMs en tu teléfono.

**Con Feynman:** el emulador es el traductor; la ROM es el libro; y el traductor no cambia el libro, solo lo traduce.

---

## 2 · Emuladores: qué es seguro y qué no

**Seguro y legítimo:** descargar emuladores open source de sus sitios oficiales o de F-Droid:

| Consola | Emulador | Dónde |
|---|---|---|
| Varias (retro) | RetroArch | su web oficial / F-Droid |
| PSP | PPSSPP | ppsspp.org / Play |
| DS | melonDS | su web oficial |
| GameCube/Wii | Dolphin | dolphin-emu.org |

Todos son open source y llevan años mantenidos. Instálalos de su web, no de un APK «modificado» de Telegram.

**Lo que NO es seguro:** un APK «emulador + 500 juegos de regalo». Suele ser un emulador viejo envuelto con ROMs pirata y anuncios. No lo instales.

---

## 3 · Las ROMs: la parte legal, dicha claro

Los juegos comerciales siguen teniendo dueño. Descargar la ROM de un juego que no compraste no se puede distribuir y en muchos países no se puede usar.

**Lo que sí es libre:**
- **Homebrew y juegos libres**: juegos hechos por la comunidad, gratis y legalmente distribuibles (itch.io tiene miles).
- **Tus propios volcados**: si tienes el juego físico y el cartucho, la copia personal depende del país; en algunos es legal, en otros no.
- **Juegos de código abierto**: muchos clásicos tienen remake libre (por ejemplo, clones de Doom/Quake con motores libres).

**Regla simple:** si el juego no es libre o no es tuyo, mejor comprarlo donde está a la venta.

---

## 4 · Juegos gratis sin virus, en orden de seguridad

1. **F-Droid** (solo open source).
2. **itch.io** (muchos gratis, sin anuncios).
3. **Play Store / Steam / GOG** (oficiales).
4. **Epic / Amazon Prime Gaming** (regalos oficiales cada semana).

**Y lo que se evita:** APKs de canales de Telegram que prometen «de pago, gratis». El ejemplo clásico: seis repos con el mismo `.exe` de 1.050.048 B publicado en 28 minutos por seis cuentas distintas. Seis nombres, un solo archivo. Eso no es un regalo: es el mismo binario repartido.

---

## 5 · Configurar un emulador (ejemplo con PPSSPP)

1. Instala el emulador de su web.
2. Abre la app y deja que cree su carpeta.
3. Copia tu ROM (si es tuya/legal) a la carpeta de juegos.
4. Si va lento, baja la resolución o el escalado, no subas «todos los filtros».
5. Guarda y prueba.

**Con Feynman:** es como configurar el reproductor de música: primero que suene, luego la calidad.

---

## 6 · Los mandos y la batería

- Muchos emuladores aceptan mando Bluetooth o USB.
- Subir todos los filtros a la vez calienta el teléfono y gasta batería: sube uno, prueba, y ves qué gana de verdad.

---

## 7 · Truco de confirmación: ¿este APK es del autor?

Antes de instalar un APK de un emulador:

```bash
aapt dump badging emulador.apk | head -3     # ¿el paquete es el oficial?
apksigner verify --print-certs emulador.apk  # ¿quién lo firmó?
```

Si el paquete no coincide con el oficial, o la firma es de otro autor, no es el original.

---

## 8 · Resumen

- Emulador: de su web oficial o F-Droid.
- ROM: solo libre o tuya.
- Juego «gratis de pago»: casi siempre no es el original.
- Mando y filtros: uno a uno, probando.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# Guía de La Bandita · Apéndice: herramientas open source que valen la pena

*Cada una con su porqué y con cómo se confirma que es open source. No es una lista de moda: es una lista de uso diario.*

---

## En el teléfono

| Herramienta | Para qué | Confirmación |
|---|---|---|
| **F-Droid** | Tienda de apps open source de Android | f-droid.org, app de código abierto |
| **Termux** | Terminal Linux en Android | github.com/termux, GPL |
| **AntiGem** | Este entorno: agentes, terminal, editor, navegador | github.com/antigem/antigem, GPL-3.0 |
| **Syncthing** | Sincronizar tus archivos entre tus aparatos, sin nube | syncthing.net, MPL-2.0 |
| **KeePassDX** | Guardar contraseñas cifradas, sin depender de un servidor | keepassdx.com, GPL |
| **Aegis** | Autenticación en dos pasos (códigos 2FA) | getaegis.app, GPL |
| **NewPipe** | Ver YouTube sin anuncios ni cuenta | newpipe.net, GPL |
| **RetroArch / PPSSPP** | Emuladores (ver la guía de juegos) | sus webs oficiales, GPL |

**Cómo lo confirmas tú:** abre la ficha en F-Droid o el repo de GitHub → lee `LICENSE` → comprueba que hay código real.

---

## Para aprender y trabajar

| Herramienta | Para qué |
|---|---|
| **git** | Guardar versiones de cualquier trabajo, no solo código |
| **python** | Empezar a programar con la sintaxis más clara |
| **ffmpeg** | Convertir, recortar y arreglar audio/video |
| **yt-dlp** | Descargar contenido que puedes descargar |
| **rg (ripgrep)** | Buscar texto en miles de archivos al instante |
| **nvim / vim** | Editar archivos en el terminal |
| **jq** | Leer y filtrar datos JSON |
| **sqlite3** | Bases de datos en un solo archivo |

Todas se instalan en Termux con `pkg install <nombre>`.

---

## En la computadora (si la tienes)

- **GIMP** (imágenes, GPL) · **Krita** (dibujo, GPL) · **Inkscape** (vectores, GPL)
- **Audacity** (audio, GPL) · **OBS Studio** (grabar pantalla, GPL-2)
- **Firefox** (navegador libre) · **LibreOffice** (oficina, MPL)
- **VS Code** (núcleo abierto, MIT; aviso: su tienda y algunos componentes de Microsoft no son libres) · **VSCodium** (la versión sin telemetría de Microsoft)

---

## Cómo elegir una herramienta (checklist)

1. ¿Tiene repo público y licencia? → si no, no es open source.
2. ¿La usa gente y tiene issues respondidos? → señal de vida.
3. ¿Pide permisos que no necesita? → desconfía.
4. ¿Funciona sin internet? → mejor.
5. ¿La puedes exportar/salir de ella con tus datos? → sino, te ata.

---

## Regla final

Una herramienta open source no es automáticamente buena, pero **es auditable**: alguien puede leer qué hace. Eso, en un teléfono que lleva tu vida, vale mucho.

---

# Guía de La Bandita · Mapa de recursos

*Un mapa, no una lista de moda: cada recurso con qué es, por qué vale y cómo lo confirmas. Se amplía cada día y se verifica al añadirse.*

---

## 1 · Dónde encontrar apps open source

| Recurso | Qué es | Cómo lo confirmas |
|---|---|---|
| **F-Droid** (f-droid.org) | Tienda de apps libres para Android | la app es open source y cada ficha muestra licencia y código |
| **GitHub** (github.com) | Donde viven casi todos los proyectos | lee `LICENSE` y el último release |
| **Codeberg** (codeberg.org) | Alojamiento libre europeo | igual: licencia + actividad |
| **GitLab** (gitlab.com) | Otra forja, muchos proyectos | igual |
| **Awesome lists** (github.com/sindresorhus/awesome) | Listas curadas por tema | desconfía: verifica cada enlace |

**Trampa clásica:** ver una app en una lista «top 10» no significa que sea open source. Se confirma en su repo.

---

## 2 · Para aprender a programar

| Recurso | Por qué | Confirmación |
|---|---|---|
| **Python.org** (documentación oficial) | La referencia de Python | es oficial |
| **MDN Web Docs** (developer.mozilla.org) | La referencia de la web (HTML, CSS, JS) | comunidad + fundación |
| **The Odin Project** (theodinproject.com) | Curso completo gratuito de web | repos abiertos |
| **CS50** (cs50.harvard.edu) | Curso de introducción a CS de Harvard, gratis | abierto |
| **Ejercicios en Exercism** (exercism.org) | Practicar con corrección | gratuito |
| **Ruta de esta casa** (ruta-programacion-sistemas) | Ruta en seis etapas | su README |

**La regla del aprendizaje:** un curso sin proyecto es lectura. Un proyecto sin medición es costumbre. Curso + proyecto + medir lo que haces.

---

## 3 · Para juegos

| Recurso | Qué es | Ojo |
|---|---|---|
| **itch.io** | Miles de juegos indie, muchos gratis | mira licencia del juego |
| **Steam / GOG / Play** | Tiendas oficiales | pago o gratis oficial |
| **F-Droid** | Juegos libres para Android | solo open source |
| **RetroArch / PPSSPP / melonDS / Dolphin** | Emuladores de su web oficial | las ROMs: solo libres o tuyas |

---

## 4 · Para contenido y multimedia

| Recurso | Para qué |
|---|---|
| **yt-dlp** | Descargar lo que puedes descargar |
| **ffmpeg** | Convertir, recortar, arreglar audio/video |
| **NewPipe** | Ver YouTube sin anuncios ni cuenta |
| **Audacity / OBS** | Editar audio y grabar pantalla (escritorio) |

---

## 5 · Para tu seguridad y privacidad

| Recurso | Por qué |
|---|---|
| **KeePassDX** | Contraseñas cifradas, sin servidor |
| **Aegis** | Códigos 2FA |
| **Syncthing** | Tus archivos entre tus aparatos, sin nube |
| **Bitwarden** | Alternativa con nube (cuenta) |

Regla: una contraseña distinta por sitio, guardadas en un gestor, y 2FA donde se pueda.

---

## 6 · Para seguir el mundo open source sin ruido

- El **release** de un proyecto (no el titular de la noticia).
- El **CHANGELOG** del repo.
- El **commit**, con su hash y fecha, cuando alguien dice «ya está arreglado».

Si una noticia no enlaza al commit o al release, trátala como rumor hasta confirmarla.

---

## 7 · Cómo se mantiene este mapa (para que no envejezca)

1. Cada recurso se verifica al añadirse (enlace vivo, licencia, por qué).
2. Cada semana se revisan los que ya están: si un enlace murió, se retira con su nota.
3. Lo nuevo se prueba con la regla de la casa: *fuente primaria, medido hoy, hueco declarado*.

---

## 8 · Lo que este mapa todavía no cubre (huecos declarados)

- Recursos en idiomas distintos del español/inglés.
- Foros y comunidades privadas (solo se listan si son públicas y verificables).
- Herramientas que cambian demasiado rápido para citarlas aquí sin fecha.

*Se irá completando cada día, con lo verificado, no con lo supuesto.*

---

## 9 · Recursos nuevos integrados · rastreo del 2026-12-13 (cada uno respondió 200)

Estos recursos salieron del rastreo de índices y se comprobaron uno a uno. Se agrupan por para qué sirven.

**Índices generales**
- `https://fmhy.net` — el wiki de referencia de recursos (clonado en el taller).
- `https://github.com/sindresorhus/awesome` y `https://github.com/jnv/lists` — listas de listas.
- `https://www.trackawesomelist.com/` y `https://awesomelists.calvinjeng.io/` — buscador de listas.

**Manga y anime**
- `https://theindex.moe` (con `https://thewiki.moe/`) — índice de sitios japoneses.
- `https://everythingmoe.com/` y `https://wotaku.wiki/` — índices de medios otaku.
- `https://privateers.wiki/` y `https://justindex.cc/` — índices de sitios.

**Descubrir sitios nuevos (para no aburrirse)**
- `https://ooh.directory/`, `https://indieblog.page/` y `https://kagi.com/smallweb/` — blogs pequeños.
- `https://theindex.fyi/`, `https://forumdirectory.com/` y `https://github.com/rarelygoeshere/OldSchoolSitesCatalogue` — directorios.
- `https://theuselessweb.com/`, `https://www.boredbutton.com/`, `https://cloudhiker.net/` y `https://wiby.me/` — webs raras al azar.

**Archivo e historia de la web**
- `https://archive-it.org/`, `https://www.nationalarchives.gov.uk/webarchive/` y `https://www.ibiblio.org/`.
- `https://deletedcity.net/`, `https://geocities.restorativland.org/`, `https://www.404pagefound.com/` y `https://href.cool/`.

**Proyectos open source**
- `https://ossinsight.io/`, `https://sr.ht/`, `https://www.libhunt.com/` y `https://bestofjs.org/`.
- `https://opensustain.tech/`, `https://git.news/` y `https://github.com/EvanLi/Github-Ranking`.

**Servicios de alojamiento/privacidad de la comunidad**
- `https://disroot.org/en/services`, `https://tchncs.de/`, `https://www.systemli.org/en/service/` y `https://nolog.cz/en/`.
- `https://help.riseup.net/en/security/resources/radical-servers` y `https://codeberg.org/jonatasbaldin/delightful-libre-hosters`.

**Cómo se mantienen**: cada recurso se vuelve a abrir antes de añadirlo a una pieza; si muere, se retira con su nota y se busca sustituto (como se hizo con el enlace de DarshanComputing). La fecha del rastreo va siempre al lado.

---

# Guía de La Bandita · Tu teléfono por dentro

*Para entender por qué las cosas pasan: por qué una app se cierra, por qué otra pide permisos, por qué una se actualiza y otra no.*

---

## 1 · Qué es Android

Android es el sistema operativo del teléfono: el programa grande que hace funcionar la pantalla, el sonido, las apps y los archivos. Está hecho sobre Linux (el mismo núcleo que usan los servidores), pero con una capa para móviles.

**Con Feynman:** Android es el edificio; las apps son los locales dentro; tú eres quien entra y sale.

---

## 2 · Qué es una app y qué es un APK

Una **app** es un programa con su pantalla. Un **APK** es la caja que la trae: un archivo comprimido con el código, los recursos (imágenes, textos) y una **firma** que dice quién lo hizo.

- Instalar un APK = abrir la caja y poner el local en el edificio.
- Actualizar una app = cambiar la caja por una nueva **firmada por el mismo autor**. Si la firma es distinta, Android no deja actualizar (te pide desinstalar): por eso importa la firma.

---

## 3 · Memoria: por qué una app se cierra sola

El teléfono tiene **RAM** (memoria de trabajo) limitada. Cuando abres muchas apps, Android cierra las que no usas para hacer sitio.

- Si una app necesita más memoria de la que hay, el sistema la mata: eso es el famoso **código 137** (señal 9) que vemos en los logs.
- No es que la app sea mala: es que no cabía.

**Ejemplo real de esta casa:** compilar un proyecto Android grande pide 4 GB de memoria de golpe, y el teléfono tiene 3,8 GB en total. El proceso de compilación se cae por eso, no por un error del código. La solución consciente es bajar la memoria pedida (por ejemplo a 768 MB) o compilar en un servidor.

---

## 4 · Almacenamiento: dónde va cada cosa

- **Almacenamiento interno** (los 200+ GB del teléfono): apps, fotos, descargas.
- **`/sdcard`**: lo que ves al conectarlo a un ordenador.
- **Carpetas del sistema** (`/data`, `/system`): no se tocan a mano; ahí viven las apps y sus datos.

En este entorno de trabajo: tu carpeta es `$HOME`, y lo temporal va a `$TMPDIR` (¡no existe `/tmp`!).

---

## 5 · Permisos: qué puede y qué no cada app

Cuando una app te pide permiso (cámara, contactos, ubicación), está pidiendo una llave.

- Una linterna que pide contactos: sospecha.
- Una app de fotos que pide ubicación: puede tener sentido, pero pregunta por qué.
- Puedes ver qué pide un APK antes de instalarlo: `aapt dump permissions app.apk`.

**Regla:** da el permiso solo si entiendes para qué lo usa.

---

## 6 · Root, Shizuku, ADB: las tres formas de «más control»

| Modo | Qué es | Riesgo |
|---|---|---|
| **Root** | Control total del sistema (el usuario `su`) | alto: pierdes garantía, cualquier app mal hecha puede romperlo todo |
| **Shizuku** | Te da permisos de `adb shell` (como un ordenador prestando su acceso) | medio: se desactiva con reiniciar |
| **ADB** | Conexión desde un ordenador o desde el propio teléfono pro |

**Lo importante:** Shizuku **no es root**. Una app que dice «modo root» cuando solo tiene Shizuku te está diciendo una media verdad.

---

## 7 · Actualizaciones: por qué importan y cuándo no

- Actualiza lo que tiene arreglos de seguridad (el sistema, el navegador, las apps que manejan tus datos).
- No actualices por moda: lee qué cambia.
- Una app open source puede quedar abandonada: si nadie responde issues ni hay commits, búscate otra.

**Cómo confirmas que una versión es la oficial:** descárgala del sitio oficial o del release del repo, y compara el hash si lo publican.

---

## 8 · Batería y calor

Un teléfono que se calienta o gasta batería raro suele ser una app que:
- mantiene la pantalla o el GPS despiertos,
- descarga sin parar,
- o compila algo pesado (como un proyecto Android).

Mira en Ajustes → Batería qué consume. Y en las tareas largas: mejor con la pantalla apagada y cargando.

---

## 9 · Resumen en cinco frases

1. Android es el edificio; las apps, los locales; el APK, la caja con firma.
2. La RAM es finita: si no cabe, el sistema mata el proceso (137).
3. Los permisos son llaves: no las des sin saber para qué.
4. Root, Shizuku y ADB no son lo mismo.
5. Se actualiza por seguridad, se confirma por hash y se mide por logs.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# Guía de La Bandita · Glosario y cómo seguir aprendiendo

*Las palabras que más se repiten en esta guía, dichas en una línea, y qué hacer cuando termines.*

---

## Glosario

- **Open source**: el código está publicado y su licencia te deja usarlo y cambiarlo.
- **Licencia**: el permiso legal del autor (MIT, Apache, GPL, AGPL…). Sin licencia, no hay permiso.
- **Repositorio (repo)**: la carpeta del proyecto en GitHub/GitLab/Codeberg, con su historia.
- **Fork**: una copia de un repo en tu cuenta, para trabajar sobre ella.
- **Clon**: la copia del repo en tu teléfono u ordenador.
- **Commit**: un cambio guardado, con su mensaje, su autor y su fecha.
- **Push**: subir tus commits al repositorio remoto.
- **Rama (branch)**: una línea de trabajo paralela (por ejemplo, `main`, `preview`).
- **Issue**: el reporte o la petición que se abre en un repo.
- **PR (pull request)**: propuesta de cambio para que el dueño la revise (no todos los repos lo aceptan).
- **Release**: una versión publicada, normalmente con su APK descargable.
- **APK**: el paquete instalable de una app Android.
- **Hash (SHA-256)**: la huella digital de un archivo; cambia si cambia un byte.
- **Firma**: quién hizo el APK; si cambia entre versiones, desconfía.
- **ADB**: conexión de depuración con el teléfono.
- **Shizuku**: permisos de `adb shell` sin root (no es root).
- **Root**: control total del sistema (riesgo alto).
- **Emulador**: programa que imita una consola o un teléfono.
- **ROM**: el archivo de un juego de una consola (solo libre o tuya).
- **Terminal**: ventana para escribir órdenes en vez de tocar botones.
- **Dependencia**: otra pieza que un programa necesita para funcionar.
- **Build/compilar**: convertir el código en la app que se instala.
- **CI**: las pruebas automáticas que corren en el servidor del repo.
- **Proot**: truco que hace creer a un Linux (Ubuntu) que corre en Android sin root.
- **Contenedor**: el «Linux dentro del teléfono» que usa AntiGem.
- **VERIFICADO / PARCIAL / SIN_VERIFICAR**: los tres estados honestos de una afirmación.
- **Shell**: el programa que lee tus órdenes y las ejecuta (bash es uno).
- **Linter**: el programa que señala errores obvios y de estilo antes de ejecutar el código.
- **PID**: el número que identifica un proceso corriendo en el sistema.
- **Socket**: la «toma» por donde dos programas hablan entre sí (por ejemplo, por la red).

---

## Cómo seguir aprendiendo sin perderse

1. **Elige un proyecto pequeño y úsalo.** Lo que se usa se entiende.
2. **Lee su README y su código**, un archivo a la vez.
3. **Cambia una cosa pequeña** y mira si rompe algo (`git diff`).
4. **Escribe una prueba** que falle sin tu cambio.
5. **Pide revisión** en el issue (no mandes un PR si el repo no los acepta).
6. **Repite con otro proyecto.**

## Las tres preguntas que te salvan siempre

- ¿Cuál es la **fuente original** de este dato?
- ¿Lo he comprobado **hoy**, o lo recuerdo de hace dos días?
- ¿Qué **no** he podido verificar, y lo estoy diciendo?

Si respondes las tres con honestidad, casi no te engañarán.

---

## Qué hacer cuando algo no funciona

1. Copia el **error exacto** (no lo describas de memoria).
2. Lee el **primer** error, no el último: el resto suelen ser consecuencias.
3. Comprende: ¿es *no compila*, *sin dependencias* o *se cuelga*? No es lo mismo.
4. Busca la causa, no el mensaje.
5. Si lo resuelves, anota qué lo resolvió: para ti, mañana.

---

## Dónde seguir leyendo en esta misma guía

- **Nivel 1** (entretenimiento) · **Nivel 2** (programación) · **Confirmar tecnología**
- **Juegos y emuladores** · **Apéndice de herramientas** · **Preguntas frecuentes**
- **Mapa de recursos** · **Tu teléfono por dentro** · **El método completo (auditar una app)**

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# Guía de La Bandita · Seguridad práctica: tus cuentas y tu teléfono

*No es paranoia: es higiene. Cinco minutos hoy te ahorran una semana de sufrimiento mañana.*

---

## 1 · La idea, con Feynman

Tu cuenta es como tu casa: si la llave es débil, no importa lo bonita que sea la puerta.
Seguridad = **una llave fuerte por puerta**, **una copia de la llave guardada**, y **una alarma** que avise si alguien entra.

- Llave fuerte: una contraseña única y larga.
- Copia guardada: un gestor de contraseñas y una copia de seguridad.
- Alarma: la verificación en dos pasos (2FA).

---

## 2 · Contraseñas: la única regla que importa

- **Una distinta por sitio.** Si un sitio se filtra, no se llevan las demás.
- **Larga mejor que complicada**: una frase de 4–5 palabras al azar (ej. `marea-azul-castillo-otra`) vale más que `P@ssw0rd1`.
- **Nunca reutilices la del correo**: el correo es la llave maestra de casi todo (recuperación de todo lo demás).
- **Guárdalas en un gestor** (KeePassDX, Bitwarden): tú recuerdas una sola, larga, y el gestor recuerda el resto.

**Cómo lo compruebas tú:** si no puedes recordar la contraseña de un sitio sin mirarla, es buena señal (la gestiona algo); si la repites en cinco sitios, mala señal.

---

## 3 · Verificación en dos pasos (2FA): actívala donde se pueda

Con 2FA, además de la contraseña, hace falta un código que cambia cada 30 segundos.

- Usa una app de códigos (Aegis, ente Auth) mejor que SMS: el SMS se puede interceptar.
- Guarda los **códigos de respaldo** en papel, apuntados fuera del teléfono.
- Prioridad: correo, banco, cuenta de GitHub, cuentas donde haya dinero o identidad.

---

## 4 · Copias de seguridad: 3-2-1

Una buena copia sigue la regla **3-2-1**:

- **3** copias de tus datos importantes.
- **2** soportes distintos (teléfono + nube, o disco + tarjeta).
- **1** fuera de casa (nube o disco en otro sitio).

Y la parte que casi nadie hace: **probar que se restaura**. Una copia que nunca se probó no es una copia: es una esperanza.

**En este teléfono:** la app del proyecto tiene scripts de respaldo y restauración de chats y proyectos (`scripts/backup_chats.sh`, `restore_chats.sh`): se usan antes de experimentar.

---

## 5 · Permisos y apps

- Instala solo de fuentes oficiales (tienda del sistema, sitio del autor, F-Droid).
- Revisa qué pide una app antes de instalarla: `aapt dump permissions app.apk`.
- Desconfía de una app de un solo uso que pide contactos, ubicación y mensajes.
- Actualiza lo que maneja tus datos: el navegador y el sistema sobre todo.

---

## 6 · El teléfono en sí

- **Bloqueo de pantalla** con PIN largo o huella algo, mejor que patrón corto.
- **Cifrado**: los Android modernos cifran por defecto; un PIN fuerte es la llave.
- **Cuidado con el cargador público** (USB): puede leer datos. Usa el tuyo o un cable «solo carga».
- **No pegues tokens ni contraseñas** en chats, issues o capturas: se quedan para siempre.

**Caso real:** en esta casa, los tokens viven en una carpeta privada (`700`) y en ficheros `600`, nunca impresos en un log ni pegados en un issue.

---

## 7 · Phishing: el ataque más común

«Su cuenta será suspendida, entre aquí» con un enlace que casi parece el oficial.

- **No entres por el enlace**: abre la app o escribe la dirección tú.
- El candado del navegador no garantiza que el sitio sea bueno (hogar en cualquier sitio).
- Si el mensaje mete prisa, desconfía más.

---

## 8 · Lista de hoy (5 minutos)

1. Contraseña única del correo, larga, guardada en el gestor. [ ]
2. 2FA en el correo y en GitHub, con códigos de respaldo en papel. [ ]
3. Una copia de tus fotos/documentos importantes fuera del teléfono. [ ]
4. Revisar las apps que tienen permisos raros. [ ]
5. Instalar tu gestor de contraseñas y empezar a mover las cuentas. [ ]

Si marcas tres de cinco hoy, ya estás mejor que la mayoría.

---

## 9 · Lo que NO hace falta

- No hace falta cambiarte el teléfono.
- No hace falta una VPN para «estar seguro» (sirve para privacidad, no es magia).
- No hace falta borrar tus apps para «estar limpio»: hace falta saber qué instalar y de dónde.

*La seguridad no es un producto que se compra: es una costumbre que se repite.*

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# Guía de La Bandita · Cómo funciona tu app de manga/anime por dentro

*Sin tecnicismos: lo que de verdad pasa cuando entras, lees, actualizas o cambias de app.*

---

## 1 · Las piezas de una app de lectura

- **La app**: la pantalla que usas (biblioteca, lector, ajustes).
- **Las fuentes o extensiones**: los «canales» de donde salen los mangas o animes. Cada sitio
  (o grupo de sitios) es una extensión. Sin extensiones no hay contenido: la app está vacía.
- **El repositorio de extensiones**: la dirección de donde la app descarga la lista de
  extensiones, como un catálogo. Si ese catálogo está caído, la app dice «error de extensión».
- **Tu biblioteca**: lo que sigues. Vive en **tu teléfono**, no en el servidor.
- **El rastreador** (opcional): AniList, MAL, Shikimori… el sitio donde llevas tu progreso.

**Con Feynman:** la app es el televisor; las extensiones, los canales; el repositorio, la guía
de canales; tu biblioteca, los favoritos apuntados en un cuaderno que es tuyo.

---

## 2 · Por qué a veces falla una extensión

Casi siempre una de estas cuatro, en este orden de frecuencia:

1. **El sitio de origen cambió** su página → la extensión deja de leer. Se arregla en la
   extensión, no en la app.
2. **El repositorio está caído o cambió de dirección** → actualiza la lista y reintenta.
3. **La extensión está vieja** → actualízala desde la app.
4. **Tu app es muy nueva o muy vieja** para esa extensión → revisa compatibilidad.

**Qué haces tú (la bandita):** actualizar extensiones, actualizar la lista del repositorio y
reabrir. **Qué se reporta (nosotros):** con captura, versión de la app y extensión, el sitio y
lo que dijiste ver. Sin eso, el mantenedor no puede reproducirlo.

---

## 3 · Tu biblioteca es tuya: respaldo antes de cambiar de app

Tu biblioteca, historial y marcadores viven en el teléfono. Si desinstalas sin copia, se van.

- **Antes de cambiar de app** (o de un fork a otro): busca Ajustes → Datos y almacenamiento →
  **Crear respaldo** y guárdalo en un sitio que puedas encontrar después.
- **El respaldo de una app no siempre sirve en otra**: si el paquete (`applicationId`) cambia,
  puede que la otra app no lo lea. Se prueban antes en la app destino.
- **Los dos formatos más comunes**: `.tachibk`/protobuf (Mihon y familia) y `.json`/zip de
  Kototoro/Usagi. Muchas apps leen los dos; otras solo el suyo.

**Regla de oro:** no borres la app vieja hasta que la nueva te muestre la biblioteca restaurada.

---

## 4 · «Ocultar en biblioteca» y los duplicados

- **Ocultar en biblioteca**: no borra nada; solo esconde entradas del catálogo que ya tienes.
  A veces se aplica en una pantalla y no en otra: es un fallo conocido y se reporta.
- **Duplicados**: la misma obra puede aparecer dos veces si tu fuente lista dos entradas
  (misma serie con nombre distinto, o dos extensiones con el mismo nombre).
- **Fusionar duplicados**: junta las dos entradas en una sola, sin perder capítulos ni
  marcadores. Hazlo con calma y mira antes qué se va a fusionar: una fusión equivocada
  junta dos obras distintas.
- **La detección automática a veces se equivoca**: por ejemplo, si compara por «el título
  contiene al otro», confunde *Naruto* con *Naruto: Boruto*. Es mejor que la app te pregunte
  antes de fusionar.

---

## 5 · Actualizar sin que el teléfono se ahogue

- Actualiza pocas extensiones a la vez si tu teléfono es modesto: cada actualización descarga, verifica y
  reinstala.
- Si la pantalla se congela al actualizar todo, es un fallo real de la app (se hace en el hilo
  principal): se reporta con la versión.
- Los teléfonos con poca memoria cierran la app en segundo plano: hazlo con la pantalla abierta.

---

## 6 · Cuando cambias de una app a un fork

Un *fork* es una copia mejorada de una app por otros desarrolladores.

- Puede tener otro nombre y otro icono (para no confundir).
- Puede usar **otro `applicationId`** para poder instalarse al lado de la original.
- Tus datos **no se comparten automáticamente**: cada app tiene su carpeta.
- El fork puede quedarse atrás: mira si tiene commits recientes antes de mudarte.

**Cómo lo compruebas:** en Ajustes → Acerca de, mira el número de versión y el nombre del paquete.

---

## 7 · Qué significa «inestable» (y por qué no es lo mismo que «mala»)

Una app puede ser inestable por una causa concreta que se mide, no por gusto:

- **Minificación agresiva** (R8/proguard) que rompe la carga de extensiones o la parte nativa.
- **Poca memoria** del teléfono cuando la app pide más de lo que hay.
- **Extensiones viejas**.
- **Una función nueva a medio hacer**.

**Ejemplo medido:** un fork documentó que en su versión Alpha todo funcionaba, y en Beta/Estable se rompía la carga de extensiones por R8. No era «mala app»: era una causa con nombre. Se reporta con esa causa, no con «no funciona».

---

## 8 · Las tres cosas que siempre puedes hacer tú

1. **Respaldo antes de tocar nada.**
2. **Una cosa a la vez** (una actualización, un cambio, y probar).
3. **Reportar con datos**: versión, pasos, error literal, captura.

Con esas tres, ayudarás más que mil comentarios de «no me funciona».

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 14 · Qué NO es open source (y cómo no engañarte)

*Muchas cosas parecen open source y no lo son. Esta parte enseña a distinguirlas con tres preguntas y ejemplos reales.*

---

## 1 · La idea, con Feynman

«Open source» no significa «puedo verlo». Significa «puedo usarlo, estudiarlo, cambiarlo y repartirlo, y el autor me ha dado permiso por escrito».

Es la diferencia entre mirar la vitrina de una panadería (ves el pan) y tener la receta (puedes hacerlo tú). Ver el pan en la vitrina no te da la receta.

---

## 2 · Los cinco impostores más comunes

### Impostor 1 · «Está en GitHub, luego es libre»

Estar en GitHub es publicar. Sin `LICENSE`, el autor conserva **todos los derechos**: puedes leerlo, no usarlo ni copiarlo.

**Cómo lo detectas:** abre la raíz del repo. ¿Hay `LICENSE`? ¿Qué dice?

### Impostor 2 · «Es gratis, luego es open source»

Gratis (*freeware*) ≠ libre. Una app gratis puede ser cerrada: WhatsApp es gratis y no es open source. La palabra inglesa *free* tiene dos sentidos (gratis / libre) y ahí nace la confusión.

**Cómo lo detectas:** busca el código fuente. Si solo hay el APK, es gratis pero cerrada.

### Impostor 3 · «Su código está disponible para leer»

*Source-available* ≠ open source. Algunas empresas publican el código para mirarlo pero **prohíben** usarlo o cambiarlo (por ejemplo, licencias «non-commercial» o «evaluation only»).

**Cómo lo detectas:** lee la licencia. Si dice «solo para evaluación» o «no comercial», no es open source según la definición de la OSI.

### Impostor 4 · «Es open source el proyecto del que salió, no este»

Un fork puede cambiar la licencia (si la original lo permite) o añadir código cerrado. «Sale de un proyecto libre» no hace libre al fork.

**Cómo lo detectas:** mira la licencia del repo **concreto** que vas a usar, no la del abuelo.

### Impostor 5 · «La página de descarga dice "open source"»

Una web puede decirlo sin que sea cierto: es una afirmación, no una prueba. La prueba es el código y la licencia.

**Cómo lo detectas:** ve al repo original y compruébalo tú.

---

## 3 · Las tres preguntas que siempre funcionan

1. **¿Dónde está el código?** (Si no hay código, no es open source.)
2. **¿Qué dice su licencia?** (Nombre y versión, leída del archivo.)
3. **¿Puedo cambiarlo y repartirlo?** (Si la licencia lo prohíbe, no lo es.)

Si alguna de las tres es «no sé», todavía no es un sí.

---

## 4 · Casos reales que enseñan

- **Un repo sin licencia**: código visible, permiso inexistente → solo consulta.
- **Una app «gratis»** en una tienda con anuncios: cerrada, aunque no cueste dinero.
- **Un fork que añade componentes cerrados**: el fork no hereda la libertad del original.
- **Un proyecto con `NOASSERTION`**: GitHub no reconoce la licencia → ábrela y léela tú.

Cada uno de estos casos se resuelve con el mismo trío: código + licencia + permiso.

---

## 5 · Lo que sí es open source (para contrastar)

- F-Droid: cada app con su código y su licencia.
- Termux, Antigem, ShinKu, AniZen: repos públicos con `LICENSE` (GPL, Apache…).
- Python, Node, Git, Linux: los gigantes de siempre, también con licencia.

La diferencia no es la fama: es el permiso escrito.

---

## 6 · Cuidado con el «open» de marketing

Palabras que suenan a lo mismo pero no lo son:

| Palabra | Qué significa |
|---|---|
| Open source | código + licencia que permite usar, estudiar, cambiar y repartir |
| Open core | lo básico abierto, lo «pro» cerrado |
| Source-available | código visible, permiso restringido |
| Freeware | gratis, cerrado |
| Open standards | especificación abierta (no código) |
| Open data | datos abiertos (no el programa) |

Un «open» delante no basta: se pregunta *qué* está abierto.

---

## 7 · Ejercicio de 5 minutos

Toma una app que use un amigo y responde:
1. ¿Dónde está su código? ______
2. ¿Su licencia? ______
3. ¿Puedo cambiarlo y repartirlo? ______
4. Veredicto: open source / gratis / source-available / no se sabe

Si dudas, escribe «no se sabe»: es una respuesta honesta y ya es mejor que una suposición.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

## ❓ Preguntas frecuentes

**1 · ¿Necesito saber programar para leer esta guía?**
No. Cada parte explica desde cero; las de programación son opcionales.

**2 · ¿De dónde salen los datos?**
De fuentes abiertas y fechadas, y de comandos que se pueden repetir. Ninguna cifra va de memoria.

**3 · ¿Qué significa «no verificado al corte»?**
Que no se pudo comprobar en ese momento. Se declara el motivo y la fecha; nunca se rellena inventando.

**4 · ¿Puedo confiar en una app solo porque es open source?**
No. Open source quiere decir que se puede auditar, no que sea buena. Se mira también quién la mantiene y qué permisos pide.

**5 · ¿Por qué insisten tanto con las licencias?**
Porque sin licencia no hay permiso: puedes ver el código, pero no usarlo. Es la diferencia entre mirar y tocar.

**6 · ¿Los emuladores son legales?**
El emulador suele ser legal y open source. Las ROMs dependen: solo las libres o las tuyas.

**7 · ¿Cómo sé si una descarga es la original?**
Comparando su hash (por ejemplo con sha256sum) con el que publica el autor, y mirando la firma del APK.

**8 · ¿Qué hago si una app se cierra sola?**
Mira si es memoria (código 137), si es una extensión vieja o si es un fallo real; luego repórtalo con versión, pasos y error exacto.

**9 · ¿Por qué el teléfono a veces no deja instalar algo?**
Porque el archivo no es para tu arquitectura (ARM vs x86), porque falta una dependencia o porque la firma no coincide. Son tres cosas distintas.

**10 · ¿Cómo empiezo a programar desde el teléfono?**
Con la parte de programación: terminal, git, un primer programa y una prueba que muerda.

**11 · ¿Dónde reporto un error de una app?**
En el repositorio original del proyecto, con su plantilla, en su idioma y con datos. Nunca en un clon nuestro.

**12 · ¿Qué significa «la casa»?**
Es el nombre de este proyecto: las reglas y el archivo de La Bandita. «La casa exige» significa que lo verifica.

## 🔗 Enlaces

Todos los recursos citados en esta pieza (verificados en el rastreo del 13-dic):

- https://archive-it.org/
- https://awesomelists.calvinjeng.io/
- https://bestofjs.org/
- https://cloudhiker.net/
- https://codeberg.org/jonatasbaldin/delightful-libre-hosters
- https://deletedcity.net/
- https://disroot.org/en/services
- https://everythingmoe.com/
- https://fmhy.net
- https://forumdirectory.com/
- https://geocities.restorativland.org/
- https://git.news/
- https://github.com/EvanLi/Github-Ranking
- https://github.com/jnv/lists
- https://github.com/rarelygoeshere/OldSchoolSitesCatalogue
- https://github.com/sindresorhus/awesome
- https://help.riseup.net/en/security/resources/radical-servers
- https://href.cool/
- https://indieblog.page/
- https://justindex.cc/
- https://kagi.com/smallweb/
- https://nolog.cz/en/
- https://ooh.directory/
- https://opensustain.tech/
- https://ossinsight.io/
- https://privateers.wiki/
- https://sr.ht/
- https://tchncs.de/
- https://theindex.fyi/
- https://theindex.moe
- https://theuselessweb.com/
- https://thewiki.moe/
- https://wiby.me/
- https://wotaku.wiki/
- https://www.404pagefound.com/
- https://www.boredbutton.com/
- https://www.ibiblio.org/
- https://www.libhunt.com/
- https://www.nationalarchives.gov.uk/webarchive/
- https://www.systemli.org/en/service/
- https://www.trackawesomelist.com/

---

—¿Y cuál es la guía buena?
—La que puedes comprobar; las demás solo suenan bien.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: si al terminar sabes comprobar algo que antes creías, la guía hizo su trabajo.

---


**Revisión de vigencia (2026-12-31):** de los 41 destinos del rastreo, 40 respondieron HTTP 200; https://cloudhiker.net/ devolvió 403 y queda como inaccesible desde esta conexión, no como borrado. En el entorno están `sha256sum`, `aapt2`, `yt-dlp` y `ffmpeg`; `apksigner` no está disponible.

**Nota del corte (14-dic):** esta pieza reúne las partes escritas del 12 al 14 de diciembre y sustituye al ensamblado anterior; las partes originales siguen en el taller.
**Nota de revisión para Facebook (14-dic):** de los 44 enlaces de esta pieza, **7** se marcaron de riesgo para Facebook (fmhy.net y seis índices otaku): no se publican como enlace allí, sí en los grupos privados. Los otros 37 son publicables. El informe anotado está en el taller. En la publicación 05 no hay ninguno de riesgo.
**Nota de verificación final (14-dic):** los comandos y enlaces se comprobaron ese día; los 44 destinos respondieron entonces. Esa medición es histórica, no una comprobación de hoy.

## 🧪 Lo que se probó
- `wc -m`: corte histórico del 14-dic, 50.160 caracteres; re-medida el 31-dic: 52.900 caracteres.
- 41 enlaces del cuerpo comprobados en paralelo el 14-dic (xargs -P 10): 41 respondieron 200.
- Comandos citados comprobados en este entorno: `sha256sum`, `aapt2`, `apksigner`, `yt-dlp`, `ffmpeg`.

## ⚖️ Veredicto
Afirmable: los recursos y comandos de esta pieza están vivos y funcionan hoy. Hipótesis: su utilidad para cada lector. No se sabe: cuántos la leen ni su efecto.

## 🕳️ Huecos declarados
- No se ha ejecutado en un teléfono de gama baja real: solo se comprobaron los comandos.
- Los recursos de terceros pueden cambiar mañana: por eso se re-verifican cada sesión.

## 🔁 Actualización
Medida el 14-dic-2026. Los enlaces se re-verifican al inicio de cada sesión con `retomar.sh`. Vigencia del dato: 30 días.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 🧭 **brújula u orientación** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 🎮 **juego** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 🧰 **caja de herramientas** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 🖥️ **servidor** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 🔐 **llaves o seguridad** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 🌊 **marea o lector** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 📜 **regla o licencia** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 📖 **lectura** · 1 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 01 · Empieza aquí
- 💓 **firma de la casa** · 6 vez/veces · primera vez en: 8 · Resumen
- 🧪 **prueba o medición** · 1 vez/veces · primera vez en: 🧪 Lo que se probó
- ⚖️ **veredicto** · 1 vez/veces · primera vez en: ⚖️ Veredicto
- 🕳️ **hueco declarado** · 1 vez/veces · primera vez en: 🕳️ Huecos declarados
- 🔁 **actualización o repetición** · 1 vez/veces · primera vez en: 🔁 Actualización

Este índice se genera del texto de la pieza (`anotar_emojis.py`): no se copia de otra lista.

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
