# Publicación 23 — AniZen: cliente de video en Android, su cadena de forks y el tronco Mihon

La Bandita · 31 de diciembre de 2026 · edición privada de trabajo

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

AniZen es hoy un cliente personal de anime y películas para Android, publicado por `salmanbappi/AniZen` bajo licencia Apache-2.0. Su propio README lo define como un proyecto construido por una sola persona sobre la base de Aniyomi y Anikku, con reproductor propio muy trabajado, descargas reanudables y compilaciones preview además de la línea estable. En la Publicación 17 de esta casa ya aparecía como ficha breve junto a ShinKu y Project Nox; esta pieza no repite aquella ficha: la amplía con su genealogía completa, su cadena de bifurcaciones con fechas, el estado real del tronco Mihon del que descienden casi todos los parientes y un veredicto condicionado para decidir si conviene probarlo, preferir un pariente o esperar.

El corte documental es el **31 de diciembre de 2026**. Cada proyecto citado se reverificó ese día contra la página de su repositorio, sus releases públicas y su archivo de licencia, con la API de GitHub para los datos principales y lectura directa de README y fuentes de compilación cuando la ficha lo exigía. El método fue documental y estático: no se compilaron aplicaciones, no se instaló ningún APK y no se probó reproducción, descarga ni extensión alguna en un dispositivo. Todo lo que esta guía afirma sobre funcionamiento es, por tanto, lo que cada proyecto publica de sí mismo, atribuido a su fuente y fechado; lo que no se pudo comprobar queda declarado como hueco.

La idea central que ordena la pieza es sencilla: **AniZen no nació en el aire**. Detrás hay una cadena con nombre y fecha —Mihon como tronco de lectura, Aniyomi como puente que añadió video, Anikku como versión recortada solo a video dentro de la organización Komikku, y una generación de forks que en 2026 se dispersó en Animiru, Animetail, Tadami, AniZen y su pariente cercano Hikaru—. Saber en qué eslabón está cada proyecto ayuda a decidir mejor: qué licencia rige, qué versión base usa, si sigue recibiendo código o quedó archivado, y qué se pierde o se gana al bajar de un eslabón a otro. Evita, además, la pérdida más frecuente en este ecosistema: instalar una copia con el mismo nombre visible pero otro origen, otra firma y otro mantenimiento.

Lo que no encontrarás en esta publicación: enlaces a sitios de video, listas de extensiones para descargar contenido, instrucciones para acceder a material no autorizado ni promesas de que un repositorio seguirá vivo el año próximo. AniZen, como cualquier cliente, no convierte en legal ni en permanente el contenido al que apunte una extensión o un servidor externo. La licencia del programa y la autorización de cada obra son preguntas distintas, y esta guía te enseña a formularlas por separado antes de instalar nada.

## AniZen hoy: ficha, versiones y mantenimiento

### Qué es AniZen y qué problema intenta resolver

AniZen se presenta en su README como un cliente personal de anime y cine para Android, construido con Jetpack Compose y centrado en un reproductor con muchas opciones: escalado Anime4K con niveles y modos, interpolación de movimiento hasta la tasa de refresco de la pantalla, ajustes de imagen con tarjetas de filtros, salto de introducciones con AniSkip, capítulos de relleno omitibles según el seguimiento, imagen en imagen, edición de configuración del reproductor basado en mpv y subtítulos externos cargados sobre la marcha. Añade un descargador por fragmentos con reintentos y recuperación, gestión de subtítulos blandos junto al video, portadas personalizadas, carpetas de biblioteca, estadísticas de visionado y un monitor de salud de extensiones. Es una lista larga publicada por el propio proyecto: describe intención y alcance, no una medición nuestra de fluidez, consumo o estabilidad en un teléfono concreto.

Su público natural es quien ya tiene una fuente legítima a mano —archivos propios, un servidor doméstico autorizado o un servicio contratado— y quiere una interfaz cuidada para organizar y reproducir video en el móvil, sin la parte de lectura de manga. Quien solo lee páginas encontrará más ajustado el tronco Mihon o sus parientes de lectura tratados en la Publicación 22; quien solo quiere llevar una lista de títulos quizás no necesite reproductor alguno. AniZen declara además que se instala como paquete `app.anizen` y que convive en el mismo teléfono con Anikku sin conflicto de identidad, un dato útil porque dos clientes con bibliotecas distintas pueden coexistir sin pisarse si sus paquetes difieren.

### Ficha documental al corte

**AniZen** · https://github.com/salmanbappi/AniZen · ★215 (GitHub, corte 31-dic-2026) · versión estable observada: v1.2.1 (2026-12-26) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada del README: «A personal anime & movie client for Android.» · notas de la casa: activo y sin archivar al corte; creado el 23 de enero de 2026; no es un fork en el grafo de GitHub (`fork: false`, sin campo parent), pero su README declara haber partido «on the foundation of Aniyomi and Anikku» y acredita a ambos, junto a Anime4K y mpvEx, en su sección de créditos. La descripción breve del repositorio en la API aparecía vacía al corte; la frase citada procede del propio README. Versión anterior visible: v1.1.9 (2026-12-23) y una cadencia de releases casi semanal durante diciembre de 2026. Enlace de releases: https://github.com/salmanbappi/AniZen/releases y licencia: https://github.com/salmanbappi/AniZen/blob/master/LICENSE.

La cadencia de diciembre merece una lectura sobria. Entre el 14 y el 26 de diciembre de 2026 el proyecto publicó al menos v1.1.1, v1.1.2, v1.1.3, v1.1.5, v1.1.6, v1.1.7, v1.1.8, v1.1.9 y v1.2.1, todas marcadas como estables (no pre-release) en su página de releases. Esa frecuencia demuestra pulso de mantenimiento en el último tramo del año bajo revisión; no demuestra por sí sola que cada versión sea la adecuada para cada teléfono, ni que el ritmo se sostenga en 2027. Un proyecto de una persona que publica tan seguido acumula también el riesgo contrario: cambios grandes muy juntos, notas de versión entusiastas y poca distancia entre «se publicó» y «se probó en diversidad de equipos». Por eso la ficha distingue siempre canal estable y canal preview antes de cualquier recomendación.

**AniZen Preview (canal de compilaciones)** · https://github.com/salmanbappi/anizen-preview/releases · ★9 (GitHub, corte 31-dic-2026) · versión observada: AniZen Preview r5135 (2026-12-31) · push: 2026-12-31 · licencia: sin licencia declarada en la raíz del repositorio al corte (no se localizó archivo LICENSE) · descripción citada: «Automated Preview Builds for AniZen» · notas de la casa: repositorio separado de compilaciones automáticas enlazado desde el README principal, que también expone una rama `preview` y otra `nightly` en el repo principal. Las builds preview sirven para seguir el desarrollo antes de la siguiente estable; no son el canal que esta guía sugiere para empezar. Su README es mínimo («# AniZen Preview») y no contiene instrucciones propias: toda la documentación vive en el repositorio principal.

**Repositorio de extensiones de AniZen** · https://github.com/salmanbappi/extensions-repo · ★58 (GitHub, corte 31-dic-2026) · versión: catálogo publicado en la rama `main`, sin release numerada visible (consulta 2026-12-31) · push: 2026-12-31 · licencia: sin archivo de licencia localizado en la raíz al corte · descripción citada del README: «AniZen & Aniyomi Extension Repository» · notas de la casa: su README lo presenta como repositorio oficial de distribución de paquetes de extensión para AniZen y Aniyomi, compilados y firmados por su sistema de integración continua, con índice en formato JSON mínimo. La afirmación de firma y compilación automática es la declaración del propio README: esta pieza no verificó la firma de ningún paquete ni el contenido de extensión alguna, y la ausencia de LICENSE en la raíz queda declarada en Huecos.

### Las notas de la versión estable reciente, sin adorno

La nota oficial de la v1.2.1, publicada el 26 de diciembre de 2026, anuncia tres bloques. Primero, un control de descargas concurrentes por fuente con un deslizador en los ajustes de descarga. Segundo, iconos de banderas de idioma mejorados con mejor soporte de palabras clave al encogerse las insignias. Tercero, una reorganización interna del reproductor con controladores dedicados para sesiones y precarga de episodios. En la parte de correcciones declara progreso de descarga y tiempos estimados revisados, mejor manejo de esperas largas y de retos de Cloudflare, correcciones de cierres y bloqueos vinculados a listas de reproducción HLS y al servicio en segundo plano, y sincronización de insignias en biblioteca y pantallas de detalle. Cada frase procede de la nota del proyecto: la describimos porque orienta qué cambió cerca del corte, no porque la hayamos reproducido en un equipo.

Dos detalles prácticos de esa misma nota interesan a quien decide con calma. El proyecto pide elegir la variante `arm64-v8a` para el teléfono, lo que excluye de hecho a equipos de 32 bits o con otras arquitecturas si no se publica otra variante en esa release. Y el historial de diciembre muestra que la línea estable se mueve deprisa: quien instaló a mediados de mes ya tiene varias versiones de distancia a fin de mes. La recomendación de la casa es aburrida y útil —instalar solo desde la página de releases del repositorio citado, anotar versión y fecha, y no encadenar actualizaciones sin leer la nota de cada una— porque en un proyecto de publicación frecuente el origen del archivo importa tanto como su número de versión.

### Mantenimiento y compatibilidad declarados

El README declara que AniZen es un proyecto personal construido en solitario («solo-built», «Designed, directed, and built solo»). Esa autoría única, unida a la cadencia de diciembre y a un último push el mismo día del corte, dibuja un mantenimiento activo pero concentrado en una persona: ventaja en coherencia de diseño, riesgo en continuidad si esa persona se detiene. GitHub registra 19 forks en el grafo al corte de esta ficha, la mayoría con cero estrellas y actividad esporádica; su existencia se trata con detalle en la cadena de video, porque entre ellos aparece el origen documentado de Hikaru.

En compatibilidad, la evidencia directa es de compilación: el archivo de configuración de la app en el repositorio declara `minSdk = 26` y objetivo `targetSdk = 36` al corte, es decir, un suelo de versión de Android en el rango que el ecosistema Mihon expresa como Android 8.0 o superior. El README no publica esa cifra en texto visible —a diferencia de Mihon o Aniyomi, que sí dicen «Requires Android 8.0 or higher»—, así que esta guía la atribuye a su fuente de compilación y no a un titular del proyecto. Tampoco hay en el README una lista de arquitecturas por release más allá de la instrucción de descargar `arm64-v8a`: quien use un equipo distinto debe comprobar la página de la release concreta antes de descargar, y si solo existe esa variante y no encaja con su equipo, la respuesta honesta es esperar o elegir otro cliente, no forzar un paquete ajeno.

Sobre extensiones, AniZen hereda el modelo de Aniyomi y Anikku: la app es el reproductor y la biblioteca; el acceso a servicios externos depende de paquetes de extensión y de cada servicio destino. El repositorio de extensiones citado arriba publica el índice que la app consulta, pero cada paquete, cada sitio y cada cuenta que se use son capas con responsables distintos. Que la app declare monitorizar la salud de las extensiones —latencia y estado de conexión según su README— ayuda a diagnosticar caídas; no convierte en legítimo ni en permanente un origen de video concreto. Esta guía no enumera extensiones ni recomienda orígenes de contenido, y mantiene esa línea en todas las fichas que siguen.
## La cadena de video: del tronco Mihon a AniZen y Hikaru

### Cómo presentar una cadena de forks sin inventarla

El modelo que adoptamos para esta sección procede de la portada de Hikaru, el pariente más cercano de AniZen: su README declara en tres líneas de qué trabajo superior parte («built on upstream work from Aniyomi and Anikku»), conserva la licencia Apache-2.0 con las atribuciones exigidas y cierra con una sección de créditos que nombra a Aniyomi y Anikku como cimientos del código, junto a Anime4K y mpvEx. Ese gesto —declarar la base, conservar la licencia y acreditar— es el criterio que aplicamos a toda la cadena: un parentesco vale cuando hay campo parent en el grafo, declaración en el README o ambas cosas; cuando solo hay parecido de nombre, de captura o de lista de funciones, lo marcamos como inferencia y decimos qué evidencia falta.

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

El diagrama separa dos clases de flecha. Las flechas continuas son hechos reproducibles en la fecha del corte: un campo parent de GitHub o una frase literal del README de cada proyecto. La flecha discontinua hacia Hikaru es una inferencia fuerte pero no declarada así por su portada: Hikaru dice partir de Aniyomi y Anikku, no de AniZen, aunque la evidencia reunida —un fork `SA-San49/AniZen` del propio autor de Hikaru creado meses antes, una rama `rebrand/hikaru` en su repositorio y un README que comparte con el de AniZen 93 de 107 líneas tras normalizar los nombres— apunta a que Hikaru es la continuación con otro nombre del trabajo de AniZen. Lo contamos con las dos etiquetas, evidencia e inferencia, para que nadie confunda una conclusión razonable con una declaración del proyecto.

Hay también una comprobación de cortesía en el otro sentido: la página oficial de bifurcaciones respaldadas de Aniyomi, consultada el 31 de diciembre de 2026, enumeraba en esa fecha solo a Animiru y Animetail como forks respaldados. AniZen, Anikku, Tadami y Hikaru no aparecían en esa lista breve, aunque Anikku y AniZen acreditan a Aniyomi en sus propios README. Respaldado por la organización madre y declarado por el hijo son dos afirmaciones distintas y ambas se citan por separado en las fichas siguientes; ninguna de las dos certifica por sí sola calidad, seguridad o legalidad de contenido.

### AniYomi: el puente archivado entre la lectura y el video

**Aniyomi** · https://github.com/aniyomiorg/aniyomi · ★7.929 (GitHub, corte 31-dic-2026) · versión: v0.18.2.1 (2026-09-14) · push: 2026-09-14 · licencia declarada: Apache-2.0 · descripción citada: «An app for manga and anime» · notas de la casa: **archivado al corte** (`archived: true` en la API); su README declara haber nacido basado en Tachiyomi/Mihon y define la app como reproductor y lector completo con reproductor configurable sobre mpv-android. La ficha completa conserva a Aniyomi como referencia genealógica obligatoria de toda la rama de video. Enlaces: releases en https://github.com/aniyomiorg/aniyomi/releases y licencia en https://github.com/aniyomiorg/aniyomi/blob/main/LICENSE.

Aniyomi es el proyecto que convirtió un lector de páginas en una casa con dos habitaciones: lectura de manga heredada de Mihon y reproducción de video con episodios, seguimiento y descargas. Su importancia para esta pieza no es nostálgica sino práctica: casi todas las bifurcaciones de video de 2026 cuelgan de su árbol o de su nombre, y su archivo en septiembre de 2026 es el hecho que explica la dispersión posterior. Quien encuentre una lista vieja que lo recomiende como opción vigente debe leer el estado archivado antes de instalar: el código queda consultable como archivo histórico, pero no cabe esperar parches ni releases nuevas en esa dirección.

Conviene fijar la ortografía oficial una sola vez: el proyecto se escribe **Aniyomi** en su README y su organización es `aniyomiorg`. La grafía «AniYomi» circula en listas y comentarios —también en encargos recientes de esta casa— y se refiere al mismo repositorio; en las búsquedas hay que probar la forma con minúscula intermedia, porque una grafía distinta puede llevar a un homónimo sin relación.

### Animiru: el fork de video puro que cambió la licencia

**Animiru** · https://github.com/animiruorg/Animiru · ★974 (GitHub, corte 31-dic-2026) · versión: v0.20.1.2 (2026-11-18) · push: 2026-12-28 · licencia declarada: GPL-3.0 · descripción citada: «video player and library manager» · notas de la casa: activo y sin archivar; fork directo en el grafo de GitHub de `aniyomiorg/aniyomi`, con rama principal `animiru-new-main`; su README se declara fork de Mihon y Aniyomi, recorta la parte de lectura de manga y exige Android 8.0 o superior. Es uno de los dos forks respaldados en la página oficial de Aniyomi consultada al corte. Enlaces: releases en https://github.com/animiruorg/Animiru/releases y licencia en https://github.com/animiruorg/Animiru/blob/animiru-new-main/LICENSE.

El dato jurídico es el cambio de licencia: Animiru publica bajo GPL-3.0 donde Aniyomi lo hacía bajo Apache-2.0. Para quien solo quiere usar la aplicación el cambio apenas se nota; para quien quisiera reutilizar su código en otro proyecto cambia por completo el reparto de obligaciones. Es el ejemplo que esta guía usa para recordar que un fork puede quedarse visualmente igual a su padre y, sin embargo, regirse por otra licencia: hay que leer el archivo LICENSE de cada bifurcación, no heredar el del tronco por costumbre.

### Anikku: la versión de video dentro de la casa Komikku

**Anikku** · https://github.com/komikku-app/anikku · ★1.224 (GitHub, corte 31-dic-2026) · versión: v0.2.1 (2026-12-28) · push: 2026-12-31 · licencia declarada: GPL-3.0 · descripción citada: «Free and open source anime watcher for Android» · notas de la casa: activo y sin archivar; alojado en la organización `komikku-app`, la misma de Komikku; no figura como fork en el grafo (`fork: false`), pero su README declara basarse en Aniyomi, se define como reproductor completo de anime y enlaza su canal preview. Enlaces: releases en https://github.com/komikku-app/anikku/releases y licencia en https://github.com/komikku-app/anikku/blob/master/LICENSE.

Anikku importa por dos razones que no salen en su ficha breve. La primera es genealógica: AniZen lo acredita, junto a Aniyomi, como fundación de su código, así que Anikku es ascendiente directo declarado de la pieza protagonista y no un simple primo de lista. La segunda es de ecosistema: convive bajo el mismo tejado organizativo que Komikku, el lector de manga más frecuente del tronco Mihon al cierre de 2026, lo que explica que ambos compartan servidor de comunidad, estilo de página y cadencia de releases preview. Quien comparó Komikku para leer y Anikku para ver ya conoce esa convivencia; aquí solo se registra con fecha y licencia, sin duplicar la ficha de lectura de la Publicación 22.

### Animetail: el híbrido que mantuvo manga y video

**Animetail** · https://github.com/Animetailapp/Animetail · ★652 (GitHub, corte 31-dic-2026) · versión: v0.20.4.0 (2026-08-05) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Official fork of Aniyomi» · notas de la casa: activo y sin archivar; fork directo en el grafo de `aniyomiorg/aniyomi`, con push el mismo día del corte aunque su última release estable visible sea de agosto de 2026; conserva el enfoque combinado de lectura y video del padre, añade pantalla principal multimedia y declara compatibilidad de banner con Android TV. Es el segundo fork respaldado en la página oficial de Aniyomi. Enlaces: releases en https://github.com/Animetailapp/Animetail/releases y licencia en https://github.com/Animetailapp/Animetail/blob/master/LICENSE.

La diferencia entre Animetail y sus primos de video puro es de alcance, no de prestigio: mantiene las dos habitaciones —leer páginas y ver episodios— en una sola aplicación y bajo la misma licencia Apache-2.0 del padre. Para una persona que alterna ambos hábitos en un solo teléfono puede ahorrar una instalación; para quien solo ve video, esa amplitud también significa más superficie que mantener y más permisos que revisar. Su última estable de agosto con actividad de código en diciembre dibuja un proyecto en movimiento sin release reciente: quien lo evalúe debe mirar la página de releases ese día y no dar por bueno el número de agosto sin comprobar si el canal preview ha avanzado más.

### Tadami: el fork directo que añadió novela al video

**Tadami (fork de Aniyomi)** · https://github.com/andarcanum/Tadami-Aniyomi-fork · ★325 (GitHub, corte 31-dic-2026) · versión: v0.73-Rewind (2026-12-27) · push: 2026-12-27 · licencia declarada: Apache-2.0 · descripción citada: «An app for manga, anime and ranobe» · notas de la casa: activo y sin archivar; fork directo en el grafo de `aniyomiorg/aniyomi`, que suma soporte de novela ligera/ranobe al tronco de manga y anime. No debe confundirse con otro repositorio llamado simplemente Tadami, prototipo de aprendizaje sin licencia en raíz citado en la Publicación 22. Enlaces: releases en https://github.com/andarcanum/Tadami-Aniyomi-fork/releases y licencia en https://github.com/andarcanum/Tadami-Aniyomi-fork/blob/main/LICENSE.

Tadami cierra el círculo de forks directos de Aniyomi que seguían publicando al corte. Su interés para la cadena de video es de contraste: donde Animiru y Anikku recortaron la lectura para concentrarse en el reproductor, y Animetail conservó las dos funciones, Tadami añadió una tercera. Tres respuestas distintas al mismo archivo del padre en menos de un año explican por qué las listas de «el fork de Aniyomi» envejecen tan deprisa: la pregunta útil ya no es cuál es el fork, sino qué alcance, qué licencia y qué ritmo de releases tiene el que estás mirando.

### Hikaru: el pariente cercano que adoptó el modelo de presentación

**Hikaru** · https://github.com/SA-San49/Hikaru · ★7 (GitHub, corte 31-dic-2026) · versión: v0.6.001 (2026-12-25) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada del README: «A personal anime & movie client for Android.» · notas de la casa: activo y sin archivar; no figura como fork en el grafo (`fork: false`); su README declara ser una app independiente construida sobre el trabajo superior de Aniyomi y Anikku, conserva la Apache-2.0 con atribuciones, acredita a Aniyomi, Anikku, Anime4K y mpvEx, y publica su configuración con `minSdk = 26` y paquete `app.hikaru`. Enlaces: releases en https://github.com/SA-San49/Hikaru/releases y licencia en https://github.com/SA-San49/Hikaru/blob/main/LICENSE.

Hikaru es la pieza que el dueño de esta casa señaló como modelo de presentación, y al abrirla en vivo se entiende por qué: en pocas líneas declara base, licencia y créditos, y el resto de su portada describe el mismo reproductor con escalado, descargas y estadísticas que AniZen. La comparación línea a línea de ambos README, normalizando solo los nombres propios, arrojó 93 líneas comunes sobre 107 en cada documento al corte: no es una coincidencia de género, es el mismo árbol de trabajo con otro nombre, otro paquete y otra página de releases. Su autor ya había bifurcado AniZen en el grafo meses antes —la ficha siguiente— y su repositorio conserva una rama de renombrado a Hikaru, donde el cambio de identidad quedó registrado en el propio historial.

La conclusión honesta tiene dos pisos. Como hecho declarado, Hikaru se presenta como construido sobre Aniyomi y Anikku y no menciona a AniZen entre sus créditos. Como inferencia documentada, su parentesco operativo con AniZen es la explicación más parsimoniosa de la coincidencia de portada, funciones, créditos y cronología. Esta guía adopta el modelo de Hikaru —declarar base, licencia y créditos en la cabecera de cada ficha— sin copiar su contenido, y deja la flecha AniZen→Hikaru marcada como inferencia en el diagrama, que es exactamente el trato que pedimos a cualquier árbol de forks bien presentado.

### El fork con nombre propio y los homónimos que no lo son

**Fork SA-San49 de AniZen** · https://github.com/SA-San49/AniZen · ★1 (GitHub, corte 31-dic-2026) · versión: releases visibles con fechas de septiembre de 2026, la más reciente localizada el 2026-09-21 · push: 2026-10-28 · licencia declarada: Apache-2.0 · descripción citada: «This fork of AniZen has schedule, announcements , few more features and quality of life change's» · notas de la casa: fork directo en el grafo de `salmanbappi/AniZen`, creado el 25 de agosto de 2026; su push más reciente localizado es anterior a la creación de Hikaru, lo que lo sitúa como antecedente en grafo del renombrado posterior. No se comprobó release estable posterior a septiembre en ese repositorio al corte.

Entre los 19 forks en grafo de AniZen al corte, este es el único que conecta con una línea propia posterior con releases y nombre nuevo. El resto eran, en su mayoría, copias con cero estrellas y actividad esporádica —instantáneas de un botón de fork—, útiles como señal de interés pero no como proyectos con mantenimiento distinguible. Cuentarlos en una ficha como si fueran alternativas sería inflar la cadena: por eso esta pieza los agrupa en una sola frase con su número y fecha, y reserva ficha completa a las bifurcaciones con release, push reciente o renombrado propio.

La búsqueda por nombre «AniZen» devolvió además una treintena de homónimos sin relación acreditada: tiendas virtuales, proyectos web de seguimiento, un cliente de escritorio para Windows que declara no ser un fork y varias copias sin actividad. Ninguno figura en la cadena porque ninguno comparte árbol, parent ni declaración con el cliente Android de `salmanbappi`. El caso contrario también existe y conviene citarlo: `N3trune/Ngen` aparece en el grafo como fork de AniZen con release v1.1.11 fechada el 30 de diciembre de 2026 y licencia Apache-2.0 localizada en su raíz, pero su README estaba vacío al corte y el límite de consultas de la API impidió cerrar su contador de estrellas ese día; queda por tanto fuera de las fichas completas y declarado en Huecos, sin inventar el dato que falta.

## Antecedentes y bifurcaciones de video

### Tres maneras de heredar, una sola manera de comprobar

El ecosistema de video hereda por tres vías que las listas rápidas confunden. La primera es el fork en el grafo: GitHub guarda el campo parent cuando alguien pulsa el botón de bifurcar, y es el caso de Animiru, Animetail y Tadami respecto a Aniyomi, y del fork de SA-San49 respecto a AniZen. La segunda es la derivación declarada: el proyecto copia o continúa el árbol en un repositorio nuevo, GitHub muestra `fork: false` y el parentesco solo se sostiene por la frase del README —Anikku respecto a Aniyomi, AniZen respecto a Aniyomi y Anikku, Hikaru respecto a Aniyomi y Anikku—. La tercera es la afinidad sin código compartido acreditado: mismo género, mismas capturas o mismo nombre, sin parent ni declaración. Solo las dos primeras vías entran en el diagrama; la tercera se nombra únicamente para descartarla, como se hizo con los homónimos de AniZen.

La Publicación 22 ya dejó fijada esta distinción para todo el árbol de lectores y esta pieza la aplica sin repetir su texto: allí vive el mapa completo de familias Mihon, J2K, Kotatsu y novelas, y aquí solo se desarrolla la rama de video con las fichas reverificadas el 31 de diciembre de 2026. Quien quiera el tronco de manga completo tiene su guía; quien llegó buscando AniZen encontrará su ascendencia inmediata sin tener que reconstruirla desde listas de terceros.

### Tabla de la cadena de video al corte

| Proyecto | Parentesco y su evidencia | Estado al 31-dic-2026 | Última versión visible | Licencia |
|---|---|---|---|---|
| Mihon | Tronco; Aniyomi declara basarse en Mihon | Activo | v0.21.3 (2026-10-25) | Apache-2.0 |
| Aniyomi | Declarado en su README sobre Mihon | Archivado | v0.18.2.1 (2026-09-14) | Apache-2.0 |
| Animiru | Fork en grafo de Aniyomi | Activo | v0.20.1.2 (2026-11-18) | GPL-3.0 |
| Animetail | Fork en grafo de Aniyomi | Activo | v0.20.4.0 (2026-08-05) | Apache-2.0 |
| Tadami | Fork en grafo de Aniyomi | Activo | v0.73-Rewind (2026-12-27) | Apache-2.0 |
| Anikku | Declarado en README sobre Aniyomi | Activo | v0.2.1 (2026-12-28) | GPL-3.0 |
| AniZen | Declarado en README sobre Aniyomi y Anikku | Activo | v1.2.1 (2026-12-26) | Apache-2.0 |
| Hikaru | Declarado sobre Aniyomi y Anikku; vínculo con AniZen inferido | Activo | v0.6.001 (2026-12-25) | Apache-2.0 |

La tabla resume fichas, no las sustituye: cada fila se sostiene en la ficha con URL, contador, versión fechada y licencia que aparece junto a su nombre en las secciones anteriores. Léase también en negativo: ningún proyecto de la tabla aparece archivado salvo Aniyomi, y ninguna fila promete disponibilidad de contenido. La cadena está viva en diccionario —diciembre de 2026 publica en casi todas las filas—, pero viva no es sinónimo de intercambiable: cada salto cambia licencia en dos casos, alcance en tres y mantenedor en todos.

### Compatibilidad entre eslabones: lo que se puede afirmar y lo que no

Con evidencia documental se puede afirmar poco y útil. Primero, la base compartida: Animiru, Animetail y Tadami declaran Android 8.0 o superior en sus portadas, y AniZen y Hikaru declaran `minSdk = 26` en su configuración de compilación, el mismo suelo expresado de otra forma. Segundo, el modelo de extensiones es común en toda la rama: la aplicación no incluye las fuentes, se apoya en paquetes externos y en índices publicados aparte, como el repositorio de extensiones de AniZen citado en su ficha. Tercero, los respaldos y bibliotecas no se presumen intercambiables entre eslabones distintos: que dos apps compartan padre no garantiza que una restaure la copia de la otra, y la regla de la casa —copia pequeña de prueba, versión de origen y destino anotadas, original conservado— sigue aplicando aunque el árbol sea el mismo.

No se puede afirmar, en cambio, que una extensión publicada para un eslabón funcione en otro sin comprobarlo en ese cliente y esa versión; que un respaldo de AniZen se restaure en Hikaru aunque compartan funciones; ni que la coexistencia de paquetes `app.anizen` y `app.hikaru` en un teléfono equivalga a sincronización entre ambos. Son preguntas de prueba en dispositivo, fuera del alcance documental de esta pieza, y quedan formuladas como Huecos para quien quiera resolverlas con un equipo identificado.
## Novedades de la rama Mihon: versiones estables, preview y futuro anunciado

### Primero, una dirección que no es el tronco

La orden de esta pieza citaba la rama Mihon por la dirección `mihon/mihon`. Al abrirla en vivo el 31 de diciembre de 2026 resolvió a un repositorio real pero distinto del tronco conocido, y la diferencia importa porque una guía que citara esa dirección como si fuera Mihon mandaría a sus lectores a un callejón. Se documenta el hallazgo completo en su ficha y se desarrolla después la rama verdadera, que es la tratada en la Publicación 22 y la que alimenta a toda la cadena de video.

**Mihon (dirección mihon/mihon)** · https://github.com/mihon/mihon · ★50 (GitHub, corte 31-dic-2026) · versión: sin releases ni tags visibles (consulta 2026-12-31) · push: 2025-04-01 · licencia declarada: AGPL-3.0 · descripción citada: «Free and open source manga reader» · notas de la casa: organización distinta de `mihonapp`; árbol pequeño de 77 archivos al corte, sin README en la raíz y con configuración de aplicación esqueleto (versión de trabajo «2025.0», paquete `app.mihon.android`); no es el tronco Mihon de la cadena Tachiyomi→Mihon→Aniyomi ni publica versiones descargables. Enlace de su licencia: https://github.com/mihon/mihon/blob/main/LICENSE.

Lo que se puede decir de esa dirección es solo lo observable: existe, está bajo una organización llamada `mihon`, usa licencia AGPL-3.0 frente a la Apache-2.0 del tronco, no actualiza su código desde abril de 2025 y carece de releases. Lo que no se puede decir —quién la mantiene con qué intención, si es un experimento, un espejo parcial o un proyecto embrionario— no aparece en sus archivos consultados y queda como hueco declarado. La lección práctica vale más que el proyecto: en este ecosistema copiar una dirección de memoria sin abrirla puede cambiar de tronco, de licencia y de década de desarrollo con solo cambiar el propietario de la URL.

### El tronco verdadero: Mihon y su última estable del año

**Mihon** · https://github.com/mihonapp/mihon · ★26.700 (GitHub, corte 31-dic-2026) · versión: v0.21.3 (2026-10-25) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; tronco de lectura del que desciende Aniyomi según su propio README; exige Android 8.0 o superior y declara no estar afiliado a proveedores de contenido ni alojar contenido alguno. Enlaces: releases en https://github.com/mihonapp/mihon/releases y licencia en https://github.com/mihonapp/mihon/blob/main/LICENSE.

La nota oficial de la v0.21.3, del 25 de octubre de 2026, es la pieza de futuro anunciado más concreta de toda esta publicación. El proyecto avisa en cabecera que esa versión es la última mayor que soporta el formato de respaldo antiguo `.tachibk` de Tachiyomi: a partir de la siguiente, Mihon ya no podrá restaurarlo, y la versión siguiente dejará además de ser compatible con las extensiones antiguas de Tachiyomi (las de la generación 1.4). La nota lo atribuye a reducir la carga de mantenimiento y simplificar funciones venideras, y da la instrucción práctica exacta: quien tenga un respaldo `.tachibk` debe restaurarlo primero en la v0.21.3 y después actualizar, porque ese puente se retira. Es un plan publicado por el propio proyecto en su release, no una especulación de esta guía, y afecta directamente a la cadena de video: los forks que sigan al tronco en compatibilidad heredarán esa retirada de formatos viejos.

En funciones, la misma nota anuncia un ajuste de formato de hora a elección y una opción activada por defecto que oculta cabeceras sensibles —tokens de acceso— en los registros para que sea más seguro compartirlos al reportar fallos, además de respaldos más rápidos y con menos memoria, ordenación de la actualización de biblioteca empezando por las fuentes con más entradas y una reconstrucción de la pantalla de descargas. La nota anterior, v0.21.2 del 13 de octubre, fue casi toda de correcciones de actualización desde la serie 0.20.x, y la v0.21.0 de octubre introdujo búsqueda por identificador en más seguidores, preferencias de contenido para extensiones en tres niveles y fusión de duplicados al actualizar con aviso expreso de hacer respaldo antes. Son hechos de changelog atribuidos a su fuente; el detalle completo enlazado en la ficha no se reproduce aquí para no duplicar la genealogía de la Publicación 22.

**Mihon Preview (canal de desarrollo)** · https://github.com/mihonapp/mihon-preview/releases · ★485 (GitHub, corte 31-dic-2026) · versión observada: nightly r8344 (2026-12-23) y compilación TachiyomiX 1.7 build 2 marcada pre-release (2026-12-23) · push: 2026-12-25 · licencia declarada: Apache-2.0 · descripción citada del README: «Mihon app preview builds» · notas de la casa: repositorio separado de compilaciones preview enlazado desde la portada de Mihon, que distingue el distintivo Stable del distintivo Beta y remite las descargas estables a su propia página. Las nightly son el canal donde el futuro anunciado —primero el adiós a las extensiones antiguas, después a los respaldos viejos— se prueba antes de llegar a la estable; esta guía no probó ninguna nightly en dispositivo.

### Qué hay de roadmap y qué es solo conversación

Separado queda el resto. Al corte, la portada de Mihon no publica un calendario de funciones con fechas: enlaza su registro de cambios, su documentación y sus incidencias abiertas, y las decisiones de futuro verificables viven dentro de las notas de release, como el aviso de retirada de formatos de la v0.21.3. Las compilaciones TachiyomiX marcadas pre-release en el canal preview muestran trabajo experimental en curso, pero su numeración de build no es un compromiso de llegada a la estable ni una fecha. Cualquier afirmación del tipo «la próxima versión traerá tal función en tal mes» que no se apoye en una nota oficial enlazada pertenece a la conversación de la comunidad, no a esta guía, y así se trata en el Veredicto: se afirma el plan de retirada porque está escrito en la release, y no se afirma calendario alguno que ningún documento del proyecto sostenga.

La traducción práctica para la cadena de video es de calendario, no de titulares. Aniyomi quedó archivado en septiembre de 2026 sobre una base de Mihon anterior a esta retirada de formatos; sus forks activos decidirán cada uno cuándo seguir al tronco y cuándo quedarse atrás. AniZen y Hikaru, que declaran base en Aniyomi y Anikku, heredan esa pregunta con un eslabón más de distancia. Quien evalúe hoy cualquiera de ellos debería anotar qué formato de respaldo y qué generación de extensiones acepta la versión concreta que instala, porque esa compatibilidad documental —no el nombre de pantalla— es lo que caduca primero.

## Reconocimiento: legado de Aniyomi, TachiyomiSY, Komikku y ShinKu

### AniYomi: el puente archivado al que todos deben una habitación

El reconocimiento que pide el encargo de esta pieza empieza por el proyecto que ya no está activo: Aniyomi, archivado verificado el 14 de septiembre de 2026 en su v0.18.2.1. Su aporte concreto y documentado no es una lista de pantallas sino una arquitectura que sobrevive en sus descendientes: tomar el lector de Mihon, añadirle un reproductor de video configurable construido sobre mpv-android con sus propios ajustes, gestos, subtítulos y paneles, y sostener ambas cosas —capítulos y episodios— bajo un mismo modelo de biblioteca, categorías, seguimiento y respaldo. Cada fork de la tabla anterior conserva pedazos reconocibles de esa decisión: Animiru su reproductor sin la lectura, Animetail las dos habitaciones juntas, Anikku la versión recortada al video, AniZen y Hikaru las funciones de cabecera de episodio y descargas reescritas con otro diseño.

Sin hagiografía, el mismo expediente obliga a decir la otra mitad: el proyecto se congeló. Su último push y su última versión comparten fecha de septiembre, su capítulo de cierre no deja releases posteriores y la organización madre mantiene en su web una página breve de forks respaldados donde solo figuran dos nombres. Archivado no significa borrado —el código sigue consultable y los forks lo continúan—, pero sí significa que quien instale algo de esta familia en 2027 lo instala sobre el mantenimiento de un hijo, no del padre. Nombrar ese límite es parte del reconocimiento honesto: Aniyomi merece crédito por el puente y claridad sobre el estado del puente, en la misma frase.

A las personas y equipos se les nombra solo donde las fuentes públicas lo hacen. Los README consultados acreditan a los proyectos —Mihon como origen declarado de Aniyomi; Aniyomi y Anikku como fundación declarada de AniZen y Hikaru; Anime4K y mpvEx como componentes acreditados en ambas portadas— y las notas de release de Mihon firman a sus contribuidores por alias público de GitHub. Esta guía no construye biografías ni atribuye autorías que los archivos no sostengan: el legado se documenta por artefactos —licencias conservadas, créditos repetidos, árboles bifurcados— que cualquier lector puede reabrir en la sección de enlaces.

### TachiyomiSY y Komikku: la línea de lectura que sostiene al video

La línea SY/Komikku no es la protagonista de esta pieza —su mapa completo, con J2K, Kotatsu y las salas de novela, vive en la Publicación 22—, pero sí es su condición de fondo: Anikku vive dentro de la organización Komikku, y el tronco del que Aniyomi partió se mantiene y se mueve por esa línea de lectura. Se reverifican por tanto sus dos fichas de referencia con el corte de hoy, sin duplicar el análisis de familias de la pieza hermana.

**TachiyomiSY** · https://github.com/jobobby04/TachiyomiSY · ★4.252 (GitHub, corte 31-dic-2026) · versión: 1.13.2 (2026-07-13) · push: 2026-12-20 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; fork en grafo de `az4521/TachiyomiAZ` según su propia portada, que lo describe construido sobre aquella base para empujar usabilidad y funciones sin perder la vía de recibir novedades del tronco. Enlaces: releases en https://github.com/jobobby04/TachiyomiSY/releases y licencia en https://github.com/jobobby04/TachiyomiSY/blob/master/LICENSE.

**Komikku** · https://github.com/komikku-app/komikku · ★5.256 (GitHub, corte 31-dic-2026) · versión: v1.14.3 (2026-12-28) · push: 2026-12-28 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su README lo vincula al tronco Mihon/TachiyomiSY y exige Android 8.0 o superior; publica en diciembre de 2026 una cadencia de releases que incluye la v1.14.3 cerrando el año. Enlaces: releases en https://github.com/komikku-app/komikku/releases y licencia en https://github.com/komikku-app/komikku/blob/master/LICENSE.

El aporte documentado de esta línea al ecosistema de video es indirecto pero real, y se enuncia sin inflarlo: mantiene vivo el tronco de lectura sobre el que Aniyomi se fundó, publica el canal preview y la cultura de releases fechadas que luego imitan los forks de video, y alberga a Anikku, ascendiente declarado de AniZen. Cuando una nota de Mihon retira un formato antiguo, es esta línea —SY, Komikku y los demás lectores del tronco— quien decide con qué velocidad lo siguen los clientes de video que heredan su modelo de extensiones. Reconocerla aquí es reconocer el suelo común, no absorber su ficha: para elegir lector de manga, la Publicación 22 sigue siendo la guía.

### ShinKu: la rama SY con nombre propio, al día del corte

**ShinKu** · https://github.com/Harrys-HQ/ShinKu · ★64 (GitHub, corte 31-dic-2026) · versión: estable 2.8.16 (2026-12-31) y pre-release 2.8.17-preview.1 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «a modern, rebranded, and enhanced fork of TachiyomiSY/Mihon, designed for a immersive and intelligent manga-reading experience.» · notas de la casa: activo y sin archivar; su README se declara fork del base SY, a su vez fork con funciones del tronco Mihon, centrado en lectura de manga e imagen; la ficha de la Publicación 17 lo registraba en la 2.8.12 del 21 de diciembre, y al corte de esta pieza ya había publicado dos versiones estables y una pre-release más en diez días. Enlaces: releases en https://github.com/Harrys-HQ/ShinKu/releases y licencia en https://github.com/Harrys-HQ/ShinKu/blob/main/LICENSE.

ShinKu entra en esta publicación por la línea que el encargo manda reconocer —la rama TachiyomiSY/Komikku en su ecosistema de lectores— y por contraste útil: es un lector de páginas, no un cliente de video, y convive en el mismo árbol sin cumplir la misma tarea. Su cadencia de fin de diciembre, con estable y pre-release el mismo día del corte, ilustra el mismo fenómeno que AniZen en el otro extremo del tronco: proyectos pequeños publicando a velocidad de comunidad, donde la distancia entre lo anunciado en una portada y lo probado en un teléfono lo pone cada lector con su propia prueba acotada. Nada de lo anterior convierte a ShinKu en alternativa de video ni a AniZen en lector de manga; la frontera editorial de la Publicación 17 se mantiene intacta.
## Cómo elegir hoy: criterios, compatibilidad y riesgos

### Para quién AniZen es recomendable hoy, con sus límites escritos

Con el expediente completo encima de la mesa, el veredicto condicionado de esta casa es el siguiente. AniZen es **candidato recomendable para probar** si se cumplen a la vez cuatro condiciones: necesitas un cliente Android centrado en video y no en lectura de páginas; puedes obtener el paquete desde su página oficial de releases y comprobar que corresponde a tu arquitectura (`arm64-v8a` en la instrucción del proyecto al corte) y a tu versión de Android según su configuración publicada (`minSdk = 26`); tienes a mano contenido o una fuente cuya autorización sabes establecer por tu cuenta; y aceptas mantener una aplicación de un solo autor con publicación frecuente, lo que incluye leer notas de versión y guardar tus propios respaldos. Si esas cuatro piezas encajan, su ficha ofrece lo que esta guía puede sostener sin haberlo ejecutado: licencia clara en el código, créditos de ascendencia declarados, canal estable y canal preview separados y una actividad de diciembre de 2026 que no es un espejismo de un solo día.

No es recomendable como primera opción si no se cumple alguna de esas condiciones. Si tu necesidad es leer manga, cómic o novela, el tronco Mihon y sus parientes de la Publicación 22 están mejor ajustados al trabajo. Si lo que buscas es una sola aplicación que lea y vea, Animetail o Tadami mantienen ese alcance combinado con ficha propia en esta misma pieza. Si no puedes distinguir el paquete oficial de una copia reenviada, o si la única fuente que conoces no te permite establecer su autorización, la decisión responsable es no instalar todavía y resolver antes la pregunta de origen. Y si necesitas soporte garantizado, fechas de publicación estables o una organización detrás del proyecto, un cliente de autor único con cadencia semanal no es el perfil que debes buscar, por bien que su portada esté escrita.

Entre AniZen y Hikaru, la elección al corte no puede apoyarse en una prueba de rendimiento que esta guía no hizo: ambos declaran la misma ascendencia, la misma licencia y funciones casi idénticas en portada, con historiales de release distintos (AniZen en la serie 1.2.x con preview propia en r5135; Hikaru en la serie 0.6.x). Los criterios documentales que sí separan son tres: madurez visible del repositorio (AniZen lleva publicado desde enero de 2026 y acumula más de doscientas estrellas frente a las siete de Hikaru al corte, sin que las estrellas midan calidad); canal y cadencia (AniZen separa estable semanal y preview diaria; Hikaru publica releases numeradas con otro ritmo); y transparencia de linaje (AniZen acredita a Aniyomi y Anikku en su portada, Hikaru hace lo mismo y añade el gesto de renombrado en su historial). Quien ya tenga una instalación funcionando de una de las dos y pueda restaurarla no necesita cambiar por esta guía; quien empiece de cero debería elegir por canal oficial, respaldo comprobado y gusto de interfaz tras una prueba pequeña, en ese orden.

Frente a Animiru y Anikku, el criterio es de alcance y licencia. Animiru y Anikku recortaron la lectura y se concentran en reproducir, bajo GPL-3.0; AniZen también es de video puro, pero bajo Apache-2.0 y con un reproductor más personalizado según su documentación. Para usar la aplicación en el teléfono la licencia apenas pesa; para reutilizar código o redistribuir una versión modificada, la diferencia entre GPL-3.0 y Apache-2.0 es sustantiva y debe leerse en cada LICENSE antes de tocar nada. Frente a Animetail y Tadami, el criterio es el número de habitaciones: si solo ves video, las aplicaciones combinadas añaden superficie sin añadir lo que buscas; si lees y ves en un solo sitio, AniZen no cubre la mitad de lectura.

### Riesgos concretos del ecosistema, con fecha

El primer riesgo es el recambio de nombres. En el mismo trimestre, AniZen publicó una decena de estables, su fork de SA-San49 dejó de moverse en octubre y ese trabajo reapareció como Hikaru con paquete y releases propios. Nada de eso es escandaloso —es la dinámica normal de un ecosistema de forks—, pero obliga a citar siempre URL, paquete y versión, nunca solo el nombre de pantalla. Un «tengo AniZen» sin más datos no distingue entre tres canales posibles al corte de esta pieza.

El segundo riesgo es el archivo silencioso del padre. Aniyomi cerró su árbol en septiembre de 2026 y su página de forks respaldados quedó reducida a dos nombres; las listas viejas siguen apuntando al padre como si nada hubiera pasado. Cualquier guía, vídeo o respuesta de foro anterior a esa fecha debe leerse con esa corrección encima: el linaje histórico se conserva, la recomendación de instalación nueva cambia de eslabón.

El tercer riesgo es la retirada de compatibilidad del tronco. Mihon anunció en su v0.21.3 el fin del respaldo `.tachibk` tras esa versión y el adiós a las extensiones de la generación antigua de Tachiyomi en la siguiente. Los clientes de video que sigan esa vía heredarán el corte en su momento; los que no la sigan quedarán sobre un formato cada vez más viejo. Antes de migrar bibliotecas entre eslabones, la única pregunta con respuesta útil es qué formato de respaldo acepta exactamente la versión que vas a instalar, escrita en su nota de esa versión.

El cuarto riesgo es de procedencia del paquete. Un cliente popular genera copias reenviadas por chats y espejos sin firma comprobable. La defensa es aburrida: descargar solo desde la página de releases del repositorio citado en cada ficha, anotar fecha y versión, no conceder permisos innecesarios a una aplicación recién instalada y detener cualquier actualización que llegue por un canal que no puedas atribuir al proyecto. Este análisis es documental: no hubo builds ni pruebas en dispositivo en este entorno, y ninguna frase de esta guía debe leerse como si las hubiera habido.

## Tutorial de evaluación responsable en casa

### Antes de descargar: cuatro comprobaciones de papel

1. **Fija el repositorio exacto.** Escribe la dirección completa de la ficha que corresponde a tu elección —AniZen, Hikaru, Animiru, Anikku, Animetail o Tadami— y comprueba que la página abierta coincide letra a letra, incluido el propietario. Si la dirección viene de un mensaje reenviado, trátala como no verificada hasta abrirla y compararla con la ficha de esta guía.
2. **Distingue canal estable y canal preview.** En AniZen, la línea estable va por la serie 1.2.x ya en diciembre y el preview por compilaciones numeradas en su repositorio separado; en Mihon, el distintivo Stable y el distintivo Beta conviven en la misma portada. Para una primera prueba se elige el canal estable y se anota su etiqueta exacta con fecha.
3. **Comprueba arquitectura y suelo de Android en la release.** Busca en la nota de esa versión la variante que el proyecto indica —`arm64-v8a` en AniZen y Hikaru al corte— y contrasta el suelo declarado por cada proyecto: Android 8.0 o superior en portadas del tronco y de Aniyomi, Animiru y Animetail; `minSdk = 26` en la configuración publicada de AniZen y Hikaru. Si tu equipo no encaja en la variante publicada, no fuerces paquetes de terceros.
4. **Lee la licencia del cliente que vas a instalar.** Apache-2.0 en AniZen, Hikaru, Animetail, Tadami, Aniyomi y Mihon; GPL-3.0 en Animiru y Anikku. Anota cuál rige tu caso y recuerda que ninguna de las dos autoriza por sí sola contenido alguno.

### La primera prueba, pequeña y reversible

Empieza con un archivo local propio o con una fuente cuya autorización ya conoces, nunca con la biblioteca entera ni con una cuenta importante. Observa lo observable: si el reproductor abre el archivo, qué controles responde, cómo se comporta el botón de retroceso, si la aplicación pide permisos coherentes con la tarea y qué ocurre al cerrar sin guardar. Anota modelo de teléfono, versión de Android, versión exacta de la aplicación, canal de descarga y fecha: cinco datos que convierten una impresión en un reporte útil para otra persona.

Si la prueba pasa, el paso siguiente es el respaldo, no la migración. Exporta una copia pequeña de biblioteca o lista, guárdala fuera de la aplicación y comprueba que puedes restaurarla antes de confiarle tu colección. Entre eslabones distintos —de AniZen a Hikaru, de Aniyomi a cualquier hijo— no des por bueno ningún formato sin esa comprobación, y entre generaciones del tronco recuerda el aviso de Mihon sobre el respaldo `.tachibk`: la restauración puente se hace en la última versión que lo soporta, anunciada como la v0.21.3.

Por último, decide qué capa no necesitas. Si solo ves video con archivos propios, no hace falta añadir repositorios de extensiones ni conceder acceso a red más allá de lo que la tarea exige. Si añades el repositorio de extensiones de AniZen, hazlo copiando su dirección desde su README oficial y revisando cada paquete por separado: quién lo mantiene, qué permisos pide y a qué dominio conecta. Detenerse ante una respuesta que no puedes atribuir es un resultado válido de la evaluación, no un fracaso.

### Cuaderno de decisión: cinco preguntas antes de recomendar

Ante cualquier pariente de la cadena, escribe la respuesta a estas cinco preguntas con su fuente y su fecha. Si una respuesta no tiene fuente, la pregunta queda abierta y la recomendación se vuelve condicionada o se retira.

- **¿Qué tarea concreta resuelvo con este cliente?** Ver video local, seguir episodios con una fuente autorizada o solo llevar una lista son trabajos distintos y piden aplicaciones distintas.
- **¿Quién mantiene cada capa?** Aplicación, canal de releases, repositorio de extensiones, paquete concreto y servicio destino pueden tener cuatro responsables diferentes.
- **¿Qué licencia rige el código que instalaré?** La respuesta está en el LICENSE de ese repositorio en esa fecha, no en el nombre conocido de su padre.
- **¿Puedo volver atrás?** Si no hay copia restaurable ni forma de desinstalar sin perder datos que importan, la prueba se hace más pequeña o no se hace.
- **¿Qué dato queda fuera de mi prueba?** Un archivo local que se reproduce no valida una fuente remota; una extensión que carga no valida su origen; una versión que funciona en un teléfono no habla por los demás.
## Cuaderno privado de lectura: separar evidencia de inferencia

Esta edición conserva íntegro el texto público y añade solo este cuaderno de trabajo para la conversación editorial de la casa. No aporta datos nuevos sobre AniZen ni sobre sus parientes: ordena cómo se leen los que ya están fichados, para que una corrección futura toque una línea concreta y no arrastre toda la pieza.

### Identidad del proyecto y homónimos

La unidad segura para citar en esta familia es siempre la misma: dirección exacta del repositorio, canal, etiqueta de versión y fecha de consulta. «AniZen» a secas puede señalar al cliente de `salmanbappi`, a su preview separado, a su repositorio de extensiones, a un fork de la primera página del grafo o a una treintena de homónimos sin relación que devolvió la búsqueda por nombre al corte. La ficha de la hermana Publicación 17 ya distinguía entre el dossier local de ShinKu y su página pública; en esta pieza el mismo cuidado se aplica al protagonista: el AniZen de la ficha es el de `salmanbappi/AniZen` en la v1.2.1 del 26 de diciembre de 2026, y ninguna otra dirección hereda ese dato por compartir nombre visible.

Con Hikaru ocurre lo contrario y también debe decirse con precisión: su ficha no afirma un fork de AniZen porque su portada no lo afirma. Lo que el expediente privado conserva es la cadena de indicios en el orden en que se verificaron —fork en grafo de su autor sobre AniZen con push de octubre de 2026, repositorio Hikaru creado al día siguiente de aquel push, rama de renombrado dentro del propio árbol y coincidencia de 93 sobre 107 líneas de README normalizados—. Si en el futuro el proyecto declara el vínculo en su portada, la flecha discontinua del diagrama se convierte en continua con una nota fechada; si lo niega expresamente, la inferencia se retira igual de visible. Ninguna de las dos cosas se anticipa en el texto público.

### Cómo leer las señales sin inflarlas

- Una licencia en la raíz describe las condiciones del código cubierto por ese repositorio; no audita paquetes, no autoriza contenido y no se hereda entre eslabones —Animiru y Anikku cambiaron a GPL-3.0 sobre un padre Apache-2.0—.
- Una release fechada prueba publicación, no rendimiento: la cadencia de diciembre de AniZen y de ShinKu dice actividad, no calidad medida en equipos ajenos.
- Un campo parent prueba el botón de fork, no la intención posterior: la mayoría de los 19 forks de AniZen son copias sin mantenimiento distinguible, y solo el de SA-San49 enlaza con una línea propia.
- Una declaración de README —base en Aniyomi y Anikku, firma de paquetes, monitor de extensiones— es fuente primaria de intención; se cita atribuida y no se convierte en constatación independiente.
- Una página oficial de forks respaldados prueba respaldo en esa fecha y en esa lista breve; la ausencia de AniZen en ella no prueba rechazo, solo no-respaldo visible al corte.

### Registro mínimo para una nota comunitaria

Fecha y hora local; dirección del repositorio; release, tag o commit visible; canal del paquete; modelo y versión de Android; tarea exacta ejecutada; permiso concedido; origen local o remoto del medio; resultado literal; repetición realizada; y dato que quedó fuera de la prueba. Con esos once campos, un reporte sobre cualquier eslabón de la cadena se puede contrastar sin pedir confianza a quien lo lee. Sin ellos, «funciona» y «no funciona» son adjetivos sin expediente.

### Matriz de salida de la prueba

| Lo observado | Lo que se puede decir | Lo que no se desprende |
|---|---|---|
| Un video local se reproduce en una versión concreta | Ese archivo, en ese equipo y esa versión, se reprodujo | Que otra fuente, otro códec u otro teléfono se comporte igual |
| El canal estable publica una versión nueva | El proyecto mantiene cadencia en esa fecha | Que sea estable en el sentido de ausencia de fallos |
| Un respaldo se restaura entre dos versiones | Esos dos formatos concretos conversan | Que toda la cadena restaure respaldos ajenos |
| La portada acredita a Aniyomi y Anikku | El proyecto declara esa ascendencia | Que la organización madre lo respalde o lo haya auditado |

## 🧾 Lo que se probó

### 🧪 Lo que se probó

Las comprobaciones de esta pieza fueron documentales y se ejecutaron el 31 de diciembre de 2026 contra fuentes en vivo, en este orden. Primero, identidad del repositorio: `git log`, `git status` y `git rev-parse HEAD` confirmaron que el trabajo partía del commit ff405c9b6cefeeab21680b8066beac903052b901 en la rama main, y la consulta a los dos remotos configurados devolvió ese mismo hash en `HEAD` y en `refs/heads/main` en ambos casos; no existía ningún archivo `23-*` previo en `publicaciones/`. Segundo, lectura previa completa: el molde de la casa, la Publicación 17 con sus tres variantes en lo relativo a AniZen, la Publicación 22 en su rama de Aniyomi y parientes, y la regla Feynman citada en el informe de entrega.

Tercero, barrido en vivo de cada proyecto de la cadena: la API pública de GitHub devolvió para AniZen, Mihonapp/Mihon, AniYomi, Animiru, Animetail, Anikku, Hikaru, ShinKu, TachiyomiSY, Komikku y Tadami su contador de estrellas, estado de archivado, fecha de push, rama por defecto, licencia detectada y, cuando existía, campo parent y fuente del fork; los endpoint de releases y tags de los mismos repositorios aportaron versión, fecha de publicación y marca de pre-release de las cinco entregas más recientes de cada uno. Cuando el límite de consultas de la API se agotó a mitad del barrido, los datos restantes se cerraron con fuentes equivalentes y se declaran en el informe: flujos públicos de releases (atom) de AniZen Preview, Ngen, Hikaru, Mihon y Mihon Preview, lectura directa de README, LICENSE y archivos de configuración de compilación por URL cruda, y comprobación HTTP 200 de las direcciones de licencia citadas en las fichas.

Cuarto, evidencia de parentesco línea a línea: los README de AniZen y Hikaru se normalizaron sustituyendo solo los nombres propios y se compararon sus conjuntos de líneas no vacías, con 93 líneas comunes sobre 107 en cada documento al corte; los endpoint de forks confirmaron 19 bifurcaciones en grafo de AniZen, entre ellas la de SA-San49 con push de octubre de 2026, y el campo parent de Animiru, Animetail y Tadami apuntando a Aniyomi. Quinto, compatibilidad declarada: se buscaron las frases de requisito de Android en las portadas del tronco y de la rama, y los valores `minSdk` y `targetSdk` en las configuraciones de compilación de AniZen y Hikaru, atribuyendo cada cifra a su archivo. Sexto, notas oficiales leídas en su página: la v1.2.1 de AniZen, con sus tres bloques de novedades y correcciones, y la cadena de notas de Mihon v0.21.0 a v0.21.3, con el aviso de retirada del respaldo `.tachibk` y de las extensiones antiguas.

No se ejecutó ninguna compilación de aplicación, ninguna instalación de APK y ninguna reproducción en dispositivo. No se verificó la firma de paquete alguno, no se inspeccionó ninguna extensión individual y no se accedió a servicio de video alguno. Cada afirmación de funcionamiento de esta pieza procede, atribuida y fechada, de la documentación pública de su proyecto.

## ⚖️ Veredicto

**Qué se puede afirmar al 31 de diciembre de 2026:** AniZen es un cliente Android de video activo, sin archivar, en su versión estable v1.2.1 del 26 de diciembre de 2026 bajo Apache-2.0, construido según su propia declaración sobre Aniyomi y Anikku, con canal preview separado y mantenimiento concentrado en una sola persona. Su cadena de ascendencia está documentada eslabón por eslabón: Mihon como tronco, Aniyomi como puente archivado en septiembre de 2026, tres forks directos en grafo, Anikku como derivación declarada dentro de la casa Komikku, y Hikaru como pariente cercano cuyo vínculo con AniZen es inferencia documentada, no declaración de su portada. El tronco Mihon anunció oficialmente en su v0.21.3 el fin del respaldo `.tachibk` tras esa versión y de las extensiones de la generación antigua de Tachiyomi en la siguiente.

**Qué queda como hipótesis razonable:** que Hikaru sea la continuación renombrada del trabajo de AniZen a través del fork de SA-San49, sostenida por cronología, rama de renombrado y coincidencia de portada del 93 sobre 107 líneas; y que AniZen rinda en un teléfono concreto conforme a lo que describe su README, hipótesis que solo una prueba en ese equipo puede cerrar. **Qué no se sabe:** el comportamiento real de ninguna versión en ningún dispositivo, la firma efectiva de los paquetes publicados, el estado de cada extensión y de cada servicio destino, el contador de estrellas de `N3trune/Ngen` al corte por agotamiento del límite de la API, y si la dirección `mihon/mihon` llegará a ser un proyecto con releases o quedará como esqueleto de abril de 2025.

Para quien decide hoy: AniZen es recomendable como prueba acotada en el perfil descrito en la sección de criterios, con canal oficial, arquitectura comprobada y respaldo previo. Para quien no cumple esas condiciones, los parientes activos de esta misma tabla ofrecen respuestas por alcance —video puro con otra licencia, híbrido de lectura y video, o tronco de lectura completo— sin necesidad de forzar al protagonista a un trabajo que no es el suyo.

## 🕳️ Huecos declarados

- **Sin prueba en dispositivo ni builds.** No se compiló ni se instaló ninguna aplicación de la cadena; toda afirmación de funcionamiento procede de la documentación pública de cada proyecto, atribuida y fechada.
- **Dirección `mihon/mihon` sin identidad cerrada.** Resuelve a un repositorio AGPL-3.0 sin releases, tags ni README en raíz y sin actividad desde abril de 2025; su propósito no se pudo establecer con los archivos consultados y no se le atribuye relación alguna con el tronco Mihon.
- **Fork `N3trune/Ngen` sin ficha completa.** Consta en el grafo como fork de AniZen con release v1.1.11 del 30 de diciembre de 2026 y licencia Apache-2.0 en raíz, pero su README estaba vacío al corte y el límite de consultas de la API impidió obtener su contador de estrellas ese día. Queda declarado, no inventado.
- **Licencia del repositorio de extensiones de AniZen.** No se localizó archivo LICENSE en la raíz de `salmanbappi/extensions-repo` ni en el repositorio de compilaciones preview; la afirmación de firma y compilación automática de paquetes procede de su README y no fue verificada paquete por paquete.
- **Resto de forks en grafo.** AniZen contaba 19 forks al corte y Aniyomi más de un centenar en su primera página de resultados; solo se fichan los que tienen release, push reciente o renombrado propio. Los demás quedan contados como señal de interés, sin evaluación individual.
- **Homónimos sin relación.** Una treintena de repositorios comparten el nombre AniZen sin árbol, parent ni declaración común; se descartaron por ausencia de vínculo documentado, no por inspección exhaustiva de cada uno.
- **Compatibilidad cruzada sin probar.** Restauración de respaldos entre eslabones, funcionamiento de una misma extensión en clientes distintos y sincronización entre AniZen e Hikaru son preguntas de dispositivo que esta revisión documental no resolvió.

## 🔁 Actualización y vigencia

Corte documental: 31 de diciembre de 2026, hora local del entorno de trabajo. Los datos de esta pieza caducan por capas: los contadores de estrellas y los push cambian a diario; las versiones estables de AniZen y de sus parientes cambian en semanas; el estado archivado de Aniyomi y la retirada de formatos anunciada por Mihon para versiones posteriores a la v0.21.3 cambian en meses. Antes de una instalación o de una recomendación concreta hay que reabrir la ficha oficial de cada proyecto, registrar versión, fecha y licencia de ese día, y sustituir el dato nuevo en la copia que se comparta, sin reutilizar las cifras de esta publicación como si fueran de hoy.

La próxima revisión de esta familia debería ocurrir cuando cambie cualquiera de estos hechos: una nueva estable mayor de AniZen tras la serie 1.2.x, la llegada de la versión de Mihon que retire el respaldo `.tachibk`, un cambio de estado en Aniyomi, Animiru, Anikku, Animetail, Tadami o Hikaru, o la aparición de licencia en los repositorios satélite de AniZen hoy sin ella. Esta publicación no promete avisos automáticos de esos cambios: la vigencia se defiende reabriendo las fuentes, que es exactamente el procedimiento con el que nació.

## ❓ Preguntas frecuentes

**1. ¿AniZen es un fork de AniYomi?**
Es una derivación declarada, no un fork en el grafo: GitHub registra su repositorio con `fork: false` y sin parent, pero su README dice literalmente que partió sobre la base de Aniyomi y Anikku y los acredita en créditos. La respuesta honesta exige las dos mitades.

**2. ¿Cuál es la diferencia práctica entre AniZen e Hikaru?**
Documentalmente son casi el mismo árbol con otro nombre y otro paquete: comparten ascendencia declarada, licencia Apache-2.0, `minSdk = 26` y 93 de 107 líneas de README tras normalizar nombres. Difieren en repositorio, historial de versiones (1.2.x frente a 0.6.x), paquete (`app.anizen` frente a `app.hikaru`) y prueba real en cada teléfono, que esta guía no hizo.

**3. ¿Por qué no se presenta a Hikaru directamente como fork de AniZen?**
Porque su portada no lo declara así: dice construirse sobre Aniyomi y Anikku. El vínculo con AniZen se infiere de hechos comprobables —el fork previo de su autor, la rama de renombrado y la coincidencia de textos—, y la guía lo presenta con esa etiqueta, no con la certeza de una declaración.

**4. ¿Sigue activo AniYomi y puedo instalarlo como cliente actual?**
Al corte del 31 de diciembre de 2026 figura archivado, congelado en la v0.18.2.1 de septiembre de 2026. El código queda como archivo histórico y sus hijos activos —Animiru, Anikku, Animetail, Tadami y, por vía declarada, AniZen e Hikaru— son los candidatos de instalación nueva, cada uno con su ficha en esta pieza.

**5. ¿Qué Android necesita AniZen?**
Su configuración de compilación pública declara `minSdk = 26` con objetivo 36 al corte, el mismo suelo que el resto de la familia expresa como Android 8.0 o superior. La instrucción de descarga del proyecto al corte pide la variante `arm64-v8a`: comprueba ambas cosas en la release exacta antes de descargar.

**6. ¿La versión v1.2.1 es estable o es una beta?**
La página de releases la marca como estable, no pre-release, publicada el 26 de diciembre de 2026. Las compilaciones preview de AniZen viven en un repositorio separado con numeración propia (r5135 al corte) y no deben confundirse con la línea estable.

**7. ¿Qué anunció Mihon sobre formatos antiguos y por qué importa al video?**
En la nota de su v0.21.3 anunció que es la última versión mayor con respaldo `.tachibk` de Tachiyomi y que la siguiente abandona las extensiones de aquella generación. Importa porque recoge la misma línea de compatibilidad que heredó Aniyomi: cada cliente de la cadena decidirá cuándo seguir ese corte y en qué formato aceptará respaldos y extensiones.

**8. ¿La dirección mihon/mihon es el Mihon de esta cadena?**
No según la evidencia del corte: esa dirección resuelve a un repositorio distinto, con licencia AGPL-3.0, sin releases ni actividad desde abril de 2025. El tronco de la cadena es el publicado por la organización `mihonapp`, activo y en la v0.21.3, y así queda fichado con la discrepancia declarada.

**9. ¿AniZen incluye contenido o garantiza que un video se reproduzca?**
No. Es un cliente: la reproducción depende de archivos propios o de servicios externos a través de extensiones y del repositorio de extensiones asociado, sin verificación individual en esta pieza. La licencia del programa no autoriza contenido alguno ni garantiza disponibilidad de origen alguno.

**10. ¿Qué debo hacer si solo encuentro diez AniZen distintos al descargar?**
Volver a la ficha: dirección exacta del repositorio, paquete `app.anizen`, canal estable o preview, arquitectura publicada y fecha de la release. Si el origen no resuelve a la ficha, la evaluación se detiene; existen homónimos sin relación en tiendas web, clientes de escritorio y copias sin actividad.

## 🔗 Enlaces

- AniZen: https://github.com/salmanbappi/AniZen
- AniZen, releases: https://github.com/salmanbappi/AniZen/releases
- AniZen, licencia: https://github.com/salmanbappi/AniZen/blob/master/LICENSE
- AniZen Preview, releases: https://github.com/salmanbappi/anizen-preview/releases
- Extensiones de AniZen: https://github.com/salmanbappi/extensions-repo
- Aniyomi: https://github.com/aniyomiorg/aniyomi
- Aniyomi, releases: https://github.com/aniyomiorg/aniyomi/releases
- Aniyomi, licencia: https://github.com/aniyomiorg/aniyomi/blob/main/LICENSE
- Página oficial de forks de Aniyomi: https://aniyomi.org/forks
- Animiru: https://github.com/animiruorg/Animiru
- Animiru, releases: https://github.com/animiruorg/Animiru/releases
- Animiru, licencia: https://github.com/animiruorg/Animiru/blob/animiru-new-main/LICENSE
- Anikku: https://github.com/komikku-app/anikku
- Anikku, releases: https://github.com/komikku-app/anikku/releases
- Anikku, licencia: https://github.com/komikku-app/anikku/blob/master/LICENSE
- Animetail: https://github.com/Animetailapp/Animetail
- Animetail, releases: https://github.com/Animetailapp/Animetail/releases
- Animetail, licencia: https://github.com/Animetailapp/Animetail/blob/master/LICENSE
- Tadami: https://github.com/andarcanum/Tadami-Aniyomi-fork
- Tadami, releases: https://github.com/andarcanum/Tadami-Aniyomi-fork/releases
- Tadami, licencia: https://github.com/andarcanum/Tadami-Aniyomi-fork/blob/main/LICENSE
- Hikaru: https://github.com/SA-San49/Hikaru
- Hikaru, releases: https://github.com/SA-San49/Hikaru/releases
- Hikaru, licencia: https://github.com/SA-San49/Hikaru/blob/main/LICENSE
- Fork de SA-San49 de AniZen: https://github.com/SA-San49/AniZen
- Fork Ngen de AniZen: https://github.com/N3trune/Ngen
- Mihon: https://github.com/mihonapp/mihon
- Mihon, releases: https://github.com/mihonapp/mihon/releases
- Mihon, licencia: https://github.com/mihonapp/mihon/blob/main/LICENSE
- Mihon Preview, releases: https://github.com/mihonapp/mihon-preview/releases
- Dirección mihon/mihon: https://github.com/mihon/mihon
- Dirección mihon/mihon, licencia: https://github.com/mihon/mihon/blob/main/LICENSE
- TachiyomiSY: https://github.com/jobobby04/TachiyomiSY
- TachiyomiSY, releases: https://github.com/jobobby04/TachiyomiSY/releases
- TachiyomiSY, licencia: https://github.com/jobobby04/TachiyomiSY/blob/master/LICENSE
- Komikku: https://github.com/komikku-app/komikku
- Komikku, releases: https://github.com/komikku-app/komikku/releases
- Komikku, licencia: https://github.com/komikku-app/komikku/blob/master/LICENSE
- ShinKu: https://github.com/Harrys-HQ/ShinKu
- ShinKu, releases: https://github.com/Harrys-HQ/ShinKu/releases
- ShinKu, licencia: https://github.com/Harrys-HQ/ShinKu/blob/main/LICENSE

😄 **Meme de la casa**

—Llegué buscando un reproductor para mi serie.
—Volviste con un diagrama de parentesco, tres licencias y una duda sobre Mihon. Bienvenido a la familia.

La Bandita informa a partir de fuentes fechadas.

Remate propio: quien sabe de qué árbol cuelga su aplicación ya ha empezado a decidir mejor que quien solo mira el icono.

**Nota del corte — 31 de diciembre de 2026:** versiones, estados, licencias y contadores se revisaron en las fuentes enlazadas en esa fecha; ningún dato certifica su vigencia posterior.

### Caso de evaluación: Video local con AniZen

Si tu caso es reproducir archivos de video que ya tienes en el teléfono, AniZen es el candidato natural de esta pieza, pero la cercanía no sustituye tu prueba. Descarga solo desde su página de releases, confirma la variante de arquitectura y el suelo `minSdk = 26`, y abre un archivo pequeño antes de mover biblioteca alguna. Anota qué códec contenía el archivo de prueba y qué controles respondieron; ese resultado describe tu escenario, no todos los archivos ni todos los teléfonos.

### Caso de evaluación: Video puro frente a lector híbrido

Si solo ves episodios y nunca abres páginas de imagen, un cliente de video puro —AniZen, Anikku, Animiru o Hikaru— recorta superficie; si alternas lectura y video a diario, Animetail o Tadami conservan ambas tareas en una sola aplicación. La pregunta no es cuál es mejor en abstracto: es qué haces cada semana. Escribe esa respuesta antes de elegir y deja fuera de la instalación todo lo que no responda a ella.

### Caso de evaluación: Elegir entre AniZen e Hikaru

Si dudas entre los dos parientes casi gemelos, compara primero lo documental: canal oficial con etiqueta y fecha, paquete instalado, cadencia de releases recientes y existencia de canal preview separado. AniZen muestra en diciembre de 2026 una estable semanal y un preview diario; Hikaru, releases numeradas en la serie 0.6.x. Después decide con una prueba pequeña en tu equipo y un respaldo restaurable. Sin esas dos comprobaciones, la elección es de portada, no de experiencia.

### Caso de evaluación: Migrar desde AniYomi archivado

Si tu instalación actual viene de Aniyomi, no la borres para «probar suerte» con un hijo. Guarda primero una copia de biblioteca y seguimiento, anota versión exacta de origen y comprueba en la ficha del destino qué formato de respaldo declara aceptar esa versión. Recuerda que el padre quedó archivado en septiembre de 2026 y que el tronco Mihon anunció para versiones posteriores el fin del respaldo `.tachibk`: la migración segura se hace con puente comprobado, no con fe en el parentesco.

### Caso de evaluación: Licencias distintas en la misma familia

Si tu interés va más allá de usar la aplicación —por ejemplo, modificarla o publicar una versión propia—, detente en la licencia de cada eslabón. Apache-2.0 en AniZen, Hikaru, Animetail y Tadami frente a GPL-3.0 en Animiru y Anikku cambian las obligaciones de redistribución aunque las pantallas se parezcan. Lee el archivo LICENSE del repositorio exacto que vayas a reutilizar y conserva los avisos de terceros de Aniyomi, Anikku, Anime4K y mpvEx tal como los acreditan las portadas.

### Caso de evaluación: Teléfono sin variante publicada

Si tu equipo no admite la variante `arm64-v8a` que el proyecto indica al corte, o queda por debajo del suelo declarado, la conclusión correcta es que ese cliente no es para ese equipo en esa versión. No instales paquetes de espejos que prometan «para tu modelo»: el origen deja de ser el proyecto y la prueba deja de decir nada sobre el canal oficial. Otros eslabones de la tabla publican sus propias variantes; la comprobación se repite por ficha.

### Caso de evaluación: Fuentes externas y repositorio de extensiones

Añadir el repositorio de extensiones de AniZen es añadir un índice, no un aval. Copia la dirección desde su README oficial, revisa qué paquete concreto vas a instalar, quién lo mantiene y a qué dominio conecta, y concede solo los permisos que la tarea exige. Si un origen pide credenciales, códigos o instalación de otro paquete sin explicación atribuible, detente: ninguna pantalla de la aplicación convierte esa petición en confiable.

### Caso de evaluación: Recomendar a otra persona

Si vas a recomendar AniZen o cualquier pariente a alguien, entrega el paquete completo de datos: dirección exacta del repositorio, versión y fecha de la release, canal (estable o preview), arquitectura, suelo de Android, licencia y resultado literal de tu prueba pequeña, con lo que quedó fuera. Sin ese sobre, la recomendación viaja como rumor y el nombre «AniZen» puede señalar tres cosas distintas en tres teléfonos.

### Lente de decisión: Evidencia frente a portada

Un README describe intenciones y funciones declaradas; una nota de release describe cambios publicados; una ficha con versiones fechadas describe un corte. Ninguno de los tres escalones equivale a una prueba en tu dispositivo. Cuando una afirmación te importe —fluidez, compatibilidad, duración de batería—, trátala como pregunta pendiente hasta ejecutarla en un escenario acotado y anotar el resultado con modelo, versión y fecha.

### Lente de decisión: Parent en grafo frente a declaración

Antes de afirmar que un proyecto «viene de» otro, busca las dos evidencias posibles: el campo parent del grafo de GitHub y la frase del README que declara la base. Si solo existe la segunda, dilo así; si solo existe parecido visual o de nombre, dilo también. La cadena de esta pieza se sostiene porque cada flecha continua lleva una de esas dos pruebas y la única flecha inferida va marcada como tal.

### Lente de decisión: Estable, preview y nightly

Estable, preview y nightly no son tres nombres de lo mismo: son tres promesas distintas de frecuencia y riesgo. La línea estable publica con nota y etiqueta depurada; el preview publica a diario para quien quiera seguir el desarrollo asumiendo cambios sin consolidar; las nightly del tronco muestran el futuro antes de su retirada de formatos. Elegir canal es elegir cuánto desorden aceptas a cambio de llegar antes.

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
