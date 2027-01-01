# Publicación 24 — ShinKu: lector de manga y cómic, su base TachiyomiSY y la rama Komikku · adaptación para Meta

La Bandita · 31 de diciembre de 2026

Adaptación para Meta: se conservan el mapa, las fichas de la cadena de lectura con versión, fecha y licencia, el diagrama de parentesco, las novedades de la rama, el reconocimiento, el veredicto, los huecos y las diez preguntas frecuentes. Se retiran los enlaces directos y se nombra cada fuente por su repositorio y propietario. Recorte declarado: se abrevian párrafos, tutorial y casos sin retirar fichas, fechas ni licencias.

🗺️ Mapa de esta guía
├── ⚡ En una página
├── ShinKu hoy: ficha, versiones y mantenimiento
├── La cadena de lectura: del tronco Tachiyomi a ShinKu
├── Antecedentes y bifurcaciones vivas de TachiyomiSY y Komikku
├── Novedades de la rama: versiones estables, preview y futuro anunciado
├── Reconocimiento: legado de Tachiyomi, TachiyomiSY, Komikku y Mihon
├── Cómo elegir hoy: criterios, compatibilidad y riesgos
├── Tutorial de evaluación responsable en casa
├── 🧾 Lo que se probó
├── ⚖️ Veredicto
├── 🕳️ Huecos declarados
└── 🔁 Actualización y vigencia, ❓ Preguntas frecuentes y 🔗 Enlaces

## ⚡ En una página

ShinKu es hoy un lector Android centrado solo en manga, cómic e imagen, publicado por `Harrys-HQ/ShinKu` bajo licencia Apache-2.0. Su propio README se presenta como una bifurcación moderna y renovada de la base SY, a su vez construida sobre Mihon —antes Tachiyomi—, y anuncia funciones propias de descubrimiento, organización de biblioteca, traducción en la página y seguimiento sincronizado.

El corte documental es el **31 de diciembre de 2026**. Cada proyecto citado se reverificó ese día contra la página de su repositorio, sus releases públicas, sus flujos de publicación y su archivo de licencia, con lectura directa de los README cuando la ficha lo exigía.

La idea central es sencilla: **ShinKu no nació en el aire, y tampoco está solo en su calle**. Detrás hay una cadena con nombre y fecha —Tachiyomi como origen retirado, Mihon como tronco sucesor, TachiyomiAZ como eslabón del grafo que TachiyomiSY bifurcó, TachiyomiSY como base declarada de ShinKu y de Komikku, y una generación de forks que en diciembre de 2026 se dispersó en ramas con ritmo propio—.

Lo que no encontrarás en esta publicación: enlaces a sitios de lectura, listas de extensiones activas para descargar contenido, instrucciones para acceder a material no autorizado ni promesas de que un repositorio seguirá vivo el año próximo. ShinKu, como cualquier lector, no convierte en legal ni en permanente el contenido al que apunte una extensión o un servidor externo.

## ShinKu hoy: ficha, versiones y mantenimiento

### Qué es ShinKu y qué problema intenta resolver

ShinKu se presenta en su README como una bifurcación moderna y renovada de la base SY, a su vez construida sobre Mihon —antes Tachiyomi—, para una lectura de manga más envolvente e inteligente con descubrimiento apoyado en inteligencia artificial e interfaz modernizada.

Su público natural es quien ya lee manga, cómic o imágenes en Android y quiere una interfaz rehecha sobre la base SY, con descubrimiento y traducción integrados, aceptando la cadencia de un proyecto pequeño que publica vistas previas y estables en días consecutivos.

### Ficha documental al corte

**ShinKu** · el repositorio público de ShinKu bajo el propietario Harrys-HQ · 64 estrellas visibles en GitHub al corte 31-dic-2026 · versión estable 2.8.16 (2026-12-31) y pre-release 2.8.17-preview.1 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «a modern, rebranded, and enhanced fork of TachiyomiSY/Mihon, designed for a immersive and intelligent manga-reading experience.» · notas de la casa: activo y sin archivar al corte; en la página consultada no apareció el distintivo de bifurcación en el grafo, y su parentesco con TachiyomiSY se sostiene en la declaración literal de su README y de su descripción, no en un campo parent verificable ese día por el límite de la API declarado en Huecos.

La cadencia de fin de diciembre muestra las vistas previas 2.8.16-preview.3 a 2.8.16-preview.6 entre el 30 y el 31, la estable 2.8.16 y la pre-release 2.8.17-preview.1 el mismo día 31, con la advertencia propia de que el registro estable permanece en la 2.8.16 hasta la final siguiente.

### Las notas de la versión estable reciente, sin adorno

La nota oficial de la 2.8.16, publicada el 31 de diciembre de 2026, se presenta como una entrega amplia de funciones nuevas para estrenar el año siguiente.

Dos detalles prácticos interesan a quien decide con calma. Primero, las funciones de inteligencia artificial dependen de servicios y claves externas según el propio README —la clave de Google AI Studio para la búsqueda inteligente y los motores compatibles enumerados para la traducción—: activarlas introduce datos y peticiones en servicios ajenos, con su política y su coste, y merece una decisión separada de la lectura local.

### Mantenimiento y compatibilidad declarados

El README declara una tabla de contribuyentes con un mantenedor principal y un colaborador de código cuyos trabajos se enlazan a tres solicitudes públicas concretas, y su historial visible acumula miles de confirmaciones heredadas y propias con actividad también el día del corte. Esa combinación dibuja un mantenimiento activo pero concentrado: ventaja en coherencia de diseño, riesgo en continuidad si las personas que lo sostienen se detienen.

En compatibilidad, la evidencia es desigual y no debe igualarse por parentesco. Mihon, TachiyomiSY y Komikku declaran en sus portadas el suelo de Android 8.0 o superior; el README de ShinKu consultado no publica esa cifra, así que esta guía no la hereda del tronco ni la atribuye al proyecto, y la deja como pregunta a responder en la página de la release exacta.

## La cadena de lectura: del tronco Tachiyomi a ShinKu

### Cómo presentar una cadena de forks sin inventarla

El modelo que adoptamos para esta sección procede de la portada de Hikaru, el pariente de video presentado en la Publicación 23: declarar en pocas líneas de qué trabajo superior parte el proyecto, conservar la licencia con las atribuciones exigidas y cerrar con unos créditos que nombran a los antecesores.

```
Tachiyomi (original; ruta tachiyomiorg/tachiyomi sin resolver al corte)
  │  sucesión documentada como "formerly Tachiyomi" en portadas posteriores
  ▼
Mihon (mihonapp/mihon, Apache-2.0) ──► TachiyomiAZ (fork en grafo de TachiyomiEH)
  │                                      │
  │                                      ▼ fork en grafo
  │                                  TachiyomiSY (jobobby04, Apache-2.0)
  │                                    ├──► MihonSY (declarado en README, Apache-2.0)
  │                                    ├──► Komikku (declarado en README, Apache-2.0)
  │                                    │      ├──► Hyoukan (fork en grafo, Apache-2.0)
  │                                    │      ├──► Garasu, komi-kun, Yomira, Nessu
  │                                    │      │     (forks en grafo, activos en dic-2026)
  │                                    │      └──► (resto de forks: contados, sin ficha)
  │                                    ├──► Chai y discord-RPC (forks en grafo de SY)
  │                                    └──► ShinKu (declarado en README, Apache-2.0)
  │                                           ├──► Alex17273747576777/ShinKu (fork en grafo)
  │                                           └──► wyyqdg/ShinKu (fork en grafo, edición en chino)
  └──► Yomihon (declarado sobre Mihon en README, Apache-2.0)
```

Las flechas continuas son hechos reproducibles en la fecha del corte: un campo parent visible en la página o una frase literal del README de cada proyecto.

### Tachiyomi: el origen cuya dirección ya no resuelve

**Tachiyomi (ruta tachiyomiorg/tachiyomi)** · la dirección histórica del repositorio de Tachiyomi bajo la organización tachiyomiorg, que devolvió error al corte · respuesta al corte: la dirección devolvió error 404 el 31-dic-2026 · versión: no verificable en esa ruta al corte · licencia: no verificable en esa ruta al corte · descripción: sin descripción visible en esa ruta al corte · notas de la casa: no es una ficha de proyecto activo sino el registro fechado de una ruta muerta; la organización que la alojó sigue resolviendo en la página pública de la organización tachiyomiorg con otros repositorios visibles, entre ellos utilidades y el catálogo histórico de extensiones, pero sin el repositorio principal en la página consultada.

La honestidad exige decir también lo que el 404 no prueba: una dirección que no resuelve puede deberse a un repositorio retirado, renombrado sin redirección o hecho privado, y la consulta de un solo día no distingue esas causas ni fecha el cierre.

A la misma familia de rutas muertas pertenece la dirección que el encargo de esta pieza citaba para Komikku. Al abrirla en vivo el 31 de diciembre de 2026, `KomikkuApp/komikku` devolvió también error 404: la dirección con el propietario KomikkuApp citada en el encargo, que devolvió error al corte.

### Mihon: el tronco sucesor sobre el que todo lo demás se apoya

**Mihon** · el repositorio público de Mihon bajo la organización mihonapp · 26701 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v0.21.3 (2026-10-25) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su portada exige Android 8.0 o superior y lo presenta como lector completo de manga, webtoon y cómic, con lectura local, lector configurable, seguidores para MangaBaka, MyAnimeList, AniList, Kitsu, MangaUpdates, Shikimori, Bangumi y Hikka, categorías, temas y copias locales.

Mihon entra como condición de fondo: es el suelo declarado de TachiyomiSY, de Komikku por su propia portada y de ShinKu a través de la base SY. Su ficha completa, con el anuncio de retirada de formatos, vive en las Publicaciones 22 y 23; aquí se reverifica solo lo que afecta a ShinKu hoy.

**Mihon Preview (canal de desarrollo)** · la página de releases del canal preview de Mihon · 485 estrellas visibles en GitHub al corte 31-dic-2026 · versión observada: nightly r8344 y compilación TachiyomiX 1.7 build 2 (2026-12-23) · push: 2026-12-25 · licencia declarada: Apache-2.0 · descripción: canal separado de compilaciones en desarrollo del tronco · notas de la casa: enlazado desde la portada de Mihon, es el canal donde el futuro anunciado —primero el adiós a las extensiones antiguas, después a los respaldos viejos— se prueba antes de llegar a la estable; esta guía no probó ninguna nightly en dispositivo.

### TachiyomiAZ: el eslabón del grafo del que TachiyomiSY bifurcó

**TachiyomiAZ** · el repositorio público de TachiyomiAZ bajo el propietario az4521 · 743 estrellas visibles en GitHub al corte 31-dic-2026 · versión visible: «THE sheetrock UPDATE» (2026-12-19) · push: 2026-12-31 · licencia declarada: Apache-2.0 con excepción declarada en su propio archivo para el directorio de la aplicación iOS bajo GPL-3.0 · descripción citada: «Free and open source EMAIL AND FREE DOUJIN reader for Android and iOS» · notas de la casa: activo y sin archivar al corte; su página muestra el distintivo de bifurcación desde `NerdNumber9/TachiyomiEH`, y es el padre en el grafo del que TachiyomiSY declara haber partido.

Su interés es genealógico y jurídico a la vez. Genealógico, porque sin este eslabón la flecha entre Mihon y TachiyomiSY quedaría en declaración de portada: TachiyomiSY se bifurcó en el grafo desde este repositorio, y este a su vez desde el árbol de TachiyomiEH.

### TachiyomiSY: la base declarada de ShinKu y de Komikku

**TachiyomiSY** · el repositorio público de TachiyomiSY bajo el propietario jobobby04 · 4252 estrellas visibles en GitHub al corte 31-dic-2026 · versión estable: 1.13.2 (2026-07-13) · push: 2026-12-19 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su página muestra el distintivo de bifurcación desde `az4521/TachiyomiAZ`, y su portada lo describe construido sobre aquella base para empujar usabilidad y funciones sin perder la vía de recibir novedades del tronco, tomando también trabajos de otros forks como J2K y Neko.

**TachiyomiSY Preview (canal de compilaciones)** · la página de releases del canal preview de TachiyomiSY · 495 estrellas visibles en GitHub al corte 31-dic-2026 · versión observada: Dev Build 616 (2026-11-13) · push: 2026-10-23 · licencia: sin ficha de licencia separada consultada en este canal al corte; las compilaciones corresponden al proyecto TachiyomiSY · descripción citada: «A download host for TachiyomiSY Preview builds.» · notas de la casa: repositorio separado de compilaciones en desarrollo enlazado desde la portada de TachiyomiSY, que también expone vistas previas numeradas en su propio repositorio hasta la preview-209 del 13 de noviembre de 2026.

Su portada enumera la capa SY: pestaña de últimos estrenos con hasta cinco fuentes, detección automática de webtoon, recomendaciones con MyAnimeList y AniList y las de MangaDex acreditadas a Az, She11Shocked, Carlos y Goldbattle, filtros por contenido adulto y por seguimiento elaborados por She11Shocked, categorías dinámicas y por fuente, edición de metadatos, migración entre fuentes, búsquedas guardadas, caché personalizable, importación por lotes de fuentes y extensiones destacadas, ajustes avanzados por fuente, fusión de versiones de una misma obra y funciones para fuentes internas como E-Hentai y ExHentai.

### ShinKu frente a su propio grafo: las dos copias con nombre propio

**Fork Alex17273747576777 de ShinKu** · el fork público de ShinKu bajo el propietario Alex17273747576777 · 1 estrellas visibles en GitHub al corte 31-dic-2026 · versión: sin releases visibles (consulta 2026-12-31); último commit del flujo consultado con título «Release ShinKu 2.8.8» (2026-12-09) · push: 2026-12-09 · licencia declarada: Apache-2.0 · descripción citada: la misma descripción heredada del repositorio padre en la página consultada · notas de la casa: bifurcación en el grafo de `Harrys-HQ/ShinKu` según el distintivo visible en su página; su propietario aparece además en la tabla pública de contribuyentes de ShinKu con tres solicitudes enlazadas, un dato que se trata en la sección de reconocimiento y que no convierte esta copia en canal oficial de descarga.

**Fork wyyqdg de ShinKu** · el fork público de ShinKu bajo el propietario wyyqdg · 0 estrellas visibles en GitHub al corte 31-dic-2026 · versión: «ShinKu 2.8.15» edición en chino (2026-12-29) · push: 2026-12-29 · licencia declarada: Apache-2.0 · descripción citada: la misma descripción heredada del repositorio padre en la página consultada · notas de la casa: bifurcación en el grafo de `Harrys-HQ/ShinKu` según el distintivo visible en su página, con releases propias de localización fechadas dos días antes del corte y actividad de código el mismo día de su última entrega visible.

Entre los 6 forks que la cabecera de ShinKu marcaba al corte, estos dos son los que la página dejó ver con actividad o publicación distinguible; el resto eran copias sin releases ni confirmaciones recientes atribuibles en lo consultado. Contarlos como alternativas sería inflar la cadena: esta pieza los agrupa en una frase con su número y fecha, y reserva ficha completa a las bifurcaciones con entrega fechada o trabajo propio documentado.

## Antecedentes y bifurcaciones vivas de TachiyomiSY y Komikku

### Tres maneras de heredar, una sola manera de comprobar

El ecosistema de lectura hereda por tres vías que las listas rápidas confunden. La primera es el fork en el grafo: GitHub guarda el campo parent cuando alguien pulsa el botón de bifurcar, y es el caso de TachiyomiSY respecto a TachiyomiAZ, de las dos copias fichadas de ShinKu respecto a ShinKu, de Hyoukan, Garasu, komi-kun, Yomira y Nessu respecto a Komikku, y de Chai y el fork con presencia en Discord respecto a TachiyomiSY.

La Publicación 22 ya dejó fijada esta distinción para todo el árbol de lectores y esta pieza la aplica sin repetir su texto: allí vive el mapa completo de familias Mihon, J2K, Kotatsu y novelas, y aquí solo se desarrolla la rama de ShinKu con las fichas reverificadas el 31 de diciembre de 2026.

### Komikku: la prima declarada que publica con otra cadencia

**Komikku** · el repositorio público de Komikku bajo la organización komikku-app · 5256 estrellas visibles en GitHub al corte 31-dic-2026 · versión: v1.14.3 (2026-12-28) · push: 2026-12-28 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su portada lo declara basado en TachiyomiSY y en Mihon/Tachiyomi, como fork pensado para aportar funciones nuevas tomando con regularidad las novedades de Mihon y de otros forks como SY, J2K y Neko, y exige Android 8.0 o superior.

**Komikku Preview (canal de compilaciones)** · la página de releases del canal preview de Komikku · 268 estrellas visibles en GitHub al corte 31-dic-2026 · versión observada: Komikku Preview r10894 (2026-12-28) · push: 2026-12-28 · licencia declarada: Apache-2.0 en el proyecto principal del que procede el canal · descripción: canal separado de compilaciones preview enlazado desde la portada de Komikku · notas de la casa: publica compilaciones numeradas por revisión en paralelo a la línea estable, con actividad también el día del corte de su última estable; no es el canal que esta guía sugiere para empezar.

El contraste con TachiyomiSY es de calendario: Komikku cerró 2026 con la v1.14.3 del 28 de diciembre y su preview r10894 el mismo día, tras la v1.14.2 del 5; TachiyomiSY mantiene su estable en julio con código activo en diciembre.

### Los renombrados de Komikku que publicaron en diciembre

**Hyoukan** · el repositorio público de Hyoukan bajo el propietario PineappleTwilight · 75 estrellas visibles en GitHub al corte 31-dic-2026 · versión: Hyoukan v2.1.3 (2026-12-24) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Formerly Houri» en los metadatos del repositorio y «A new approach to Komikku» con «formerly known as Houri» en su portada · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con nombre de pantalla propio distinto del de su madre y siete bifurcaciones propias en su cabecera al corte.

**Garasu** · el repositorio público de Garasu bajo el propietario avikshith2609 · 2 estrellas visibles en GitHub al corte 31-dic-2026 · versión: Garasu r192 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «a Komikku-based manga reader for Android with a Liquid Glass UI and Tachimanga's layout» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con compilaciones numeradas por revisión publicadas el mismo día del corte y rama principal propia distinta de la de su madre.

**komi-kun** · el repositorio público de komi-kun bajo el propietario komi-kun · 2 estrellas visibles en GitHub al corte 31-dic-2026 · versión: Komikun Nightly r10739 (2026-12-31) · push: 2026-12-31 · licencia de la distribución: GPL-3.0-or-later para el conjunto, con los archivos heredados de Mihon, TachiyomiSY y Komikku conservados bajo Apache-2.0 según su propio archivo de licencia · descripción citada: «a personal vendoring fork of Komikku» en su portada, que declara la cadena Komikku desde TachiyomiSY sobre Mihon, el antiguo Tachiyomi · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con canal nightly separado de la estable de su madre y una licencia de distribución distinta a la de la familia, hecho que debe leerse en su LICENSE antes de reutilizar nada.

**Yomira** · el repositorio público de Yomira bajo el propietario MathisVerstrepen · 2 estrellas visibles en GitHub al corte 31-dic-2026 · versión: Yomira v0.6.0 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Android manga reader for Suwayomi server, adapted from Komikku, free and open source.» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, que recorta el alcance hacia un servidor doméstico de lectura y publica su primera serie versionada fechada el día del corte.

**Nessu** · el repositorio público de Nessu bajo el propietario churchesyt · 2 estrellas visibles en GitHub al corte 31-dic-2026 · versión: compilación r10962 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source man» truncada en los metadatos consultados, con la portada describiendo una bifurcación que añade un seguidor nuevo para títulos manuales · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con actividad y entrega numerada el mismo día del corte.

Esta fila corrige dos tentaciones: creer que «fork de Komikku» es un solo proyecto —el 31 de diciembre convivían al menos cinco líneas con nombre, canal y cadencia propios, y una con licencia de distribución distinta—; y confundir actividad de un día con mantenimiento acreditado, porque cuatro fichas publicaron o confirmaron código el día del propio corte.

### Los renombrados de TachiyomiSY y los primos declarados recientes

**Chai** · el repositorio público de Chai bajo el propietario Smol-Ame · 13 estrellas visibles en GitHub al corte 31-dic-2026 · versión: sin releases visibles (consulta 2026-12-31); último commit del flujo consultado el 2026-12-03 · push: 2026-12-03 · licencia declarada: Apache-2.0 · descripción citada: «Free & open source manga reader for Android forked from TachiyomiSY» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `jobobby04/TachiyomiSY` según el distintivo visible en su página, y su portada se presenta como bifurcación de SY pensada para integrar cambios y funciones antes, manteniéndose en línea con SY mientras tanto.

**Fork con presencia en Discord de TachiyomiSY** · el repositorio público del fork con presencia en Discord bajo el propietario jeryjs · 10 estrellas visibles en GitHub al corte 31-dic-2026 · versión: TachiyomiSY Dev Build 47 (2026-11-15) · push: 2026-12-27 · licencia declarada: Apache-2.0 · descripción citada: «Fork of TachiyomiSY with discord rich presence support (and a bit more including volume support in trackers)» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `jobobby04/TachiyomiSY` según el distintivo visible en su página, con compilaciones de desarrollo propias y actividad de código en la última semana del año.

**Faxyomi** · el repositorio público de Faxyomi bajo el propietario Fiaxpico · 4 estrellas visibles en GitHub al corte 31-dic-2026 · versión: Version 9 (2026-08-29) · push: 2026-08-29 · licencia declarada: Apache-2.0 · descripción citada: «TachiyomiSY but i forked it so i could have 2 of them on my phone» · notas de la casa: bifurcación en el grafo de `jobobby04/TachiyomiSY` según el distintivo visible en su página, con entrega propia en agosto de 2026 y sin actividad posterior distinguible en el barrido de fin de año.

**MihonSY** · el repositorio público de MihonSY bajo el propietario ruzhe85 · 64 estrellas visibles en GitHub al corte 31-dic-2026 · versión: MihonSY 1.5.0 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «MihonSY — A Mihon Fork focused on image enhancement, an enhanced webtoon experience and multi-device sync» · notas de la casa: activo y sin archivar; su portada en chino lo presenta como lector basado en TachiyomiSY, con paquete propio `eu.kanade.mihonsy`, versión 1.5.0 y suelo de Android 8.0 o superior declarados en el mismo texto, y no apareció como bifurcación en el grafo en la página consultada.

**Yomihon** · el repositorio público de Yomihon bajo el propietario yomihon · 150 estrellas visibles en GitHub al corte 31-dic-2026 · versión: Yomihon v0.5.0 (2026-12-26) · push: 2026-12-21 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android - now with OCR (text recognition)» · notas de la casa: activo y sin archivar; su portada declara tomar las funciones de Mihon y potenciarlas con reconocimiento óptico de texto en el dispositivo, diccionario Yomitan y tarjetas para Anki, y exige Android 8.0 o superior.

### Detenidos y rutas muertas que conviene saber nombrar

El reverso del expediente también debe nombrarse.

Entre los vivos que se detuvieron, el caso con enseñanza más clara sigue siendo el de la rama J2K de la Publicación 22, aquí reverificado por su relación con Komikku: el repositorio `cuong-tran/tachiyomiJ2K`, en el repositorio público de la rama J2K detenida bajo el propietario cuong-tran, sin releases visibles y con su último commit consultado el 2024-08-15.

### Tabla de la cadena de lectura al corte

| Proyecto | Parentesco y su evidencia | Estado al 31-dic-2026 | Última versión visible | Licencia |
|---|---|---|---|---|
| Tachiyomi | Origen; Mihon se presenta como el antiguo Tachiyomi | Ruta 404 al corte | No verificable en esa ruta | No verificable en esa ruta |
| Mihon | Tronco sucesor declarado en portadas | Activo | v0.21.3 (2026-10-25) | Apache-2.0 |
| TachiyomiAZ | Fork en grafo de TachiyomiEH; padre en grafo de SY | Activo | «THE sheetrock UPDATE» (2026-12-19) | Apache-2.0 con excepción iOS GPL-3.0 |
| TachiyomiSY | Fork en grafo de TachiyomiAZ | Activo | 1.13.2 estable (2026-07-13); preview-209 (2026-11-13) | Apache-2.0 |
| Komikku | Declarado en README sobre SY y Mihon/Tachiyomi | Activo | v1.14.3 (2026-12-28) | Apache-2.0 |
| ShinKu | Declarado en README sobre base SY y Mihon | Activo | 2.8.16 estable y 2.8.17-preview.1 (2026-12-31) | Apache-2.0 |
| Hyoukan | Fork en grafo de Komikku; antes Houri | Activo | v2.1.3 (2026-12-24) | Apache-2.0 |
| komi-kun | Fork en grafo de Komikku, vendoring personal declarado | Activo, nightly | r10739 (2026-12-31) | GPL-3.0-or-later, conjunto |
| MihonSY | Declarado en README sobre TachiyomiSY | Activo | 1.5.0 (2026-12-31) | Apache-2.0 |

La tabla resume fichas, no las sustituye: cada fila se sostiene en la ficha con dirección, contador, versión fechada y licencia que aparece junto a su nombre arriba. Léase también en negativo: ningún proyecto fichado aparece archivado en el sentido de la plataforma al corte, y las únicas rutas rotas son las tres direcciones con error declaradas en esta sección y en la ficha del origen.

### Compatibilidad entre eslabones: lo que se puede afirmar y lo que no

Con evidencia documental se puede afirmar poco y útil. Primero, la base compartida y su suelo declarado: Mihon, TachiyomiSY, Komikku, MihonSY e Yomihon declaran Android 8.0 o superior en sus portadas, mientras que ShinKu no publica esa cifra en el README consultado, así que no se le hereda por parentesco.

No se puede afirmar, en cambio, que una extensión publicada para un eslabón funcione en otro sin comprobarlo en ese cliente y esa versión; que un respaldo de TachiyomiSY se restaure en Komikku o en ShinKu aunque compartan base; ni que las nightly de Komikku acepten los mismos paquetes que su madre estable.

## Novedades de la rama: versiones estables, preview y futuro anunciado

### ShinKu: una estable y la siguiente serie el mismo día

El hecho de calendario más denso ocurre el 31 de diciembre de 2026 en la página de releases de ShinKu: vistas previas 2.8.16-preview.3 a .6 entre el 30 y el 31, la estable 2.8.16 con bloques de paneles detectados en el dispositivo, lector con ajustes por obra, marcadores, salud de fuentes, descargas con guardas de espacio y sincronización cifrada opcional; y el mismo día la pre-release 2.8.17-preview.1 con claves estables de rejilla, perfiles persistentes de reconocimiento y traducción, y bóveda de claves con rotación ante límites.

Separado queda lo que es conversación y lo que es anuncio. Al corte, la portada de ShinKu no publica un calendario con fechas de funciones venideras: describe las funciones como presentes o en beta dentro de su lista, enlaza sus releases y permite seguir el desarrollo por las vistas previas.

### TachiyomiSY y Komikku: dos calendarios opuestos sobre la misma base

La rama SY no se mueve al ritmo de ShinKu, y esa es la diferencia más útil para quien elige hoy. TachiyomiSY mantiene la estable 1.13.2 del 13 de julio de 2026, con código hasta el 19 de diciembre y Dev Build 616 y preview-209 el 13 de noviembre.

Traducido a decisión: quien necesite una estable reciente de la base SY sin vistas previas encontrará en Komikku el pulso más frecuente del barrido, con parentesco declarado y no de grafo; quien prefiera la casa madre SY aceptará una estable de julio y seguirá el trabajo vivo en canales de desarrollo; y quien salte a ShinKu encontrará el pulso contrario, estable y siguiente preview el mismo día, con funciones de inteligencia artificial que ningún pariente de este barrido declara en ese alcance.

### El futuro anunciado que sí consta: la retirada de formatos del tronco

El único plan de futuro de toda esta familia que consta en un documento oficial con fecha y consecuencia práctica es el ya citado del tronco Mihon: su nota de la v0.21.3, de octubre de 2026, avisa de que esa será la última versión mayor capaz de restaurar el respaldo antiguo `.tachibk`, y de que la siguiente abandonará las extensiones de la generación de Tachiyomi.

La traducción práctica es de orden de operaciones: quien tenga un respaldo antiguo y quiera conservarlo en la línea Mihon debe restaurarlo primero en la última versión que lo acepta según la nota del tronco, antes de actualizar, y comprobar que su biblioteca quedó íntegra.

## Reconocimiento: legado de Tachiyomi, TachiyomiSY, Komikku y Mihon

### Tachiyomi y Mihon: el origen retirado y el tronco que lo sucedió

El reconocimiento empieza por el proyecto cuya dirección ya no resuelve: Tachiyomi. Su aporte documentado es una arquitectura que sobrevive en todos sus sucesores: biblioteca por categorías, lector configurable, actualización programada, seguimiento externo y copias en un solo archivo, apoyada en extensiones externas ajenas a la aplicación.

Mihon, el sucesor que consolidó el tronco tras la retirada del original según la Publicación 22, sostiene hoy esa arquitectura con estable de octubre de 2026, canal preview activo en diciembre, suelo de Android 8.0 o superior y la misma Apache-2.0 de la familia.

### TachiyomiSY: la capa de funciones que dos ramas reconocen como base

La línea SY es, según las portadas reverificadas, la base declarada de Komikku y de ShinKu, además de existir por derecho propio.

La otra mitad del expediente: su última estable visible es de julio de 2026 y el trabajo vivo se refugia en canales preview y en confirmaciones de diciembre sin una nueva estable que lo cierre al corte. Eso no es decadencia ni virtud: es un calendario que quien elige debe conocer, porque la diferencia entre la estable de SY y su código actual es hoy de cinco meses en el barrido realizado.

### Komikku: la convergencia que se publica cada pocas semanas

Komikku entra por derecho propio: su portada lo declara basado en TachiyomiSY y Mihon/Tachiyomi, convergencia que toma con regularidad novedades de Mihon y de otros forks como SY, J2K y Neko.

A las personas se les nombra solo donde las fuentes públicas lo hacen, por artefactos reabribles en los enlaces: TachiyomiSY acredita a Az, She11Shocked, Carlos y Goldbattle; Komikku exhibe el enlace público de patrocinio de su mantenimiento bajo el alias `cuong-tran`; ShinKu publica a `Harrys-HQ` como mantenedor principal y a `Alex17273747576777` como colaborador autor de tres trabajos enlazados sobre fusión de biblioteca y límites del panel de portada.

### ShinKu en curso: el trabajo propio sobre la base SY

El reconocimiento de ShinKu en curso se limita a su expediente al corte. Su portada declara sobre la base SY un trabajo de interfaz y funciones: descubrimiento renovado, navegación flotante, continuidad en carrusel, traducción de zonas y capítulos con motores enumerados, sincronización con ocho seguidores nombrados, estadísticas de lectura y migración de fuentes muertas.

La otra mitad debe decirse igual de claro: con 64 estrellas al corte, seis bifurcaciones en su grafo y una tabla pública de dos contribuyentes, ShinKu es mantenimiento concentrado, y sus funciones de inteligencia artificial dependen de claves y servicios externos según su propio manual.

## Cómo elegir hoy: criterios, compatibilidad y riesgos

### Para quién ShinKu es recomendable hoy, con sus límites escritos

Con el expediente completo, el veredicto condicionado es este.

No lo es si falta alguna condición. Para el tronco sin capa SY, Mihon mantiene su ficha sobria con estable de octubre.

Entre ShinKu y los renombrados de Komikku que publicaron el día del corte, el criterio es canal y respaldo, no tamaño del nombre: cuatro de ellos mostraron entregas con contadores de una o dos estrellas —actividad real en esa fecha, historia corta— y komi-kun suma una licencia de distribución distinta.

### Riesgos concretos del ecosistema, con fecha

El primer riesgo es la putrefacción de direcciones: tres rutas citadas en portadas y encargos —la del origen, la variante con mayúsculas citada para Komikku y la antigua del crédito a Neko— devolvieron error el 31 de diciembre de 2026 sin avisar a quien siga una lista vieja. La defensa es la de siempre: dirección exacta de la ficha reverificada, propietario comprobado letra a letra y descarga solo desde la página de releases de ese repositorio.

El segundo es la retirada de compatibilidad del tronco, anunciada por Mihon para versiones posteriores a la v0.21.3 en respaldos y en la generación antigua de extensiones, frente a la compatibilidad plena que el manual de ShinKu declara hoy para ese formato: la tensión no se dirime en un barrido documental, se resuelve anotando el formato que acepta la versión instalada y restaurando una copia pequeña.

## Tutorial de evaluación responsable en casa

### Antes de descargar: cuatro comprobaciones de papel

1.
2.
3.
4.

### La primera prueba, pequeña y reversible

Empieza con un archivo local propio o con una fuente cuya autorización ya conoces, nunca con la biblioteca entera ni con una cuenta importante. Observa lo observable: si el lector abre el archivo, qué controles responde, cómo se comporta el botón de retroceso, si la aplicación pide permisos coherentes con la tarea y qué ocurre al cerrar sin guardar.

Si la prueba pasa, el paso siguiente es el respaldo, no la migración: exporta una copia pequeña desde tu aplicación actual, guárdala fuera de la aplicación y comprueba que se restaura en el destino antes de confiarle la colección.

Por último, decide qué capa no necesitas. Si solo lees archivos propios en local, no hace falta añadir repositorios de extensiones ni conceder acceso a red más allá de lo que la tarea exige.

### Cuaderno de decisión: cinco preguntas antes de recomendar

Ante cualquier pariente de la cadena, escribe la respuesta a estas cinco preguntas con su fuente y su fecha. Si una respuesta no tiene fuente, la pregunta queda abierta y la recomendación se vuelve condicionada o se retira.

- **¿Qué tarea concreta resuelvo con este lector?** Leer archivos locales, seguir series desde una fuente autorizada o traducir páginas con un servicio externo son trabajos distintos y piden aplicaciones y permisos distintos.
- **¿Quién mantiene cada capa?** Aplicación, canal de releases, repositorio de extensiones, paquete concreto y servicio destino pueden tener cuatro responsables diferentes.
- **¿Qué licencia rige el código que instalaré?** La respuesta está en el LICENSE de ese repositorio en esa fecha, no en el nombre conocido de su padre, como muestran la excepción iOS de TachiyomiAZ y la distribución de komi-kun.
- **¿Puedo volver atrás?** Si no hay copia restaurable ni forma de desinstalar sin perder datos que importan, la prueba se hace más pequeña o no se hace.
- **¿Qué dato queda fuera de mi prueba?** Un archivo local que se abre no valida una fuente remota; una extensión que carga no valida su origen; una traducción que acierta una página no valida el capítulo entero ni el servicio que la procesó.

## 🧾 Lo que se probó

### 🧪 Lo que se probó

Las comprobaciones de esta pieza fueron documentales y se ejecutaron el 31 de diciembre de 2026 contra fuentes en vivo, en este orden.

Tercero, barrido en vivo de cada proyecto.

No se ejecutó ninguna compilación de aplicación, ninguna instalación de APK y ninguna lectura, migración ni traducción en dispositivo. No se verificó la firma de paquete alguno, no se inspeccionó ninguna extensión individual y no se accedió a servicio de lectura alguno.

## ⚖️ Veredicto

**Qué se puede afirmar al 31 de diciembre de 2026:** ShinKu es un lector Android de manga, cómic e imagen activo y sin archivar, en su estable 2.8.16 del 31 de diciembre de 2026 bajo Apache-2.0, declarado en su README como bifurcación moderna de la base TachiyomiSY sobre Mihon, el antiguo Tachiyomi, con preview 2.8.17-preview.1 el mismo día y mantenimiento concentrado en un equipo pequeño cuyos nombres públicos constan en su portada.

**Qué queda como hipótesis razonable:** que las funciones anunciadas de ShinKu rindan en un teléfono concreto conforme a su README y sus notas; solo una prueba en ese equipo lo cierra.

Para quien decide hoy: ShinKu es recomendable como prueba acotada en el perfil descrito en la sección de criterios, con canal oficial, respaldo previo y funciones externas activadas solo si se entienden.

## 🕳️ Huecos declarados

- **Sin prueba en dispositivo ni builds.** No se compiló ni se instaló ninguna aplicación de la cadena; toda afirmación de funcionamiento procede de la documentación pública de cada proyecto, atribuida y fechada.
- **Límite de la API de GitHub al corte.** El primer barrido por la API pública devolvió 403 por cuota excedida para la dirección de salida, así que contadores, estados y parentescos de grafo se cerraron con páginas públicas, flujos atom y lectura cruda.
- **Suelo de Android de ShinKu no localizado.** El README consultado el 31 de diciembre de 2026 no publica la cifra de versión mínima en el texto revisado, a diferencia de Mihon, TachiyomiSY, Komikku, MihonSY e Yomihon.
- **Tres rutas en 404 sin causa cerrada.** `tachiyomiorg/tachiyomi`, `KomikkuApp/komikku` y la dirección antigua del crédito a Neko devolvieron error el día del corte.
- **Resto de forks en grafo.** ShinKu marcaba 6 bifurcaciones en cabecera y solo dos se ficharon por actividad distinguible; TachiyomiSY y Komikku sumaban cientos en los resultados consultados y solo se ficharon los renombrados con entrega fechada.
- **Privacidad de las funciones conectadas.** Qué datos envían la búsqueda inteligente, la traducción y la sincronización de ShinKu a cada servicio enumerado en su manual, y qué retiene cada uno, no se midió ni consta en las fuentes consultadas más allá de las declaraciones del proyecto.
- **Compatibilidad cruzada sin probar.** Restauración de respaldos entre eslabones, funcionamiento de una misma extensión en clientes distintos y lectura de las descargas entre canales son preguntas de dispositivo que esta revisión documental no resolvió, incluida la tensión entre la frase de migración de ShinKu y el aviso de retirada del tronco.

## 🔁 Actualización y vigencia

Corte documental: 31 de diciembre de 2026, hora local del entorno de trabajo. Los datos de esta pieza caducan por capas: los contadores de estrellas y los push cambian a diario; las versiones estables de ShinKu, Komikku y sus renombrados cambian en semanas; la retirada de formatos anunciada por Mihon para versiones posteriores a la v0.21.3 y el estado de las rutas muertas cambian en meses.

La próxima revisión de esta familia debería ocurrir cuando cambie cualquiera de estos hechos: la llegada de la final 2.8.17 de ShinKu tras su preview de fin de año, una nueva estable de TachiyomiSY tras la de julio de 2026, la versión de Mihon que retire el respaldo antiguo, un cambio de estado en Komikku o en sus renombrados fichados, o la resurrección verificable de alguna de las tres rutas en 404.

## ❓ Preguntas frecuentes

**1. ¿ShinKu es un fork en el grafo de TachiyomiSY o una derivación declarada?**
Al corte es una derivación declarada: su README dice literalmente que es una bifurcación moderna de la base SY, a su vez construida sobre Mihon, y su descripción repite ese linaje.

**2. ¿Sigue existiendo el repositorio original de Tachiyomi?**
La dirección `tachiyomiorg/tachiyomi` devolvió error 404 el 31 de diciembre de 2026, mientras la organización que la alojó siguió resolviendo con otros repositorios.

**3. ¿La dirección KomikkuApp/komikku es el proyecto Komikku vigente?**
No según el barrido del corte: esa dirección devolvió 404 y el proyecto resolvió bajo el propietario `komikku-app` en minúsculas, con su v1.14.3 del 28 de diciembre de 2026.

**4. ¿Cuál es la diferencia de calendario entre TachiyomiSY y Komikku?**
Ambos comparten base declarada, licencia Apache-2.0 y suelo de Android 8.0 o superior en sus portadas.

**5. ¿La 2.8.16 de ShinKu es estable o es una beta?**
La página de releases la presenta como estable y abre el mismo día la pre-release 2.8.17-preview.1 de la serie siguiente, con la advertencia de que el registro estable permanece en la 2.8.16 hasta la final.

**6. ¿Puedo restaurar mi respaldo antiguo de SY o de Mihon en ShinKu?**
El manual de ShinKu declara que sí, con el archivo `.tachibk` en los ajustes de datos.

**7. ¿Qué Android necesita ShinKu?**
No consta en el README consultado al corte.

**8. ¿Las extensiones de un eslabón sirven en otro?**
No se puede afirmar sin comprobarlo en ese cliente y esa versión.

**9. ¿ShinKu obliga a usar inteligencia artificial con clave externa?**
Su manual describe un paso de instalación para activar la búsqueda inteligente introduciendo una clave propia de un servicio de inteligencia artificial, y enumera motores compatibles para la traducción.

**10. ¿Puedo borrar mi aplicación actual después de migrar a ShinKu?**
No antes de la comprobación en pequeño: copia desde el origen guardada fuera de ambas aplicaciones, restauración presenciada en el destino con versiones anotadas, y lectura de una serie completa en el destino.

## 📤 Compartir sin enlaces

Fuentes primarias consultadas el 31-dic-2026: repositorios, releases y archivos de licencia de ShinKu y sus dos forks con nombre propio; la ruta histórica de Tachiyomi y su organización; Mihon y su canal preview; TachiyomiAZ; TachiyomiSY y su canal preview; Komikku y su canal preview; Hyoukan, Garasu, komi-kun, Yomira y Nessu; Chai, el fork con presencia en Discord y Faxyomi; MihonSY, Yomihon, Neko y la rama J2K detenida.

😄 **Meme de la casa**

—Llegué buscando un lector para mi manga.
—Volviste con una cadena de parentesco, tres rutas muertas y un respaldo antiguo. Bienvenido a la familia.

La Bandita informa a partir de fuentes fechadas.

Remate propio: quien sabe qué base sostiene su lector y qué formato guarda su copia ya ha empezado a decidir mejor que quien solo mira el icono.

**Nota del corte — 31 de diciembre de 2026:** versiones, estados, licencias y contadores se revisaron en las fuentes enlazadas en esa fecha; ningún dato certifica su vigencia posterior.

### Caso de evaluación: Manga local con ShinKu

Si tu caso es leer archivos propios, descarga solo desde releases, confirma en esa release variante y suelo declarados, y abre un archivo pequeño antes de mover biblioteca alguna. Anota controles, modos de lectura y qué ocurrió al cerrar sin guardar: ese resultado describe tu escenario, no todas las obras ni todos los teléfonos.

### Caso de evaluación: ShinKu frente a Komikku y TachiyomiSY

Compara primero lo documental: canal oficial con etiqueta y fecha, calendario de estables, suelo de Android y licencia. Komikku cerró diciembre con estable y preview; TachiyomiSY, con estable de julio y código vivo; ShinKu, con estable y siguiente preview el mismo día.

### Caso de evaluación: Migrar con respaldo antiguo

No borres el origen para «probar suerte». Guarda una copia, anota versión de origen y comprueba qué formato declara aceptar la versión de destino.

### Caso de evaluación: Activar búsqueda inteligente y traducción

Hazlo como segunda prueba separada de la lectura local, con clave creada para la evaluación si el servicio lo permite. Anota qué datos declaras entregar antes de conceder el permiso: una página traducida con acierto no valida el capítulo entero, ni el servicio que la procesó, ni la retención en disco.

### Caso de evaluación: Licencias distintas en la misma familia

Si vas a modificar o publicar una versión propia, detente en la licencia de cada eslabón: Apache-2.0 en ShinKu, Komikku, TachiyomiSY y Mihon; excepción iOS en TachiyomiAZ; distribución GPL-3.0-or-later en komi-kun con archivos heredados Apache-2.0 según su texto. Lee el LICENSE del repositorio exacto y conserva los créditos acreditados en las portadas.

### Caso de evaluación: Renombrados con entrega el día del corte

Una entrega fechada el 31 de diciembre de 2026 prueba publicación ese día, no una trayectoria: registra tipo de entrega —estable, numerada o nightly—, licencia de la distribución y canal de desarrollo de cada renombrado, y conserva intacto tu respaldo de origen hasta completar la prueba pequeña.

### Caso de evaluación: Fuentes externas y repositorio de extensiones

Añadir un repositorio o un seguidor externo es añadir un índice y una conexión, no un aval. Copia la dirección desde la documentación oficial, revisa paquete, mantenedor y dominio, y concede solo los permisos que la tarea exige.

### Caso de evaluación: Recomendar a otra persona

Entrega el paquete completo: dirección exacta, versión y fecha, canal, suelo de Android declarado en esa release, licencia y resultado literal de tu prueba pequeña con lo que quedó fuera. Sin ese sobre, «ShinKu» puede señalar tres cosas distintas en tres teléfonos.

### Lente de decisión: Evidencia frente a portada

Un README describe intenciones; una nota de release, cambios publicados; una ficha fechada, un corte. Ninguno equivale a una prueba en tu dispositivo: cuando una afirmación importe, trátala como pregunta pendiente hasta ejecutarla con modelo, versión y fecha anotados.

### Lente de decisión: Parent en grafo frente a declaración

Antes de afirmar que un proyecto «viene de» otro, busca el distintivo de bifurcación visible y la frase del README que declara la base. Si solo existe la segunda —como en Komikku y ShinKu respecto a SY—, dilo así; si solo hay parecido de nombre, dilo también.

### Lente de decisión: Estable, preview y nightly

No son tres nombres de lo mismo: ShinKu publica preview y estable en el mismo repositorio reteniendo el registro estable hasta la final; Komikku y TachiyomiSY separan el desarrollo en repositorios propios; varios renombrados publican nightly el día del corte. La primera prueba elige siempre el estable.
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
