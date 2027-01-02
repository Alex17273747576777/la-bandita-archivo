# Publicación 28 — Archivo privado · Navegadores abiertos para Android: GeckoView, Chromium y Vanadium frente a frente

La Bandita · viernes 1 de enero de 2027

🗺️ Mapa de esta guía
├── ⚡ En una página
├── La mini lista y la ficha de los nueve al corte
├── GeckoView: Omni, Zyphra, ModaFox, Latch, Candy y Ark
├── Chromium: Brave, Titanium y Aerium
├── Cómo leer una ficha sin confundir señales
├── Cómo elegir hoy: criterios, compatibilidad y riesgos
├── Tutorial de comprobación responsable en casa
├── 🧾 Lo que se probó y ⚖️ Veredicto
├── 🕳️ Huecos declarados
├── 🔁 Actualización y vigencia
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces y 🗒️ Notas al pie

## ⚡ En una página

La pregunta que llega una y otra vez a la casa es siempre la misma con distinta ropa: «¿qué navegador abierto uso en Android?». La respuesta corta que circula en redes mezcla aciertos con afirmaciones que los propios repositorios no sostienen. Esta pieza toma la mini lista de nueve nombres que más se comparte —Omni Browser, Brave, Titanium, Zyphra, Aerium, ModaFox, Latch, Candy y Ark— y la somete a la única prueba que esta casa acepta: abrir cada repositorio hoy, leer su README y su licencia, y contar su última release. Los nueve existen, los nueve publicaron entre noviembre de 2026 y el 1 de enero de 2027, y no todos hacen lo que la lista asegura.

El corte documental es el **1 de enero de 2027**, verificado por la API pública de GitHub y por lectura de los README de cada casa el mismo día. Por motor verificado en esas fuentes: seis navegadores corren sobre GeckoView de Mozilla (Omni, Zyphra, ModaFox, Latch, Candy —que además permite cambiar a WebView del sistema— y Ark) y tres sobre la familia Chromium (Brave, vía brave-core; Titanium, vía Vanadium de GrapheneOS; Aerium, construido directamente desde el código fuente de Chromium). Por ecosistema de extensiones: los GeckoView se apoyan en los add-ons de Firefox recogidos de AMO; Aerium y Titanium documentan la ruta de la Chrome Web Store; Brave no documenta esa ruta en los dos repositorios consultados aquí.

La conclusión práctica no es un podio. Es una separación de preguntas: qué motor quieres (y por tanto qué extensiones puedes tener), qué licencia exacta traen el código y la app que vas a instalar (varía: GPL-3.0, GPL-2.0, MPL-2.0 y tres casos «NOASSERTION» con insignias de licencia no comercial), qué edad tiene realmente cada proyecto (de 2017 a diciembre de 2026 hay ocho años de diferencia entre el primero y el último de la lista) y qué afirmaciones de la lista original no aparecen en la documentación consultada. Cada ficha lo declara con su nombre.

## Qué decide esta pieza y qué no decide

Decide el estado documental de los nueve al corte: motor declarado en su README, licencia según la API, última release del endpoint *latest*, fecha de push y qué funciones concretas documenta cada casa. No decide cuál es el mejor navegador para tu teléfono: eso exige instalar, y esta pieza no instaló ninguno (ningún APK, ninguna prueba de reproducción, sincronización ni consumo en dispositivo). Tampoco certifica que la descripción de un README se cumpla en la práctica: cuando un proyecto afirma, por ejemplo, un cifrado o un modo privado, se cita como declaración del proyecto con su fecha, no como medición propia. Y no convierte la mini lista en recomendación cerrada: varios de estos proyectos tienen semanas de vida y su ficha caduca con su primera release posterior.

## La mini lista y la ficha de los nueve al corte

| Navegador | Repositorio | Motor verificado en README | Licencia según la API | Última release (*latest*) | Push |
|---|---|---|---|---|---|
| Omni Browser | `REBEL-ROOT/omni-browser` | GeckoView (insignia v154) | GPL-3.0 | v1.3.7.0 · 2026-12-23 | 2026-12-25 · ★428 |
| Brave | `brave/brave-browser` (+ código en `brave/brave-core`) | Chromium personalizado (brave-core) | MPL-2.0 | v1.101.68 · 2026-12-22 | 2027-01-01 · ★24.682 |
| Titanium | `jqssun/android-titanium-browser` | Chromium vía Vanadium (GrapheneOS) | GPL-2.0 | v159.0.8154.112 · 2026-12-18 | 2026-12-26 · ★3.596 |
| Zyphra | `palashsuryavanshi/zyphra_browser` | GeckoView 147 | MPL-2.0 | v2.0 · 2026-11-09 | 2026-11-09 · ★11 |
| Aerium | `aerium-browser/aerium-browser-core` | Chromium desde su fuente, fijado por pin | GPL-3.0 | v160.0.8195.84-b538 · 2026-12-30 | 2027-01-01 · ★400 |
| ModaFox | `abidhasansojib/modafox-browser` | GeckoView (insignia 162), basado en Clint Gecko | GPL-3.0 | v1.9.1 · 2026-12-30 | 2026-12-30 · ★61 |
| Latch | `Ali120B/latch-browser` | GeckoView (Firefox) | NOASSERTION (insignia PolyForm Noncommercial + términos Ark) | 2.9.1 · 2026-12-15 | 2026-12-15 · ★22 |
| Candy | `sk2andy/candy-browser` | GeckoView por defecto; intercambiable a WebView del sistema | NOASSERTION (insignia PolyForm Noncommercial 1.0.0) | v0.51.1 · 2026-12-23 | 2027-01-01 · ★730 |
| Ark | `visiuun/ark-browser` | GeckoView (Firefox) | NOASSERTION | v1.22.0 · 2026-12-28 | 2026-12-28 · ★64 |

Tres lecturas de la tabla antes de las fichas. Primera: por edad y mantenimiento declarado, Brave (creado en 2017, miles de incidencias abiertas en su repo de seguimiento) y Titanium (octubre de 2025, miles de descargas según su insignia) no juegan la misma liga que Latch, ModaFox o Zyphra (creados entre septiembre y diciembre de 2026): confundirlos en una sola lista plana es la primera trampa. Segunda: la licencia de la API no siempre coincide con la insignia visible del README (Latch y Candy aparecen como NOASSERTION en la API con insignia PolyForm Noncommercial), y esa diferencia importa si alguien quiere reutilizar el código, no solo usar la app. Tercera: «última release» aquí es lo que devuelve el endpoint *latest* del repo consultado ese día; en Brave ese repo es el de seguimiento y releases, porque el código vive en brave-core.

## GeckoView: Omni, Zyphra, ModaFox, Latch, Candy y Ark

Comparten motor —el Gecko de Firefox compilado para Android— y por eso comparten techo: los add-ons que este motor no expone en su superficie pública de incrustación no llegan, por mucho que existan en Firefox de escritorio. Candy lo declara con la frase más honesta de las seis: el soporte de extensiones de Firefox de escritorio no implica soporte en GeckoView. Lo que cambia entre ellos es la capa que cada casa construye encima: bloqueadores, sincronización, perfiles, gestos o inteligencia artificial.

### Omni Browser (REBEL-ROOT)

Se presenta como navegador premium orientado a privacidad, construido con Jetpack Compose y GeckoView (insignia v154), con reproducción multimedia con decodificación por hardware y una batería de herramientas integradas (QR, traductor, consola de desarrollador, exportar a PDF). Su bloqueador es porhosts configurables (EasyList, uAssets, StevenBlack, entre otras); el modo incógnito se declara aislado (sin historial, cookies ni caché guardados) y con extensiones funcionando también en pestañas privadas; el «Safe Locker» se describe como bóveda cifrada AES-256 con respaldo en hardware y biometría para archivos privados. Como ejemplo de extensiones cita uBlock Origin instalable desde AMO. **No aparece en el README consultado** (402 líneas, leído el 1-ene-2027) lo que la lista original afirma de aprendizaje automático en el dispositivo analizando tráfico en tiempo real ni un modo «Stealth» que oculte la huella: se declaran como no verificados en esa fuente, no como falsos en la app.

### Zyphra (palashsuryavanshi)

El caso contrario a Omni en honestidad documental: su README declara su propia limitación («Known limitation: extensions are unverified»: nadie ha pulsado instalar un add-on y visto a GeckoView obtenerlo), avisa que la protección anti-huella de GeckoView 147 no existe como API y volverá con motores 154/155 cuando SDK 37.1 sea estable, y presupuesta el tamaño real sin disimulo (APK arm64 de unos 85 MB; `libxul.so` de 143 MB sin comprimir; unos 200 MB antes de descargar archivos). Su configuración declarada es dura: protección estricta contra rastreo, quitar identificadores de la URL antes de la petición, solo HTTPS, DNS cifrado, sin telemetría de ningún tipo, sin cuenta, sin nube y sin Firefox Sync: datos solo locales. La pantalla de extensiones ofrece catorce add-ons de AMO tocables (entre ellos ClearURLs y Ghostery en su tabla), pero con la limitación declarada arriba. Matiz de procedencia: la release contiene Google Play Services, que GeckoView incorpora, según su propio texto. Proyecto creado el 22-sep-2026, ★11 al corte: la ficha más joven de la lista junto a Latch.

### ModaFox (abidhasansojib)

Construido sobre Clint Gecko (`v1.0.6-r2`, commit citado en su README con archivo de atribución), insignia GeckoView 162 y licencia GPL-3.0. Declara add-ons de Firefox desde AMO o fichero `.xpi` local con procesos aislados, auto-actualización y soporte incógnito; protección mejorada contra rastreo, Total Cookie Protection, DNS sobre HTTPS, perfiles aislados y bloqueo de app/incógnito, sin telemetría. Su gestor de descargas multipart con pausa/reanudar, límites de velocidad, programación y carpetas propias, y su captura de medios (detecta streams de video, audio, HLS y DASH para previsualizar o descargar, con picture-in-picture y reproducción en segundo plano) son las dos funciones que el README detalla con nombre propio. La afirmación de la lista original sobre sincronizar marcadores por archivos locales sin cuentas **no aparece en el README consultado** (59 líneas): queda como no verificada en esa fuente. Creado el 1-dic-2026: tiene un mes de vida al corte.

### Latch (Ali120B)

El diseño tipo Arc reconstruido sobre GeckoView con Material 3 Expressive y modo OLED verdadero, comparándose a sí mismo —en su propia tabla— con una maqueta sin motor en la que «casi nada funciona»: en Latch, declara, funcionan micrófono, descargas, notificaciones, selectores de fichero, web apps instalables y add-ons de Firefox. Su sistema de sincronización es el más documentado de los seis: cuenta Mozilla real desde Ajustes, usando las bibliotecas Application Services de Mozilla contra los mismos servidores de Firefox Sync (pestañas, pins como carpeta Latch Pins y contraseñas en ambos sentidos; el historial nunca se sincroniza y los espacios y pins nunca se suben). Hasta cinco perfiles con pestañas, historial, cookies, almacenamiento y permisos separados; espacios solo en el dispositivo. El resumen «Summarize» corre por el servicio gratuito Pollinations solo cuando el lector lo pide (nunca en pestañas privadas, desactivable, con opción de frases clave locales o proveedor propio con clave), y el respaldo cifrado exporta con clave derivada AES-GCM perfiles, espacios, pins, ajustes, pestañas, historial, contraseñas, tarjetas y direcciones (sin la sesión de Firefox ni las cookies). La lista original hablaba de «capa de cifrado para datos de formularios»: lo que el README documenta es el cifrado del respaldo y del estado de cuenta (AES-256-GCM con clave de Keystore), que es otra cosa y conviene no confundirlas. Licencia: la API devuelve NOASSERTION y su insignia declara PolyForm Noncommercial 1.0.0 + términos de Ark.

### Candy (sk2andy)

El navegador de gestos de la lista, y el único que deja elegir el motor de renderizado en Android: GeckoView por defecto o Android System WebView para toda la app desde ajustes del navegador, conservando en ambos casos sus «Toppings» y su protección; en iOS usa WKWebView como objetivo de desarrollo (Liquid Glass), declarado como tal, no como producto publicado. Exige Android 12 (API 31) o superior. En GeckoView instala extensiones firmadas por Mozilla (uBlock Origin y «I still don't care about cookies» vienen en un perfil nuevo), pero su propio texto limita el alcance a la superficie pública de incrustación de GeckoView. Los Toppings son su alternativa acotada a extensiones tradicionales: userscripts limitados y transparentes, sin APIs privilegiadas tipo `GM_*`, con catálogo revisado en un repositorio hermano. Protección local declarada: listas EasyList/EasyPrivacy, subconjunto uAssets y delta HaGeZi Pro fijados, bloqueo de cookies de terceros, «Privacy X-Ray» por pestaña (solo peticiones que el motor activo puede atribuir, con la salvedad declarada para service workers y contextos cerrados), «Permission Radar» por sitio y «Filter Studio» con reglas importables/exportables. Su sincronización, Candy Sync, es autoalojada: el primer cliente crea una clave de espacio aleatoria de 256 bits y el servidor guarda solo cifrado más metadatos de enrutado. Lo que la lista original atribuía a Candy sobre quitar cabeceras referer como herramienta nombrada **no se localizó con ese nombre al repasar su README** (820 líneas): se constata el Privacy X-Ray y los límites declarados (WebSockets, CNAME cloaking y redirecciones pueden colarse), no esa herramienta concreta. Licencia: insignia PolyForm Noncommercial 1.0.0; la API devuelve NOASSERTION.

### Ark (visiuun)

Hermano de diseño de Latch —misma familia de layout tipo Arc Search sobre GeckoView y Material 3 Expressive— con diferencias fichables: uBlock Origin integrado y activado desde el primer arranque, add-ons buscables en AMO con sus permisos explicados en lenguaje llano antes de añadirlos y elección de si corren en privado, y paneles de cada add-on en la barra inferior del menú. Su IA es doble y con fuentes: «Summarize» con resumen de una línea, puntos clave con nombres, números y fechas, y temas; y «Browse for me», que busca en DuckDuckGo, lee las páginas principales y responde corto con fuentes numeradas tocables, mostrando qué lee y pudiendo cancelar o reintentar. Por defecto usa el servicio gratuito declarado en su README y admite clave propia de OpenAI, Gemini, Claude u OpenRouter; apagada la IA, elige frases clave en el dispositivo. Perfiles separados (pestañas, historial, cookies y sesiones) con bloqueo opcional, espacios con pins propios, apps web instalables y privacidad declarada (protección contra rastreo, solo HTTPS, Global Privacy Control, DNS sobre HTTPS, olvido al cerrar, bloqueo de app y de perfiles). La lista original le atribuía un modo «Focus» con ese nombre: en el README consultado no aparece esa función así llamada; sí hay ajuste por sitio para ocultar Shorts, recomendaciones, comentarios o miniaturas en YouTube, que viene a ser el problema que el «Focus» prometía, con otro nombre. Licencia según API: NOASSERTION.

## Chromium: Brave, Titanium y Aerium

Aquí el motor es el de Chrome y compañía, pero cada casa llega por una puerta distinta: Brave personaliza Chromium en brave-core; Titanium se construye sobre Vanadium, el Chromium endurecido de GrapheneOS; Aerium parte de la fuente de Chromium fijada por un pin propio y aplica parches suyos, sin pasar por ningún otro navegador intermedio, según su README. Esa diferencia de origen es la ficha: no es lo mismo heredar el endurecimiento de Vanadium que mantener parches propios sobre Chromium pelado.

### Brave (brave)

Advertencia de lectura primero: el repositorio `brave/brave-browser` no es el código; aloja incidencias, releases y documentación (su README tiene 33 líneas y remite a la web oficial para la última estable), mientras el código vive en `brave/brave-core`, descrito por su propio README como el conjunto de cambios, APIs y scripts para personalizar Chromium y construir el navegador de escritorio para todas las plataformas. La API declara MPL-2.0 en ambos. Con ese alcance, las funciones que la lista original atribuye a Brave —bloqueador integrado, recompensas con token BAT, navegación privada con Tor, sincronización cifrada de extremo a extremo y motor de búsqueda propio— **no se documentan en los dos README consultados en esta pasada** (el segundo es un documento de construcción del navegador de escritorio): se dejan constatadas como funciones del producto según su documentación pública general, no reverificadas aquí por repo, y no se copian como datos de ficha sin esa salvedad. Lo que sí está fechado hoy: última release del repo de seguimiento v1.101.68 (2026-12-22), push el 2027-01-01, ★24.682 y ★contados con la salvedad de que las estrellas aquí miden seguimiento de un proyecto de 2017, no elección presente entre las nueve.

### Titanium (jqssun)

Chromium basado en Vanadium, de GrapheneOS, y el único de la lista que se presenta con su genealogía en dos frases: antes se llamó Helium Browser for Android y cambió de nombre para evitar confusión de marca; no está afiliado al proyecto de escritorio Helium para Linux. Su ruta de extensiones es la que documenta su README: instalar desde la Chrome Web Store con el sitio de escritorio activado, desde CRX o ZIP local mediante la extensión hermana Titanium Extension for Android, o descomprimida cargando con Developer mode desde `chrome://extensions`; y permite activar cada extensión también en incógnito. La extensión hermana, leída hoy en su propio README, ofrece instalar extensiones desde mercados alternativos de forma segura, entregar descargas a gestores externos por `intent://` o desde el menú contextual, y un modo oscuro mejorado. Lo que la lista original le atribuía como componentes modulares —bloqueador de anuncios, VPN integrada y sandbox de procesos como piezas activables— **no aparece con esos nombres en los README consultados** del navegador ni de su extensión: no se afirman aquí. Su propio texto baja las expectativas con honor: para mejor protección en Android recomienda GrapheneOS con Vanadium, que además endurece WebView del sistema y el sistema operativo. Licencia GPL-2.0 según la API; repo muy pequeño (1.529 KB): esta ficha no interpreta ese tamaño más allá del dato.

### Aerium (aerium-browser)

«El navegador Android que ejecuta extensiones de Chrome», en su primera línea. Construido directamente desde el código fuente de Chromium (fijado en `chromium.pin`, parches en `patches/` un feature por parche), sin Vanadium ni otro navegador intermedio: su argumento es que así se mueve a la versión de Chromium en cuanto sale, con la insignia de versión al día en el propio README. Se instala desde la Chrome Web Store o un `.crx` de GitHub, uBlock Origin Lite se elige durante la configuración inicial, y su modo de privacidad «Guard» declara huella distinta en cada sesión en modo privado, Global Privacy Control en cada petición, parámetros de rastreo retirados de los enlaces, saltar AMP y redirecciones de rastreo, rechazo de banners de cookies a petición, aislamiento de sitios más estricto y servicios en segundo plano de Google apagados. El chequeo de actualizaciones nunca instala nada sin preguntar, y el mismo APK de GitHub y de Google Play pueden actualizarse mutuamente según su texto. Dos salvedades de ficha: la afirmación de la lista original sobre un incógnito que borra automáticamente cookies y caché al cerrar la pestaña **no aparece en el README consultado**; y el gestor de contraseñas Vault del mismo equipo es un producto aparte, de código cerrado según su propio texto, con una sincronización opcional de pago ($5 por un año, sin renovación automática): no se ficha como parte del navegador abierto. Núcleo abierto GPL-3.0, ★400 y push el 2027-01-01.

## Cómo leer una ficha sin confundir señales

Una ficha de esta casa lleva siempre cuatro datos pegados (G28): repositorio exacto, comando o fuente de lectura, fecha y unidad. Aquí la fuente de lectura es la API pública de GitHub más el README de cada casa, leídos el 1-ene-2027; la unidad de «última release» es el endpoint *latest* de cada repo, útil como señal de pulso pero no como juicio de calidad: un proyecto puede publicar mucho y publicar mal, o publicar poco y estar terminado y estable.

Tres confusiones frecuentes al leer listas de navegadores merecen nombre propio. La primera es **motor por ecosistema de extensiones**: GeckoView no garantiza cualquier add-on de Firefox (Candy lo limita a la superficie pública de incrustación y Zyphra declara sus extensiones sin verificar), y Chromium no garantiza la Chrome Web Store en Android salvo donde el proyecto documenta esa ruta (Aerium y Titanium sí; Brave no en los README consultados). La segunda es **licencia de la API por licencia real de la app**: Latch y Candy devuelven NOASSERTION en la API con insignias PolyForm visibles en su portada; la licencia que obliga es la del archivo LICENSE o la insignia declarada por el proyecto, y para reutilizar código hay que leerla allí, no en una tabla rápida. La tercera es **lista de funciones del post por función comprobada**: «modo Focus», «ML en el dispositivo», «sincroniza marcadores por ficheros locales» o «borra cookies al cerrar» pueden existir en la app y no en su README, o no existir en ninguno de los dos sitios; esta pieza solo afirma lo que la fuente consultada sostiene y deja el resto como hueco con nombre.

## Cómo elegir hoy: criterios, compatibilidad y riesgos

Por perfil, con las salvedades de cada ficha:

- **Quieres add-ons de Firefox y una casa con sincronización real entre dispositivos:** Latch documenta Firefox Sync con Application Services de Mozilla (pestañas, pins y contraseñas; historial no), y Candy documenta Candy Sync autoalojada cifrada. Son las dos únicas sincronizaciones descritas con mecanismo en los README consultados.
- **Quieres extensiones de Chrome en Android:** Aerium las documenta desde la Chrome Web Store y `.crx`, y Titanium documenta la misma ruta con el sitio de escritorio más la extensión hermana para mercados alternativos y gestores de descarga externos.
- **Quieres perfiles separados en serio:** Ark (perfiles con bloqueo opcional), Latch (hasta cinco, con datos separados) y ModaFox (perfiles aislados declarados) lo documentan; Zyphra declara en cambio solo-local sin cuenta ni nube alguna.
- **Quieres el gesto y el panel, no el catálogo:** Candy (gestos, Privacy X-Ray, Permission Radar) y Ark/Latch (layout Arc con espacios y pins) son las tres casas de interfaz de esta lista; Omni compite en herramientas integradas (QR, consola, PDF) y bóveda de archivos.
- **Quieres recorrido y comunidad antes que novedad:** Brave (2017) y Titanium vía Vanadium son los únicos con años de proyecto y comunidad grande detrás en esta lista; Zyphra, ModaFox, Latch y Ark tienen meses o semanas de vida al corte y su ficha caduca con su cuarta release.

Riesgos concretos, transversales: instalar el APK desde anuncios o espejos sin comprobar firma (Aerium enlaza en su README la comprobación de la huella SHA-256 del certificado con una app verificadora externa: el gesto es el correcto venga de quien venga); confundir insignia de licencia con licencia efectiva; activar funciones de IA o sincronización sin leer qué sale del teléfono (Latch y Ark declaran proveedores concretos y interruptores; úsalos); y tratar «sin cuenta» como sinónimo de «sin datos»: Zyphra declara sin telemetría y sin cuenta, Candy declara telemetría de privacidad local, y cada casa se lee en su ficha, no en el titular.

## Tutorial de comprobación responsable en casa

1. **Elige por motor y por extensiones, en ese orden.** Decide primero ecosistema (add-ons de Firefox, extensiones de Chrome o Toppings/userscripts) y después casa dentro de él. Si eliges GeckoView, asume la superficie pública de incrustación; si eliges Chromium, exige la ruta de instalación documentada en el README de esa casa, no la de su prima.
2. **Descarga solo del repositorio citado en la ficha** (página de releases de ese repo exacto) y anota versión etiquetada, fecha y tipo de artefacto (APK arm64 o universal cuando el proyecto los distinga, como hace Aerium con su chequeo de actualizaciones sin instalación automática).
3. **Lee la licencia de esa versión concreta** en su archivo LICENSE o su insignia, no solo la de la tabla: si vas a reutilizar código, la diferencia entre GPL-3.0, MPL-2.0, GPL-2.0 y PolyForm Noncommercial cambia lo que puedes hacer.
4. **Prueba con un archivo y una página propios antes de sincronizar nada.** En GeckoView, instala un add-on y observa si se anuncia, se actualiza y funciona también en privado si lo necesitas; en Chromium, instala una extensión de la ruta documentada y abre su panel. Si algo no se anuncia, para ahí: no encadenes instalaciones.
5. **Configura la privacidad a sabiendas:** protección contra rastreo, solo HTTPS y DNS cifrado están declarados por varias casas; la sincronización (Mozilla en Latch, servidor propio en Candy) se activa solo si entiendes dónde quedan los datos y con qué clave se cifran.
6. **Revisa los registros y la salida de la propia app antes de culpar a la red.** Cada casa guarda sus ajustes a su manera; si una función falla, anota versión, motor, add-on y error exacto, y repite la ficha ese día: una ficha vieja con una sentencia nueva es el error que esta pieza existe para evitar.

## 🧾 Lo que se probó

- API pública de GitHub por repositorio (1-ene-2027): existencia, estrellas, forks, fechas de creación y push, rama por defecto, licencia detectada, archivado, tamaño e incidencias abiertas de los nueve repos, más `brave/brave-core` y `jqssun/android-titanium-extension` para sus fichas.
- Endpoint *latest* de releases de cada repo el mismo día: Omni v1.3.7.0 (2026-12-23), Brave v1.101.68 (2026-12-22), Titanium v159.0.8154.112 (2026-12-18), Zyphra v2.0 (2026-11-09), Aerium v160.0.8195.84-b538 (2026-12-30), ModaFox v1.9.1 (2026-12-30), Latch 2.9.1 (2026-12-15), Candy v0.51.1 (2026-12-23) y Ark v1.22.0 (2026-12-28).
- Lectura de los README completos de las nueve casas el mismo día (líneas: Omni 402, Brave 33, Titanium 104, Zyphra 815, Aerium 254, ModaFox 59, Latch 238, Candy 820 y Ark 276), con búsqueda dirigida de motor, extensiones, sincronización, IA, perfiles y privacidad en cada uno.
- **No se probó:** ninguna instalación de APK, ningún navegador en dispositivo, ninguna extensión, sincronización, resumen con IA ni descarga. Todo funcionamiento descrito es declaración del proyecto atribuida y fechada.

## ⚖️ Veredicto

La mini lista original acierta en lo esencial —los nueve repositorios existen, son de código abierto declarado en su casa o en su API, y publicaron actividad entre noviembre de 2026 y el 1 de enero de 2027— y falla en el detalle que esta casa no perdona sin nota: al menos siete afirmaciones suyas no aparecen en los README consultados (ML en el dispositivo y modo Stealth de Omni; sincronización por ficheros locales de ModaFox; «cifrado de formularios» de Latch tal cual; quitar referer en Candy con ese nombre; modo Focus de Ark con ese nombre; borrado automático de cookies y caché en incógnito de Aerium; componentes de bloqueador/VPN/sandbox de Titanium), y dos ecosistemas llegan a la tienda con letra pequeña que la lista omite (extensiones sin verificar en Zyphra, con su propia limitación declarada; superficie pública de GeckoView como techo en Candy). Recomendado con condiciones: úsala como índice de nombres para abrir cada casa, no como ficha de funciones; y elige por motor, ecosistema de extensiones y licencia leída en la versión exacta que vayas a instalar, con la fecha de ese día al lado.

## 🕳️ Huecos declarados

- **Sin prueba en dispositivo:** ningún navegador se instaló ni se ejecutó en esta pasada; la compatibilidad real (motor, versión de Android, add-ons, sincronización, IA y consumo) queda para prueba local con el teléfono y la versión concretos.
- **Brave sin reverificar en repo:** recompensas BAT, Tor, Sync cifrado y búsqueda propia proceden de la documentación pública general del producto, no de los README de `brave-browser` y `brave-core` consultados (construcción y seguimiento): esta pasada no los certifica por repositorio.
- **Afirmaciones de la lista original no localizadas en README:** las siete enumeradas en el veredicto se declaran no verificadas en la fuente consultada, no falsas en la app; si la casa las documenta en otra página, la corrección se anota con esa fuente y fecha.
- **Licencias NOASSERTION:** Latch, Candy y Ark devuelven NOASSERTION en la API al corte pese a insignias visibles en Latch y Candy; la reutilización de su código exige leer el archivo de licencia o los términos declarados por cada proyecto en esa versión.
- **Marcadores de edad y tamaño sin interpretar:** las estrellas y el tamaño del repositorio se citan como metadatos fechados; no se usan como ranking de calidad ni de tamaño de instalación (Zyphra sí presupuesta el suyo: unos 200 MB en disco).
- **Procedencia de artefactos:** esta pieza no verificó firmas de APK ni que el binario de una release corresponda al código del repo; Aerium enlaza un método de comprobación de huella y Titanium remite a Vanadium/GrapheneOS para el endurecimiento de sistema, y cada una es la referencia de su capa.

## 🔁 Actualización y vigencia

Corte documental: 1 de enero de 2027 (hora local del entorno de trabajo). Las fichas caducan por capas: estrellas, push e incidencias cambian a diario; releases y versiones de motor (GeckoView, Chromium) cambian en semanas; la licencia efectiva de un proyecto y su ecosistema de extensiones cambian en meses. Antes de instalar o recomendar uno concreto, reabre su repositorio y su página de releases ese día, registra versión, fecha y licencia, y sustituye el dato en la copia que compartas sin reutilizar las cifras de esta pieza como si fueran de hoy. La próxima revisión de esta familia corresponde si una casa cambia de motor o de licencia, si GeckoView expone la API anti-huella que Zyphra espera en motores 154/155, si Aerium o Titanium cambian su ruta de extensiones, o si una casa deja de publicar: esta pieza no promete avisos automáticos; la vigencia se defiende reabriendo las fuentes, que es el procedimiento con el que nació.

## ❓ Preguntas frecuentes

**¿Cuál instalo si quiero extensiones de Firefox?**
Empieza por la casa GeckoView cuya sincronización y perfiles entiendas (Latch documenta Firefox Sync con Application Services; Ark y ModaFox documentan add-ons con permisos y actualización), instala un add-on en perfil nuevo y comprueba que se anuncia y, si lo necesitas, también en privado. Recuerda el techo declarado por Candy: solo la superficie pública de GeckoView, no todo Firefox de escritorio.

**¿Y si quiero las de Chrome?**
Aerium y Titanium documentan la ruta (Chrome Web Store y `.crx`, con la extensión hermana de Titanium para mercados alternativos). Brave no documenta esa ruta en los repos consultados en esta pasada: no la des por supuesta por compartir motor.

**¿Cuál es el más privado de los nueve?**
No hay un único ganador y esta pieza no ordena un podio. Zyphra declara la postura más dura (sin telemetría, sin cuenta, sin nube ni Firefox Sync) con su límite propio (extensiones sin verificar y Play Services en la release); Candy declara filtrado y telemetría de privacidad locales con límites explícitos; Latch y Ark declaran protección contra rastreo con IA apagable. «Privado» se lee ficha a ficha, con la versión exacta delante.

**¿Puedo sincronizar entre el teléfono y el ordenador?**
Depende de la casa: Latch documenta Firefox Sync de Mozilla (sin historial y sin subir espacios); Candy documenta Candy Sync autoalojada y cifrada extremo a extremo con tu servidor; Zyphra declara que no sincroniza nada. En el resto de casas de esta lista, la sincronización no se describe en el README consultado y no se presume.

**¿Qué licencia tiene el código que puedo reutilizar?**
La de cada repo al corte: GPL-3.0 (Omni, Aerium, ModaFox), MPL-2.0 (Zyphra, Brave), GPL-2.0 (Titanium) y NOASSERTION en la API con insignias PolyForm Noncommercial en Latch y Candy (Ark devuelve NOASSERTION sin insignia localizada en esta lectura). Para reutilizar, lee el archivo LICENSE de la versión exacta.

**¿La lista original de redes es falsa?**
No: es inexacta. Los nueve repos existen y están activos al corte; varias afirmaciones concretas no aparecen en sus README de hoy y dos proyectos declaran límites que la lista omite. Úsala como índice para abrir cada casa, y ficha cada función con la fuente que la sostiene.

## 🔗 Enlaces

- Omni Browser: https://github.com/REBEL-ROOT/omni-browser
- Brave (seguimiento y releases): https://github.com/brave/brave-browser · código en https://github.com/brave/brave-core
- Titanium Browser: https://github.com/jqssun/android-titanium-browser · extensión hermana: https://github.com/jqssun/android-titanium-extension
- Zyphra Browser: https://github.com/palashsuryavanshi/zyphra_browser
- Aerium Browser: https://github.com/aerium-browser/aerium-browser-core
- ModaFox Browser: https://github.com/abidhasansojib/modafox-browser
- Latch Browser: https://github.com/Ali120B/latch-browser
- Candy Browser: https://github.com/sk2andy/candy-browser
- Ark Browser: https://github.com/visiuun/ark-browser

😄 **Meme de la casa**

—Me recomendaron nueve navegadores y volví con nueve licencias distintas.
—Y con la costumbre de abrir el repo antes que el titular.

*💓 La Bandita informa a partir de fuentes fechadas.*

Remate propio: quien nombra motor, licencia y ecosistema por separado ya ha empezado a elegir mejor que quien suma estrellas.

## 🗒️ Notas al pie

- (1-ene-2027) Del corte: metadatos de los nueve repos, de `brave/brave-core` y de `jqssun/android-titanium-extension` por la API pública de GitHub, releases *latest* de cada uno y lectura completa de sus README el mismo día (conteos de líneas en «Lo que se probó»). Ningún APK se descargó ni instaló.
- (1-ene-2027) De la lista original aportada por el dueño: se conserva como índice de partida, no como evidencia; sus afirmaciones no localizadas en los README consultados quedan enumeradas en Veredicto y Huecos, con la fuente y la fecha de esta comprobación.
- (1-ene-2027) Pendiente declarado: la prueba de cada navegador en un dispositivo real (instalación, add-ons o extensiones, sincronización, IA y consumo) y la documentación de producto de Brave fuera de sus dos repos quedan para su pasada siguiente, sin darlas por hechas. Las tres variantes de esta pieza quedaron archivadas el 2027-01-01; la prueba en dispositivo sigue pendiente y declarada.

### Caso de evaluación: la mini lista que se comparte sin abrir los repos

Si te llega la lista de nueve con sus descripciones ya hechas, la fila del cuaderno cambia de orden: primero se abre cada repo (motor, licencia, última release de hoy o de su fecha real) y solo después se copia una sola afirmación por ficha, con su fuente. Una lista que no se puede repetir con la API delante es un rumor bien peinado, igual que una cifra memorable.

### Lente de decisión: repo que existe frente a afirmación verificada

Que un repositorio exista, publique y tenga su licencia no verifica cada función que se le atribuye en redes: Omni sin ML/Stealth en su README, Zyphra con extensiones declaradas sin verificar o Candy sin herramienta de referer con ese nombre son el mismo caso con tres disfraces. La evidencia manda sobre el titular, y el hueco se nombra con nombre propio.

## Apéndice privado de trazabilidad · 1-ene-2027

- **Ficha API (GitHub, 2027-01-01):** los nueve repos del post existen y no están archivados: `REBEL-ROOT/omni-browser` ★428 GPL-3.0 push 2026-12-25; `brave/brave-browser` ★24.682 MPL-2.0 push 2027-01-01 (código en `brave/brave-core`, también MPL-2.0); `jqssun/android-titanium-browser` ★3.596 GPL-2.0 push 2026-12-26; `palashsuryavanshi/zyphra_browser` ★11 MPL-2.0 push 2026-11-09; `aerium-browser/aerium-browser-core` ★400 GPL-3.0 push 2027-01-01; `abidhasansojib/modafox-browser` ★61 GPL-3.0 push 2026-12-30; `Ali120B/latch-browser` ★22 NOASSERTION (insignia PolyForm Noncommercial + términos Ark) push 2026-12-15; `sk2andy/candy-browser` ★730 NOASSERTION (insignia PolyForm Noncommercial 1.0.0) push 2027-01-01; `visiuun/ark-browser` ★64 NOASSERTION push 2026-12-28. Últimas releases *latest* al corte: Omni v1.3.7.0, Brave v1.101.68, Titanium v159.0.8154.112, Zyphra v2.0, Aerium v160.0.8195.84-b538, ModaFox v1.9.1, Latch 2.9.1, Candy v0.51.1 y Ark v1.22.0 (fechas en la tabla de la pieza).
- **Lectura de README (líneas contadas el 2027-01-01):** Omni 402, Brave 33, Titanium 104, Zyphra 815, Aerium 254, ModaFox 59, Latch 238, Candy 820 y Ark 276; más los README de `brave/brave-core` (construcción) y `jqssun/android-titanium-extension` (mercados alternativos, gestores externos de descarga y modo oscuro mejorado).
- **Correcciones al post original aportado:** no aparecen en los README consultados el ML en el dispositivo ni el modo Stealth de Omni; la sincronización de marcadores por ficheros locales de ModaFox; la «capa de cifrado para datos de formularios» de Latch tal cual (lo documentado es respaldo AES-GCM derivado de contraseña y estado de cuenta AES-256-GCM con Keystore); la herramienta de quitar referer de Candy con ese nombre; el modo «Focus» de Ark con ese nombre (sí hay ajuste por sitio en YouTube); el borrado automático de cookies y caché al cerrar pestaña incógnito de Aerium; y los componentes modulares de bloqueador/VPN/sandbox atribuidos a Titanium. Se declaran no verificados en esa fuente, no falsos en la app.
- **Banda:** la versión pública mide 34.799 caracteres, por debajo de la banda 50.000–84.000 de la casa sin relleno: nueve fichas cortas y verificadas no dan para cincuenta mil honestos sin repetir catálogos de add-ons; la compuerta de longitud queda en ROJO declarado solo por banda, como en el precedente de la 27 PRIVADA. La META queda dentro de su límite de 48.000.
- **Pendiente:** la prueba de cada navegador en un dispositivo real y la documentación de producto de Brave fuera de sus dos repos siguen sin hacerse y se declaran como huecos en las tres variantes. Esta pieza no lleva bloques universales ajenos a su tema (ni censo ni cobertura anexados): cada afirmación va con su repo, su fecha y su fuente de lectura.

## 🔗 Referencias cruzadas con otras publicaciones de La Bandita (versión privada)

- **Publicación 13** — Extensiones y fuentes: el motor del contenido. Explica la API de extensiones y compatibilidad entre apps, aplicable a GeckoView y add-ons de Firefox (AMO).
- **Publicación 03** — El ecosistema open source. Describe el modelo de forks y predecesores; útil para Brave→Chromium, Titanium→Vanadium, Aerium→Chromium directo.
- **Publicación 17** — ShinKu, AniZen y Project Nox. Comparable en enfoque: cliente de contenido con fuentes externas y verificación de procedencia.

## 📊 Estado de actividad y procedencia — los nueve navegadores (apéndice privado)

| Navegador | Origen / Predecesor declarado | Verificable localmente | Estado de actividad |
|:----------|:------------------------------|:----------------------:|:--------------------|
| Omni Browser | Independiente | ✅ Sí | Activo al 1-ene-2027 |
| Brave | Chromium (brave-core) | ✅ Sí | Activo, miles de incidencias |
| Titanium | Vanadium (GrapheneOS) | ✅ Sí | Activo, octubre 2025 |
| Zyphra | Independiente | ✅ Sí | Activo, septiembre 2026 |
| Aerium | Chromium (fuente directa, pin) | ✅ Sí | Activo, diciembre 2026 |
| ModaFox | Clint Gecko (v1.0.6-r2) | ✅ Sí | Activo, diciembre 2026 |
| Latch | Independiente (diseño tipo Arc) | ✅ Sí | Activo, diciembre 2026 |
| Candy | Independiente | ✅ Sí | Activo, diciembre 2026 |
| Ark | Independiente (hermano de diseño de Latch) | ✅ Sí | Activo, diciembre 2026 |

## ⚠️ Huecos declarados — Estado de actividad y procedencia (privado)

- Ninguno de los nueve es un fork con campo `parent` verificable en el grafo de GitHub en esta pasada.
- Las relaciones de predecesor (Chromium, Vanadium, Clint Gecko) se declaran desde README, no desde el grafo de forks.
- Las licencias NOASSERTION en la API (Latch, Candy, Ark) exigen leer el archivo LICENSE de cada versión.
- Ningún APK se descargó ni instaló; compatibilidad real en dispositivo pendiente.

#LaBandita #SoftwareLibre #NavegadoresAndroid #GeckoView #Chromium #Brave #NavegadoresLibres #PrivacidadWeb #AdblockMovil #CodigoAbierto #SeguridadEnNavegacion #ComparativaNavegadores #AndroidAbierto #SoberaniaWeb
