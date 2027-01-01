# Publicación 23 — AniZen: cliente de video en Android, su cadena de forks y el tronco Mihon · adaptación para Meta

La Bandita · 31 de diciembre de 2026

Adaptación para Meta: se conservan el mapa, las fichas de la cadena de video con versión, fecha y licencia, el diagrama de parentesco, las novedades del tronco Mihon, el reconocimiento, el veredicto, los huecos y las diez preguntas frecuentes.

🗺️ Mapa de esta guía
├── ⚡ En una página
├── AniZen hoy: ficha, versiones y mantenimiento
├── La cadena de video: del tronco Mihon a AniZen y Hikaru
├── Antecedentes y bifurcaciones de video
├── Novedades de la rama Mihon: versiones estables, preview y futuro anunciado
├── Reconocimiento: legado de Aniyomi, TachiyomiSY, Komikku y ShinKu
├── Cómo elegir hoy: criterios, compatibilidad y riesgos
├── Tutorial de evaluación responsable en casa
├── 🧾 Lo que se probó
├── ⚖️ Veredicto
├── 🕳️ Huecos declarados
└── 🔁 Actualización y vigencia, ❓ Preguntas frecuentes y 🔗 Enlaces

## ⚡ En una página

AniZen es hoy un cliente personal de anime y películas para Android, publicado por `salmanbappi/AniZen` bajo licencia Apache-2.0. Su propio README lo define como un proyecto construido por una sola persona sobre la base de Aniyomi y Anikku, con reproductor propio muy trabajado, descargas reanudables y compilaciones preview además de la línea estable.

El corte documental es el **31 de diciembre de 2026**. Cada proyecto citado se reverificó ese día contra la página de su repositorio, sus releases públicas y su archivo de licencia, con la API de GitHub para los datos principales y lectura directa de README y fuentes de compilación cuando la ficha lo exigía.

La idea central que ordena la pieza es sencilla: **AniZen no nació en el aire**. Detrás hay una cadena con nombre y fecha —Mihon como tronco de lectura, Aniyomi como puente que añadió video, Anikku como versión recortada solo a video dentro de la organización Komikku, y una generación de forks que en 2026 se dispersó en Animiru, Animetail, Tadami, AniZen y su pariente cercano Hikaru—.

Lo que no encontrarás en esta publicación: enlaces a sitios de video, listas de extensiones para descargar contenido, instrucciones para acceder a material no autorizado ni promesas de que un repositorio seguirá vivo el año próximo. AniZen, como cualquier cliente, no convierte en legal ni en permanente el contenido al que apunte una extensión o un servidor externo.

## AniZen hoy: ficha, versiones y mantenimiento

### Qué es AniZen y qué problema intenta resolver

AniZen se presenta en su README como un cliente personal de anime y cine para Android, construido con Jetpack Compose y centrado en un reproductor con muchas opciones: escalado Anime4K con niveles y modos, interpolación de movimiento hasta la tasa de refresco de la pantalla, ajustes de imagen con tarjetas de filtros, salto de introducciones con AniSkip, capítulos de relleno omitibles según el seguimiento, imagen en imagen, edición de configuración del reproductor basado en mpv y subtítulos externos cargados sobre la marcha.

Su público natural es quien ya tiene una fuente legítima a mano —archivos propios, un servidor doméstico autorizado o un servicio contratado— y quiere una interfaz cuidada para organizar y reproducir video en el móvil, sin la parte de lectura de manga. Quien solo lee páginas encontrará más ajustado el tronco Mihon o sus parientes de lectura tratados en la Publicación 22; quien solo quiere llevar una lista de títulos quizás no necesite reproductor alguno.

### Ficha documental al corte

**AniZen** · repositorio público de AniZen bajo el propietario salmanbappi · 215 estrellas visibles en GitHub al corte 31-dic-2026 · versión estable observada: v1.2.1 (2026-12-26) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada del README: «A personal anime & movie client for Android.» · notas de la casa: activo y sin archivar al corte; creado el 23 de enero de 2026; no es un fork en el grafo de GitHub (`fork: false`, sin campo parent), pero su README declara haber partido «on the foundation of Aniyomi and Anikku» y acredita a ambos, junto a Anime4K y mpvEx, en su sección de créditos. La descripción breve del repositorio en la API aparecía vacía al corte; la frase citada procede del propio README. Versión anterior visible: v1.1.9 (2026-12-23) y una cadencia de releases casi semanal durante diciembre de 2026. Datos de releases y licencia: páginas oficiales consultadas el 31-dic-2026.

La cadencia de diciembre merece una lectura sobria. Entre el 14 y el 26 de diciembre de 2026 el proyecto publicó al menos v1.1.1, v1.1.2, v1.1.3, v1.1.5, v1.1.6, v1.1.7, v1.1.8, v1.1.9 y v1.2.1, todas marcadas como estables (no pre-release) en su página de releases.

**AniZen Preview (canal de compilaciones)** · la página de releases del repositorio de compilaciones preview de AniZen · 9 estrellas visibles en GitHub al corte 31-dic-2026 · versión observada: AniZen Preview r5135 (2026-12-31) · push: 2026-12-31 · licencia: sin licencia declarada en la raíz del repositorio al corte (no se localizó archivo LICENSE) · descripción citada: «Automated Preview Builds for AniZen» · notas de la casa: repositorio separado de compilaciones automáticas enlazado desde el README principal, que también expone una rama `preview` y otra `nightly` en el repo principal. Las builds preview sirven para seguir el desarrollo antes de la siguiente estable; no son el canal que esta guía sugiere para empezar. Su README es mínimo («# AniZen Preview») y no contiene instrucciones propias: toda la documentación vive en el repositorio principal.

**Repositorio de extensiones de AniZen** · el repositorio público de extensiones de AniZen · 58 estrellas visibles en GitHub al corte 31-dic-2026 · versión: catálogo publicado en la rama `main`, sin release numerada visible (consulta 2026-12-31) · push: 2026-12-31 · licencia: sin archivo de licencia localizado en la raíz al corte · descripción citada del README: «AniZen & Aniyomi Extension Repository» · notas de la casa: su README lo presenta como repositorio oficial de distribución de paquetes de extensión para AniZen y Aniyomi, compilados y firmados por su sistema de integración continua, con índice en formato JSON mínimo. La afirmación de firma y compilación automática es la declaración del propio README: esta pieza no verificó la firma de ningún paquete ni el contenido de extensión alguna, y la ausencia de LICENSE en la raíz queda declarada en Huecos.

### Las notas de la versión estable reciente, sin adorno

La nota oficial de la v1.2.1, publicada el 26 de diciembre de 2026, anuncia tres bloques. Primero, un control de descargas concurrentes por fuente con un deslizador en los ajustes de descarga.

Dos detalles prácticos de esa misma nota interesan a quien decide con calma. El proyecto pide elegir la variante `arm64-v8a` para el teléfono, lo que excluye de hecho a equipos de 32 bits o con otras arquitecturas si no se publica otra variante en esa release.

### Mantenimiento y compatibilidad declarados

El README declara que AniZen es un proyecto personal construido en solitario («solo-built», «Designed, directed, and built solo»). Esa autoría única, unida a la cadencia de diciembre y a un último push el mismo día del corte, dibuja un mantenimiento activo pero concentrado en una persona: ventaja en coherencia de diseño, riesgo en continuidad si esa persona se detiene.

En compatibilidad, la evidencia directa es de compilación: el archivo de configuración de la app en el repositorio declara `minSdk = 26` y objetivo `targetSdk = 36` al corte, es decir, un suelo de versión de Android en el rango que el ecosistema Mihon expresa como Android 8.0 o superior. El README no publica esa cifra en texto visible —a diferencia de Mihon o Aniyomi, que sí dicen «Requires Android 8.0 or higher»—, así que esta guía la atribuye a su fuente de compilación y no a un titular del proyecto.

Sobre extensiones, AniZen hereda el modelo de Aniyomi y Anikku: la app es el reproductor y la biblioteca; el acceso a servicios externos depende de paquetes de extensión y de cada servicio destino. El repositorio de extensiones citado arriba publica el índice que la app consulta, pero cada paquete, cada sitio y cada cuenta que se use son capas con responsables distintos.
## La cadena de video: del tronco Mihon a AniZen y Hikaru

### Cómo presentar una cadena de forks sin inventarla

El modelo que adoptamos para esta sección procede de la portada de Hikaru, el pariente más cercano de AniZen: su README declara en tres líneas de qué trabajo superior parte («built on upstream work from Aniyomi and Anikku»), conserva la licencia Apache-2.0 con las atribuciones exigidas y cierra con una sección de créditos que nombra a Aniyomi y Anikku como cimientos del código, junto a Anime4K y mpvEx.

Con ese criterio, la cadena de video al 31 de diciembre de 2026 se dibuja así, de arriba abajo:

```
Tachiyomi (retirado) ──► Mihon ──► Aniyomi ──┬─► Animiru (fork en grafo, GPL-3.0)
  (tronco de lectura)   Apache-2.0     Apache-2.0 ├─► Animetail (fork en grafo, Apache-2.0)
                                              ├─► Tadami (fork en grafo, Apache-2.0)
                                              └─► Anikku (declarado en README, GPL-3.0)
                                                     │
                              Aniyomi + Anikku ──────┴─► AniZen (declarado en README, Apache-2.0)
                                                                  │
                                                                  └─► SA-San49/AniZen (fork en grafo)
                                                                           - - inferencia documentada - -
                                                                        Hikaru (rebrand declarado, Apache-2.0)
```

El diagrama separa dos clases de flecha. Las flechas continuas son hechos reproducibles en la fecha del corte: un campo parent de GitHub o una frase literal del README de cada proyecto.

Hay también una comprobación de cortesía en el otro sentido: la página oficial de bifurcaciones respaldadas de Aniyomi, consultada el 31 de diciembre de 2026, enumeraba en esa fecha solo a Animiru y Animetail como forks respaldados. AniZen, Anikku, Tadami y Hikaru no aparecían en esa lista breve, aunque Anikku y AniZen acreditan a Aniyomi en sus propios README.

### AniYomi: el puente archivado entre la lectura y el video

**Aniyomi** · repositorio público de Aniyomi bajo la organización aniyomiorg · 7.929 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.18.2.1 (2026-09-14) · push: 2026-09-14 · licencia declarada: Apache-2.0 · descripción citada: «An app for manga and anime» · notas de la casa: **archivado al corte** (`archived: true` en la API); su README declara haber nacido basado en Tachiyomi/Mihon y define la app como reproductor y lector completo con reproductor configurable sobre mpv-android. La ficha completa conserva a Aniyomi como referencia genealógica obligatoria de toda la rama de video. Enlaces: releases en la página de releases de Aniyomi y licencia en el archivo de licencia del repositorio de Aniyomi.

Aniyomi es el proyecto que convirtió un lector de páginas en una casa con dos habitaciones: lectura de manga heredada de Mihon y reproducción de video con episodios, seguimiento y descargas. Su importancia para esta pieza no es nostálgica sino práctica: casi todas las bifurcaciones de video de 2026 cuelgan de su árbol o de su nombre, y su archivo en septiembre de 2026 es el hecho que explica la dispersión posterior.

Conviene fijar la ortografía oficial una sola vez: el proyecto se escribe **Aniyomi** en su README y su organización es `aniyomiorg`. La grafía «AniYomi» circula en listas y comentarios —también en encargos recientes de esta casa— y se refiere al mismo repositorio; en las búsquedas hay que probar la forma con minúscula intermedia, porque una grafía distinta puede llevar a un homónimo sin relación.

### Animiru: el fork de video puro que cambió la licencia

**Animiru** · repositorio público de Animiru bajo la organización animiruorg · 974 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.20.1.2 (2026-11-18) · push: 2026-12-28 · licencia declarada: GPL-3.0 · descripción citada: «video player and library manager» · notas de la casa: activo y sin archivar; fork directo en el grafo de GitHub de `aniyomiorg/aniyomi`, con rama principal `animiru-new-main`; su README se declara fork de Mihon y Aniyomi, recorta la parte de lectura de manga y exige Android 8.0 o superior. Es uno de los dos forks respaldados en la página oficial de Aniyomi consultada al corte. Enlaces: releases en la página de releases de Animiru y licencia en el archivo de licencia de Animiru.

El dato jurídico es el cambio de licencia: Animiru publica bajo GPL-3.0 donde Aniyomi lo hacía bajo Apache-2.0. Para quien solo quiere usar la aplicación el cambio apenas se nota; para quien quisiera reutilizar su código en otro proyecto cambia por completo el reparto de obligaciones.

### Anikku: la versión de video dentro de la casa Komikku

**Anikku** · repositorio público de Anikku bajo la organización komikku-app · 1.224 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.2.1 (2026-12-28) · push: 2026-12-31 · licencia declarada: GPL-3.0 · descripción citada: «Free and open source anime watcher for Android» · notas de la casa: activo y sin archivar; alojado en la organización `komikku-app`, la misma de Komikku; no figura como fork en el grafo (`fork: false`), pero su README declara basarse en Aniyomi, se define como reproductor completo de anime y enlaza su canal preview. Enlaces: releases en la página de releases de Anikku y licencia en el archivo de licencia de Anikku.

Anikku importa por dos razones que no salen en su ficha breve. La primera es genealógica: AniZen lo acredita, junto a Aniyomi, como fundación de su código, así que Anikku es ascendiente directo declarado de la pieza protagonista y no un simple primo de lista.

### Animetail: el híbrido que mantuvo manga y video

**Animetail** · repositorio público de Animetail bajo el propietario Animetailapp · 652 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.20.4.0 (2026-08-05) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Official fork of Aniyomi» · notas de la casa: activo y sin archivar; fork directo en el grafo de `aniyomiorg/aniyomi`, con push el mismo día del corte aunque su última release estable visible sea de agosto de 2026; conserva el enfoque combinado de lectura y video del padre, añade pantalla principal multimedia y declara compatibilidad de banner con Android TV. Es el segundo fork respaldado en la página oficial de Aniyomi. Enlaces: releases en la página de releases de Animetail y licencia en el archivo de licencia de Animetail.

La diferencia entre Animetail y sus primos de video puro es de alcance, no de prestigio: mantiene las dos habitaciones —leer páginas y ver episodios— en una sola aplicación y bajo la misma licencia Apache-2.0 del padre. Para una persona que alterna ambos hábitos en un solo teléfono puede ahorrar una instalación; para quien solo ve video, esa amplitud también significa más superficie que mantener y más permisos que revisar.

### Tadami: el fork directo que añadió novela al video

**Tadami (fork de Aniyomi)** · repositorio público de Tadami bajo el propietario andarcanum · 325 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.73-Rewind (2026-12-27) · push: 2026-12-27 · licencia declarada: Apache-2.0 · descripción citada: «An app for manga, anime and ranobe» · notas de la casa: activo y sin archivar; fork directo en el grafo de `aniyomiorg/aniyomi`, que suma soporte de novela ligera/ranobe al tronco de manga y anime. No debe confundirse con otro repositorio llamado simplemente Tadami, prototipo de aprendizaje sin licencia en raíz citado en la Publicación 22. Enlaces: releases en la página de releases de Tadami y licencia en el archivo de licencia de Tadami.

Tadami cierra el círculo de forks directos de Aniyomi que seguían publicando al corte. Su interés para la cadena de video es de contraste: donde Animiru y Anikku recortaron la lectura para concentrarse en el reproductor, y Animetail conservó las dos funciones, Tadami añadió una tercera.

### Hikaru: el pariente cercano que adoptó el modelo de presentación

**Hikaru** · repositorio público de Hikaru bajo el propietario SA-San49 · 7 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.6.001 (2026-12-25) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada del README: «A personal anime & movie client for Android.» · notas de la casa: activo y sin archivar; no figura como fork en el grafo (`fork: false`); su README declara ser una app independiente construida sobre el trabajo superior de Aniyomi y Anikku, conserva la Apache-2.0 con atribuciones, acredita a Aniyomi, Anikku, Anime4K y mpvEx, y publica su configuración con `minSdk = 26` y paquete `app.hikaru`. Enlaces: releases en la página de releases de Hikaru y licencia en el archivo de licencia de Hikaru.

Hikaru es la pieza que el dueño de esta casa señaló como modelo de presentación, y al abrirla en vivo se entiende por qué: en pocas líneas declara base, licencia y créditos, y el resto de su portada describe el mismo reproductor con escalado, descargas y estadísticas que AniZen.

La conclusión honesta tiene dos pisos. Como hecho declarado, Hikaru se presenta como construido sobre Aniyomi y Anikku y no menciona a AniZen entre sus créditos.

### El fork con nombre propio y los homónimos que no lo son

**Fork SA-San49 de AniZen** · repositorio público del fork de SA-San49 de AniZen · 1 estrellas visibles en GitHub al corte 31-dic-2026 · versión: releases visibles con fechas de septiembre de 2026, la más reciente localizada el 2026-09-21 · push: 2026-10-28 · licencia declarada: Apache-2.0 · descripción citada: «This fork of AniZen has schedule, announcements , few more features and quality of life change's» · notas de la casa: fork directo en el grafo de `salmanbappi/AniZen`, creado el 25 de agosto de 2026; su push más reciente localizado es anterior a la creación de Hikaru, lo que lo sitúa como antecedente en grafo del renombrado posterior. No se comprobó release estable posterior a septiembre en ese repositorio al corte.

Entre los 19 forks en grafo de AniZen al corte, este es el único que conecta con una línea propia posterior con releases y nombre nuevo. El resto eran, en su mayoría, copias con cero estrellas y actividad esporádica —instantáneas de un botón de fork—, útiles como señal de interés pero no como proyectos con mantenimiento distinguible.

La búsqueda por nombre «AniZen» devolvió además una treintena de homónimos sin relación acreditada: tiendas virtuales, proyectos web de seguimiento, un cliente de escritorio para Windows que declara no ser un fork y varias copias sin actividad. Ninguno figura en la cadena porque ninguno comparte árbol, parent ni declaración con el cliente Android de `salmanbappi`.

## Antecedentes y bifurcaciones de video

### Tres maneras de heredar, una sola manera de comprobar

El ecosistema de video hereda por tres vías que las listas rápidas confunden. La primera es el fork en el grafo: GitHub guarda el campo parent cuando alguien pulsa el botón de bifurcar, y es el caso de Animiru, Animetail y Tadami respecto a Aniyomi, y del fork de SA-San49 respecto a AniZen.

La Publicación 22 ya dejó fijada esta distinción para todo el árbol de lectores y esta pieza la aplica sin repetir su texto: allí vive el mapa completo de familias Mihon, J2K, Kotatsu y novelas, y aquí solo se desarrolla la rama de video con las fichas reverificadas el 31 de diciembre de 2026. Quien quiera el tronco de manga completo tiene su guía; quien llegó buscando AniZen encontrará su ascendencia inmediata sin tener que reconstruirla desde listas de terceros.

### Tabla de la cadena de video al corte
Se omite en esta adaptación porque duplicaría las fichas completas de cada eslabón, con versión, fecha y licencia, que aparecen junto a su nombre en las secciones anteriores.

### Compatibilidad entre eslabones: lo que se puede afirmar y lo que no

Con evidencia documental se puede afirmar poco y útil. Primero, la base compartida: Animiru, Animetail y Tadami declaran Android 8.0 o superior en sus portadas, y AniZen y Hikaru declaran `minSdk = 26` en su configuración de compilación, el mismo suelo expresado de otra forma.

No se puede afirmar, en cambio, que una extensión publicada para un eslabón funcione en otro sin comprobarlo en ese cliente y esa versión; que un respaldo de AniZen se restaure en Hikaru aunque compartan funciones; ni que la coexistencia de paquetes `app.anizen` y `app.hikaru` en un teléfono equivalga a sincronización entre ambos. Son preguntas de prueba en dispositivo, fuera del alcance documental de esta pieza, y quedan formuladas como Huecos para quien quiera resolverlas con un equipo identificado.
## Novedades de la rama Mihon: versiones estables, preview y futuro anunciado

### Primero, una dirección que no es el tronco

La orden de esta pieza citaba la rama Mihon por la dirección `mihon/mihon`. Al abrirla en vivo el 31 de diciembre de 2026 resolvió a un repositorio real pero distinto del tronco conocido, y la diferencia importa porque una guía que citara esa dirección como si fuera Mihon mandaría a sus lectores a un callejón.

**Mihon (dirección mihon/mihon)** · repositorio público bajo la organización mihon, distinto del tronco mihonapp · 50 estrellas visibles en GitHub al corte 31-dic-2026 · versión: sin releases ni tags visibles (consulta 2026-12-31) · push: 2025-04-01 · licencia declarada: AGPL-3.0 · descripción citada: «Free and open source manga reader» · notas de la casa: organización distinta de `mihonapp`; árbol pequeño de 77 archivos al corte, sin README en la raíz y con configuración de aplicación esqueleto (versión de trabajo «2025.0», paquete `app.mihon.android`); no es el tronco Mihon de la cadena Tachiyomi→Mihon→Aniyomi ni publica versiones descargables. Licencia consultada en su página oficial el 31-dic-2026.

Lo que se puede decir de esa dirección es solo lo observable: existe, está bajo una organización llamada `mihon`, usa licencia AGPL-3.0 frente a la Apache-2.0 del tronco, no actualiza su código desde abril de 2025 y carece de releases. Lo que no se puede decir —quién la mantiene con qué intención, si es un experimento, un espejo parcial o un proyecto embrionario— no aparece en sus archivos consultados y queda como hueco declarado.

### El tronco verdadero: Mihon y su última estable del año

**Mihon** · repositorio público de Mihon bajo la organización mihonapp · 26.700 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.21.3 (2026-10-25) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; tronco de lectura del que desciende Aniyomi según su propio README; exige Android 8.0 o superior y declara no estar afiliado a proveedores de contenido ni alojar contenido alguno. Enlaces: releases en la página de releases de Mihon y licencia en el archivo de licencia de Mihon.

La nota oficial de la v0.21.3, del 25 de octubre de 2026, es la pieza de futuro anunciado más concreta de toda esta publicación. El proyecto avisa en cabecera que esa versión es la última mayor que soporta el formato de respaldo antiguo `.tachibk` de Tachiyomi: a partir de la siguiente, Mihon ya no podrá restaurarlo, y la versión siguiente dejará además de ser compatible con las extensiones antiguas de Tachiyomi (las de la generación 1.4).

En funciones, la misma nota anuncia un ajuste de formato de hora a elección y una opción activada por defecto que oculta cabeceras sensibles —tokens de acceso— en los registros para que sea más seguro compartirlos al reportar fallos, además de respaldos más rápidos y con menos memoria, ordenación de la actualización de biblioteca empezando por las fuentes con más entradas y una reconstrucción de la pantalla de descargas.

**Mihon Preview (canal de desarrollo)** · la página de releases del canal preview de Mihon · 485 estrellas visibles en GitHub al corte 31-dic-2026 · versión observada: nightly r8344 (2026-12-23) y compilación TachiyomiX 1.7 build 2 marcada pre-release (2026-12-23) · push: 2026-12-25 · licencia declarada: Apache-2.0 · descripción citada del README: «Mihon app preview builds» · notas de la casa: repositorio separado de compilaciones preview enlazado desde la portada de Mihon, que distingue el distintivo Stable del distintivo Beta y remite las descargas estables a su propia página. Las nightly son el canal donde el futuro anunciado —primero el adiós a las extensiones antiguas, después a los respaldos viejos— se prueba antes de llegar a la estable; esta guía no probó ninguna nightly en dispositivo.

### Qué hay de roadmap y qué es solo conversación

Separado queda el resto. Al corte, la portada de Mihon no publica un calendario de funciones con fechas: enlaza su registro de cambios, su documentación y sus incidencias abiertas, y las decisiones de futuro verificables viven dentro de las notas de release, como el aviso de retirada de formatos de la v0.21.3.

La traducción práctica para la cadena de video es de calendario, no de titulares. Aniyomi quedó archivado en septiembre de 2026 sobre una base de Mihon anterior a esta retirada de formatos; sus forks activos decidirán cada uno cuándo seguir al tronco y cuándo quedarse atrás.

## Reconocimiento: legado de Aniyomi, TachiyomiSY, Komikku y ShinKu

### AniYomi: el puente archivado al que todos deben una habitación

El reconocimiento que pide el encargo de esta pieza empieza por el proyecto que ya no está activo: Aniyomi, archivado verificado el 14 de septiembre de 2026 en su v0.18.2.1.

Sin hagiografía, el mismo expediente obliga a decir la otra mitad: el proyecto se congeló. Su último push y su última versión comparten fecha de septiembre, su capítulo de cierre no deja releases posteriores y la organización madre mantiene en su web una página breve de forks respaldados donde solo figuran dos nombres.

A las personas y equipos se les nombra solo donde las fuentes públicas lo hacen. Los README consultados acreditan a los proyectos —Mihon como origen declarado de Aniyomi; Aniyomi y Anikku como fundación declarada de AniZen y Hikaru; Anime4K y mpvEx como componentes acreditados en ambas portadas— y las notas de release de Mihon firman a sus contribuidores por alias público de GitHub.

### TachiyomiSY y Komikku: la línea de lectura que sostiene al video

La línea SY/Komikku no es la protagonista de esta pieza —su mapa completo, con J2K, Kotatsu y las salas de novela, vive en la Publicación 22—, pero sí es su condición de fondo: Anikku vive dentro de la organización Komikku, y el tronco del que Aniyomi partió se mantiene y se mueve por esa línea de lectura. Se reverifican por tanto sus dos fichas de referencia con el corte de hoy, sin duplicar el análisis de familias de la pieza hermana.

**TachiyomiSY** · repositorio público de TachiyomiSY bajo el propietario jobobby04 · 4.252 estrellas visibles en GitHub al corte 31-dic-2026 · versión: 1.13.2 (2026-07-13) · push: 2026-12-20 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; fork en grafo de `az4521/TachiyomiAZ` según su propia portada, que lo describe construido sobre aquella base para empujar usabilidad y funciones sin perder la vía de recibir novedades del tronco. Enlaces: releases en la página de releases de TachiyomiSY y licencia en el archivo de licencia de TachiyomiSY.

**Komikku** · repositorio público de Komikku bajo la organización komikku-app · 5.256 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v1.14.3 (2026-12-28) · push: 2026-12-28 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su README lo vincula al tronco Mihon/TachiyomiSY y exige Android 8.0 o superior; publica en diciembre de 2026 una cadencia de releases que incluye la v1.14.3 cerrando el año. Enlaces: releases en la página de releases de Komikku y licencia en el archivo de licencia de Komikku.

El aporte documentado de esta línea al ecosistema de video es indirecto pero real, y se enuncia sin inflarlo: mantiene vivo el tronco de lectura sobre el que Aniyomi se fundó, publica el canal preview y la cultura de releases fechadas que luego imitan los forks de video, y alberga a Anikku, ascendiente declarado de AniZen.

### ShinKu: la rama SY con nombre propio, al día del corte

**ShinKu** · repositorio público de ShinKu bajo el propietario Harrys-HQ · 64 estrellas visibles en GitHub al corte 31-dic-2026 · versión: estable 2.8.16 (2026-12-31) y pre-release 2.8.17-preview.1 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «a modern, rebranded, and enhanced fork of TachiyomiSY/Mihon, designed for a immersive and intelligent manga-reading experience.» · notas de la casa: activo y sin archivar; su README se declara fork del base SY, a su vez fork con funciones del tronco Mihon, centrado en lectura de manga e imagen; la ficha de la Publicación 17 lo registraba en la 2.8.12 del 21 de diciembre, y al corte de esta pieza ya había publicado dos versiones estables y una pre-release más en diez días. Enlaces: releases en la página de releases de ShinKu y licencia en el archivo de licencia de ShinKu.

ShinKu entra en esta publicación por la línea que el encargo manda reconocer —la rama TachiyomiSY/Komikku en su ecosistema de lectores— y por contraste útil: es un lector de páginas, no un cliente de video, y convive en el mismo árbol sin cumplir la misma tarea.
## Cómo elegir hoy: criterios, compatibilidad y riesgos

### Para quién AniZen es recomendable hoy, con sus límites escritos

Con el expediente completo encima de la mesa, el veredicto condicionado de esta casa es el siguiente.

No es recomendable como primera opción si no se cumple alguna de esas condiciones. Si tu necesidad es leer manga, cómic o novela, el tronco Mihon y sus parientes de la Publicación 22 están mejor ajustados al trabajo.

Entre AniZen y Hikaru, la elección al corte no puede apoyarse en una prueba de rendimiento que esta guía no hizo: ambos declaran la misma ascendencia, la misma licencia y funciones casi idénticas en portada, con historiales de release distintos (AniZen en la serie 1.2.x con preview propia en r5135; Hikaru en la serie 0.6.x).

Frente a Animiru y Anikku, el criterio es de alcance y licencia. Animiru y Anikku recortaron la lectura y se concentran en reproducir, bajo GPL-3.0; AniZen también es de video puro, pero bajo Apache-2.0 y con un reproductor más personalizado según su documentación.

### Riesgos concretos del ecosistema, con fecha

El primer riesgo es el recambio de nombres. En el mismo trimestre, AniZen publicó una decena de estables, su fork de SA-San49 dejó de moverse en octubre y ese trabajo reapareció como Hikaru con paquete y releases propios.

El segundo riesgo es el archivo silencioso del padre. Aniyomi cerró su árbol en septiembre de 2026 y su página de forks respaldados quedó reducida a dos nombres; las listas viejas siguen apuntando al padre como si nada hubiera pasado.

El tercer riesgo es la retirada de compatibilidad del tronco. Mihon anunció en su v0.21.3 el fin del respaldo `.tachibk` tras esa versión y el adiós a las extensiones de la generación antigua de Tachiyomi en la siguiente.

El cuarto riesgo es de procedencia del paquete. Un cliente popular genera copias reenviadas por chats y espejos sin firma comprobable.

## Tutorial de evaluación responsable en casa

### Antes de descargar: cuatro comprobaciones de papel
1. Fija el repositorio exacto y comprueba que la página abierta coincide letra a letra, incluido el propietario.
2. Distingue canal estable y canal preview, y anota la etiqueta exacta con fecha; para empezar, elige el estable.
3. Comprueba en la release la variante de arquitectura indicada y el suelo de Android declarado por cada proyecto.
4. Lee la licencia del cliente concreto —Apache-2.0 o GPL-3.0 según el eslabón— y recuerda que no autoriza contenido alguno.

### La primera prueba, pequeña y reversible

Empieza con un archivo local propio o con una fuente cuya autorización ya conoces, nunca con la biblioteca entera ni con una cuenta importante. Observa lo observable: si el reproductor abre el archivo, qué controles responde, cómo se comporta el botón de retroceso, si la aplicación pide permisos coherentes con la tarea y qué ocurre al cerrar sin guardar.

Si la prueba pasa, el paso siguiente es el respaldo, no la migración. Exporta una copia pequeña de biblioteca o lista, guárdala fuera de la aplicación y comprueba que puedes restaurarla antes de confiarle tu colección.

Por último, decide qué capa no necesitas. Si solo ves video con archivos propios, no hace falta añadir repositorios de extensiones ni conceder acceso a red más allá de lo que la tarea exige.

### Cuaderno de decisión: cinco preguntas antes de recomendar
Antes de recomendar cualquier pariente, escribe con fuente y fecha: qué tarea concreta resuelves, quién mantiene cada capa, qué licencia rige el código que instalarás, cómo puedes volver atrás y qué dato queda fuera de tu prueba. Si una respuesta no tiene fuente, la recomendación se vuelve condicionada o se retira.

## 🧾 Lo que se probó

### 🧪 Lo que se probó
Comprobaciones documentales del 31 de diciembre de 2026, sin compilaciones ni instalaciones: identidad del repositorio de trabajo y de los dos remotos, lectura del molde y de las piezas hermanas 17 y 22, y barrido en vivo de cada proyecto mediante la API pública de GitHub —contador, estado de archivado, push, licencia, campo parent y releases recientes— completado, tras agotar el límite de consultas, con flujos públicos de releases, lectura directa de README, LICENSE y configuración de compilación, y comprobación HTTP de las direcciones de licencia.

## ⚖️ Veredicto
**Qué se puede afirmar al 31 de diciembre de 2026:** AniZen es un cliente Android de video activo, sin archivar, en su versión estable v1.2.1 del 26 de diciembre de 2026 bajo Apache-2.0, construido según su propia declaración sobre Aniyomi y Anikku, con canal preview separado y mantenimiento concentrado en una sola persona.

**Qué queda como hipótesis razonable:** que Hikaru sea la continuación renombrada del trabajo de AniZen a través del fork de SA-San49, sostenida por cronología, rama de renombrado y coincidencia de portada del 93 sobre 107 líneas; y que AniZen rinda en un teléfono concreto conforme a lo que describe su README, hipótesis que solo una prueba en ese equipo puede cerrar.

Para quien decide hoy: AniZen es recomendable como prueba acotada en el perfil descrito en la sección de criterios, con canal oficial, arquitectura comprobada y respaldo previo.

## 🕳️ Huecos declarados

- **Sin prueba en dispositivo ni builds.** No se compiló ni se instaló ninguna aplicación de la cadena; toda afirmación de funcionamiento procede de la documentación pública de cada proyecto, atribuida y fechada.
- **Dirección `mihon/mihon` sin identidad cerrada.** Resuelve a un repositorio AGPL-3.0 sin releases, tags ni README en raíz y sin actividad desde abril de 2025; su propósito no se pudo establecer con los archivos consultados y no se le atribuye relación alguna con el tronco Mihon.
- **Fork `N3trune/Ngen` sin ficha completa.** Consta en el grafo como fork de AniZen con release v1.1.11 del 30 de diciembre de 2026 y licencia Apache-2.0 en raíz, pero su README estaba vacío al corte y el límite de consultas de la API impidió obtener su contador de estrellas ese día.
- **Licencia del repositorio de extensiones de AniZen.** No se localizó archivo LICENSE en la raíz de `salmanbappi/extensions-repo` ni en el repositorio de compilaciones preview; la afirmación de firma y compilación automática de paquetes procede de su README y no fue verificada paquete por paquete.
- **Resto de forks en grafo.** AniZen contaba 19 forks al corte y Aniyomi más de un centenar en su primera página de resultados; solo se fichan los que tienen release, push reciente o renombrado propio.
- **Homónimos sin relación.** Una treintena de repositorios comparten el nombre AniZen sin árbol, parent ni declaración común; se descartaron por ausencia de vínculo documentado, no por inspección exhaustiva de cada uno.
- **Compatibilidad cruzada sin probar.** Restauración de respaldos entre eslabones, funcionamiento de una misma extensión en clientes distintos y sincronización entre AniZen e Hikaru son preguntas de dispositivo que esta revisión documental no resolvió.
## 🔁 Actualización y vigencia

Corte documental: 31 de diciembre de 2026, hora local del entorno de trabajo. Los datos de esta pieza caducan por capas: los contadores de estrellas y los push cambian a diario; las versiones estables de AniZen y de sus parientes cambian en semanas; el estado archivado de Aniyomi y la retirada de formatos anunciada por Mihon para versiones posteriores a la v0.21.3 cambian en meses.

La próxima revisión de esta familia debería ocurrir cuando cambie cualquiera de estos hechos: una nueva estable mayor de AniZen tras la serie 1.2.x, la llegada de la versión de Mihon que retire el respaldo `.tachibk`, un cambio de estado en Aniyomi, Animiru, Anikku, Animetail, Tadami o Hikaru, o la aparición de licencia en los repositorios satélite de AniZen hoy sin ella.

## ❓ Preguntas frecuentes

**1. ¿AniZen es un fork de AniYomi?**
Es una derivación declarada, no un fork en el grafo: GitHub registra su repositorio con `fork: false` y sin parent, pero su README dice literalmente que partió sobre la base de Aniyomi y Anikku y los acredita en créditos.

**2. ¿Cuál es la diferencia práctica entre AniZen e Hikaru?**
Documentalmente son casi el mismo árbol con otro nombre y otro paquete: comparten ascendencia declarada, licencia Apache-2.0, `minSdk = 26` y 93 de 107 líneas de README tras normalizar nombres.

**3. ¿Por qué no se presenta a Hikaru directamente como fork de AniZen?**
Porque su portada no lo declara así: dice construirse sobre Aniyomi y Anikku.

**4. ¿Sigue activo AniYomi y puedo instalarlo como cliente actual?**
Al corte del 31 de diciembre de 2026 figura archivado, congelado en la v0.18.2.1 de septiembre de 2026.

**5. ¿Qué Android necesita AniZen?**
Su configuración de compilación pública declara `minSdk = 26` con objetivo 36 al corte, el mismo suelo que el resto de la familia expresa como Android 8.0 o superior.

**6. ¿La versión v1.2.1 es estable o es una beta?**
La página de releases la marca como estable, no pre-release, publicada el 26 de diciembre de 2026.

**7. ¿Qué anunció Mihon sobre formatos antiguos y por qué importa al video?**
En la nota de su v0.21.3 anunció que es la última versión mayor con respaldo `.tachibk` de Tachiyomi y que la siguiente abandona las extensiones de aquella generación.

**8. ¿La dirección mihon/mihon es el Mihon de esta cadena?**
No según la evidencia del corte: esa dirección resuelve a un repositorio distinto, con licencia AGPL-3.0, sin releases ni actividad desde abril de 2025.

**9. ¿AniZen incluye contenido o garantiza que un video se reproduzca?**
No.

**10. ¿Qué debo hacer si solo encuentro diez AniZen distintos al descargar?**
Volver a la ficha: dirección exacta del repositorio, paquete `app.anizen`, canal estable o preview, arquitectura publicada y fecha de la release.

## 📤 Compartir sin enlaces

Fuentes primarias consultadas el 31-dic-2026: repositorios, releases y archivos de licencia de AniZen, su canal preview y su repositorio de extensiones; Aniyomi y su página de forks; Animiru, Anikku, Animetail y Tadami; Hikaru y el fork de SA-San49; el tronco Mihon de la organización mihonapp, su canal preview y la dirección distinta bajo la organización mihon; y, en la línea de lectura, TachiyomiSY, Komikku y ShinKu.

😄 **Meme de la casa**

—Llegué buscando un reproductor para mi serie.
—Volviste con un diagrama de parentesco, tres licencias y una duda sobre Mihon. Bienvenido a la familia.

La Bandita informa a partir de fuentes fechadas.

Remate propio: quien sabe de qué árbol cuelga su aplicación ya ha empezado a decidir mejor que quien solo mira el icono.

**Nota del corte — 31 de diciembre de 2026:** versiones, estados, licencias y contadores se revisaron en las fuentes enlazadas en esa fecha; ningún dato certifica su vigencia posterior.


### Caso de evaluación: Video local con AniZen

Si tu caso es reproducir archivos de video que ya tienes en el teléfono, AniZen es el candidato natural de esta pieza, pero la cercanía no sustituye tu prueba. Descarga solo desde su página de releases, confirma la variante de arquitectura y el suelo `minSdk = 26`, y abre un archivo pequeño antes de mover biblioteca alguna.

### Caso de evaluación: Video puro frente a lector híbrido

Si solo ves episodios y nunca abres páginas de imagen, un cliente de video puro —AniZen, Anikku, Animiru o Hikaru— recorta superficie; si alternas lectura y video a diario, Animetail o Tadami conservan ambas tareas en una sola aplicación. La pregunta no es cuál es mejor en abstracto: es qué haces cada semana.

### Caso de evaluación: Elegir entre AniZen e Hikaru

Si dudas entre los dos parientes casi gemelos, compara primero lo documental: canal oficial con etiqueta y fecha, paquete instalado, cadencia de releases recientes y existencia de canal preview separado. AniZen muestra en diciembre de 2026 una estable semanal y un preview diario; Hikaru, releases numeradas en la serie 0.6.x.

### Caso de evaluación: Migrar desde AniYomi archivado

Si tu instalación actual viene de Aniyomi, no la borres para «probar suerte» con un hijo. Guarda primero una copia de biblioteca y seguimiento, anota versión exacta de origen y comprueba en la ficha del destino qué formato de respaldo declara aceptar esa versión.

### Caso de evaluación: Licencias distintas en la misma familia

Si tu interés va más allá de usar la aplicación —por ejemplo, modificarla o publicar una versión propia—, detente en la licencia de cada eslabón. Apache-2.0 en AniZen, Hikaru, Animetail y Tadami frente a GPL-3.0 en Animiru y Anikku cambian las obligaciones de redistribución aunque las pantallas se parezcan.

### Caso de evaluación: Teléfono sin variante publicada

Si tu equipo no admite la variante `arm64-v8a` que el proyecto indica al corte, o queda por debajo del suelo declarado, la conclusión correcta es que ese cliente no es para ese equipo en esa versión. No instales paquetes de espejos que prometan «para tu modelo»: el origen deja de ser el proyecto y la prueba deja de decir nada sobre el canal oficial.

### Caso de evaluación: Fuentes externas y repositorio de extensiones

Añadir el repositorio de extensiones de AniZen es añadir un índice, no un aval. Copia la dirección desde su README oficial, revisa qué paquete concreto vas a instalar, quién lo mantiene y a qué dominio conecta, y concede solo los permisos que la tarea exige.

### Caso de evaluación: Recomendar a otra persona

Si vas a recomendar AniZen o cualquier pariente a alguien, entrega el paquete completo de datos: dirección exacta del repositorio, versión y fecha de la release, canal (estable o preview), arquitectura, suelo de Android, licencia y resultado literal de tu prueba pequeña, con lo que quedó fuera. Sin ese sobre, la recomendación viaja como rumor y el nombre «AniZen» puede señalar tres cosas distintas en tres teléfonos.

### Lente de decisión: Evidencia frente a portada

Un README describe intenciones y funciones declaradas; una nota de release describe cambios publicados; una ficha con versiones fechadas describe un corte. Ninguno de los tres escalones equivale a una prueba en tu dispositivo.

### Lente de decisión: Parent en grafo frente a declaración

Antes de afirmar que un proyecto «viene de» otro, busca las dos evidencias posibles: el campo parent del grafo de GitHub y la frase del README que declara la base. Si solo existe la segunda, dilo así; si solo existe parecido visual o de nombre, dilo también.

### Lente de decisión: Estable, preview y nightly

Estable, preview y nightly no son tres nombres de lo mismo: son tres promesas distintas de frecuencia y riesgo. La línea estable publica con nota y etiqueta depurada; el preview publica a diario para quien quiera seguir el desarrollo asumiendo cambios sin consolidar; las nightly del tronco muestran el futuro antes de su retirada de formatos.
Nota común a los casos anteriores: registra qué recurso probaste, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera; conserva el original antes de migrar y no presentes una prueba local como validación de una fuente externa. Salidas válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después.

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
