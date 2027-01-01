# Publicación 22 — Genealogía de lectores de manga, cómic, anime y novela en Android · adaptación para Meta

La Bandita · 31 de diciembre de 2026

Adaptación para Meta: se mantienen el mapa, las siete familias, las cuarenta y cinco fichas con versión, fecha, estado y licencia, la tabla de familias, el plan de migración, el veredicto, los huecos declarados y las doce preguntas frecuentes. Se condensan con más fuerza los párrafos explicativos de método y de cada familia, las listas de roles y las notas de cada ficha; se acorta el detalle de lo que se probó y se omite la tabla rápida de estado y licencias por duplicar las fichas; en esta corrección al tope seguro de 48.000 caracteres se condensan además algunos párrafos de método, de «lo que se probó» y de preguntas frecuentes que repetían las fichas. No contiene URLs; busca cada fuente oficial por propietario y nombre de repositorio y verifica canal, firma y licencia antes de instalar.

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Cómo leer un árbol de forks sin confundir parentesco con publicidad
├── Tronco Mihon, TachiyomiSY, Komikku, Neko y los servidores de apoyo
├── Rama J2K: herederos activos, forks detenidos y lectura híbrida
├── Rama Aniyomi y la familia de anime y seguimiento
├── Árbol vecino: de Kotatsu archivado a Kotatsu-Redo, Futon, Usagi, Kototoro y Kaisoku
├── Ramas nuevas e inmersión: DropSauce, Miyorare y Chimahon
├── La sala de las novelas: LNReader, LightNovelReader, ranobe, bunori, NoveLA y vecinos
├── Del bolsillo al papel electrónico: Rakuyomi, KCC e Ichaival
├── Cómo elegir y migrar tu biblioteca sin perder capítulos ni progreso
├── 🧪 Lo que se probó, ⚖️ Veredicto, 🕳️ Huecos y 🔁 Vigencia
└── ❓ Preguntas frecuentes y 🔗 Enlaces

## ⚡ En una página

Cuando un lector de manga, anime o novelas desaparece, rara vez desaparece una sola aplicación: se dispersa un barrio entero. Un repositorio se archiva, tres personas sacan forks con nombres parecidos, un servidor independiente resulta no ser un fork en absoluto, y una dirección vieja empieza a devolver error 404.

Esta guía reconstruye el mapa genealógico completo de los lectores abiertos de manga, cómic, anime, novela ligera y puente a tinta electrónica al corte del **31 de diciembre de 2026**. Todos los repositorios vivos citados se consultaron ese día vía API oficial de GitHub y lectura directa de `README.md` y `LICENSE.md` cuando el detector devolvió ambigüedad o ausencia de licencia.

El objetivo de esta publicación responde a la prueba básica de la casa: **qué ayuda a decidir mejor y qué pérdida evita**. Ayuda a distinguir qué proyecto sigue recibiendo código, qué parentesco está documentado frente a la mera inspiración y qué licencia real aplica (incluida la `Unabandon Public License` en Dartotsu, Dantotsu y ReDantotsu).

Lo que NO encontrarás aquí son enlaces a sitios de lectura, listas de extensiones descargables, tutoriales para evadir bloqueos, APKs modificados ni promesas de futuro. Es trabajo documental y estático: no se compilaron ni instalaron APKs, no se ejecutó migración real ni se promete vigilancia.

Esta pieza recoge con verificación en vivo quince entradas históricas `SIN EQUIVALENTE` (sucesiones de lectores, ramas J2K/SY/anime, cadena Kotatsu, DropSauce/Chimahon/Kaisoku, novelas y e-readers), sin arrastrar cifras antiguas: cada dato salió de la consulta del 31 de diciembre de 2026.

## Cómo leer un árbol de forks sin confundir parentesco con publicidad

En el mundo del software abierto se usa la palabra «fork» con mucha soltura, pero no significa siempre lo mismo.

### Cuatro etiquetas que nunca conviene mezclar

1. **Fork en el grafo de GitHub (linaje técnico verificable).** GitHub registra un campo `parent` cuando un repositorio se bifurca mediante el botón de fork de la plataforma.
2. **Derivación declarada en el README (sin grafo de fork).** Muchos proyectos copian el árbol en un repo nuevo o lo reescriben, y GitHub muestra `fork: false` aunque compartan raíz.
3. **Software independiente compatible (misma interfaz, distinto motor).** `Suwayomi/Suwayomi-Server` advierte en su README que es un programa independiente compatible con Mihon/Tachiyomi y que **no es un fork**.
4. **Inspiración o afinidad de categoría (sin código compartido acreditado).** `LNReader/lnreader` explica que está «inspired by Tachiyomi».

### Archivado, detenido, prototipo y 404: cuatro silencios distintos

Cuando miras una ficha de GitHub antes de adoptar un lector, evita agrupar bajo «muerto» situaciones que implican decisiones muy distintas:

- **Archivado (`archived: true`).** El propietario congeló el repositorio en modo solo lectura.
- **Sin archivar, pero detenido.** Sigue abierto, sin recibir código o con la portada remitiendo a otro lado.
- **Prototipo o herramienta experimental.** El proyecto se mueve, pero el propio autor advierte que no busca estabilidad de producción.
- **HTTP 404 (ruta desaparecida o movida).** No siempre es extinción: puede ser cambio de dueño, borrado o renombrado por motivos legales o personales.

### Qué sí y qué no te dice un número de estrellas

Un lector con nueve mil estrellas archivado (`KotatsuApp/Kotatsu`) conserva un peso histórico enorme y sirve para entender de dónde salieron sus sucesores, pero no te protege frente a un cambio de Android o de un formato web.

### El mapa de familias en una sola vista

| Familia | Raíz histórica | Referencias activas clave (2026-12-31) | Estado crítico detectado |
|---|---|---|---|
| Tronco manga principal | Tachiyomi → Mihon | Mihon, TachiyomiSY, Komikku, Neko, MihonSY, Yomihon | Activo; servidores independientes Suwayomi-Server y SyncYomi |
| Rama J2K | TachiyomiJ2K | TachiyomiJ2K (Jays2Kings), Yōkai, Rokku, Reikai, Hayai | `cuong-tran/tachiyomiJ2K` detenido (redirige a Komikku); `Zykrave/Nekoumy` 404 |
| Rama anime / híbridos | Aniyomi / Saikou | Animiru, Anikku, Animetail, Tadami-Aniyomi-fork, Dartotsu, Dantotsu | `aniyomiorg/aniyomi` y `AsrOfficialDev/ReDantotsu` archivados; licencia UPL en línea Dantotsu |
| Árbol vecino | Kotatsu | Kotatsu-Redo, Futon, Usagi, Kototoro, Kaisoku | `KotatsuApp/Kotatsu` archivado tras presión legal/políticas según README |
| Ramas nuevas / inmersión | DropSauce / Mihon | DropSauce, Miyorare, Chimahon | Activos y muy frecuentes; enfoques especializados (UI, paquetes, estudio de idioma) |
| Novelas ligeras / web | Ecosistema independiente | LNReader, LightNovelReader, ranobe, bunori, NoveLA, Novery, Wenku8 | Activos salvo pausa visible en Novery (mayo 2026) |
| E-reader / biblioteca propia | KOReader / Kindle / LANraragi | Rakuyomi Bridge, KCC, Ichaival | `hanatsumi/rakuyomi` archivado (push 2026-01-05); `tachibana-shin/rakuyomi` 404 |

## Tronco Mihon, TachiyomiSY, Komikku, Neko y los servidores de apoyo

Tras la retirada del Tachiyomi original, **Mihon** se consolidó como el tronco de referencia para la lectura de manga y cómic en Android.

Alrededor de Mihon conviven tres perfiles clásicos y dos piezas de infraestructura que a menudo se confunden:

- **Mihon** actúa como base conservadora y estable (`v0.21.3` del 25 de octubre de 2026, con push el mismo 31 de diciembre de 2026).
- **TachiyomiSY** conserva su larga trayectoria sobre el grafo de `az4521/TachiyomiAZ`, incorporando mejoras históricas de gestión, fusión de entradas y funciones heredadas del ecosistema.
- **Komikku** declara explícitamente basarse en TachiyomiSY y Mihon/Tachiyomi.
- **Neko** no busca ser un lector universal multi-catálogo: está especializado como cliente no oficial de MangaDex para Android 8+.
- **MihonSY** (`ruzhe85/MihonSY`) y **Yomihon** (`yomihon/yomihon`) representan variantes recientes enfocadas en nichos concretos: mejora de imagen/webtoon y sincronización en MihonSY, y reconocimiento óptico de caracteres (OCR) en Yomihon.

Los dos **servidores de apoyo** completan la foto sin ser apps de bolsillo tradicionales: **Suwayomi-Server** (bajo `MPL-2.0`, reescritura independiente para escritorio y servidor, **no es un fork**) y **SyncYomi** (bajo `GPL-2.0`, servidor ligero autoalojado pensado para sincronizar progreso y biblioteca entre dispositivos compatibles como TachiyomiSY, Komikku y Suwayomi).

La anatomía de los catálogos de extensiones vive en las **Publicaciones 13 y 20**; esta sección trata solo la genealogía de lectores y servidores.

**Mihon** · [fuente oficial por nombre] · 26.700 estrellas en GitHub · versión v0.21.3 (2026-10-25) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar al corte; tronco principal sucesor comunitario de Tachiyomi.

**TachiyomiSY** · [fuente oficial por nombre] · 4.252 estrellas en GitHub · versión 1.13.2 (2026-07-13) · push 2026-12-20 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; en el grafo de GitHub figura como fork de `az4521/TachiyomiAZ`.

**MihonSY** · [fuente oficial por nombre] · 64 estrellas en GitHub · versión v1.5.0 (2026-12-31) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «MihonSY — A Mihon Fork focused on image enhancement, an enhanced webtoon experience and multi-device sync» · notas de la casa: activo y sin archivar; fork reciente orientado a mejora de imagen, experiencia webtoon y sincronización multidispositivo.

**Komikku** · [fuente oficial por nombre] · 5.256 estrellas en GitHub · versión v1.14.3 (2026-12-28) · push 2026-12-28 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su README declara linaje basado en TachiyomiSY y Mihon/Tachiyomi (`fork: false` en GitHub).

**Neko** · [fuente oficial por nombre] · 2.831 estrellas en GitHub · versión 3.9.1 (2026-12-31) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Unofficial MangaDex Reader for Android 8+» · notas de la casa: activo y sin archivar; lector especializado no oficial centrado en MangaDex para Android 8+.

**Suwayomi-Server** · [fuente oficial por nombre] · 8.278 estrellas en GitHub · versión v2.4.2373 (2026-11-21) · push 2026-12-30 · licencia MPL-2.0 · descripción citada: «A rewrite of Tachiyomi for the Desktop» · notas de la casa: activo y sin archivar; licencia `MPL-2.0` distinta a la `Apache-2.0` habitual del tronco.

**SyncYomi** · [fuente oficial por nombre] · 790 estrellas en GitHub · versión v1.9.2 (2026-12-31) · push 2026-12-31 · licencia GPL-2.0 · descripción citada: «Self-hosted server that keeps your manga library and reading progress in sync across devices, for TachiyomiSY, Komikku and Suwayomi.» · notas de la casa: activo y sin archivar; licencia `GPL-2.0`.

**Yomihon** · [fuente oficial por nombre] · 150 estrellas en GitHub · versión v0.5.0 (2026-12-26) · push 2026-12-21 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android - now with OCR (text recognition)» · notas de la casa: activo y sin archivar; variante joven enfocada en lectura de manga/cómics/webtoons con función OCR anunciada en su descripción oficial.

*Nota de exclusión en esta familia:* el repositorio `nas3ts/mikku` (fork de `komikku-app/komikku`, sin releases ni tags visibles, push `2026-10-31`, `Apache-2.0`) figura como proyecto diminuto en nuestras comprobaciones; se deja constancia documental sin recomendarlo para uso diario.

## Rama J2K: herederos activos, forks detenidos y lectura híbrida

Si Mihon es la avenida central, **TachiyomiJ2K** es el barrio con diseño propio que marcó a toda una generación de lectores en Android por su rejilla, navegación de capítulos y experiencia visual.

Al 31 de diciembre de 2026, el panorama real de la rama J2K se entiende mejor separando cinco roles distintos:

1. **La raíz activa (`Jays2Kings/tachiyomiJ2K`).** Pese a las dudas periódicas sobre su continuidad, el repositorio original sigue abierto, sin archivar, con release `v1.8.1` de agosto de 2026 y push el mismísimo 31 de diciembre de 2026.
2. **El fork detenido que señala otra puerta (`cuong-tran/tachiyomiJ2K`).** Aparece en muchas listas viejas de «reemplazos», pero su código no se mueve desde el 15 de agosto de 2024 y no tiene releases ni tags.
3. **La continuación comunitaria J2K (`null2264/yokai`) y su hijo (`rokku-app/rokku`).** Yōkai (`v1.10.2`) es la referencia moderna estable del estilo J2K; Rokku continúa esa línea.
4. **La convergencia hacia manga + novela ligera (`Reikai` y `Hayai`).** Ambos responden a un deseo clásico de los lectores: no tener dos aplicaciones separadas para viñetas y texto. **Reikai** declara en su portada estar construido sobre Mihon para unir manga y novelas ligeras en una biblioteca.
5. **Micro-forks y rutas desaparecidas.** `Saud-97/TachiyomiS97` (fork de `Jays2Kings/tachiyomiJ2K`, `v1.7.5` en julio de 2026) y `theordinaryguy23/TachiyomiDNP` (proyecto muy pequeño con `v2.0.1` en diciembre de 2026) muestran que la rama sigue inspirando variantes personales.

### Cómo no caer en la trampa de los «nueve herederos»

Las publicaciones antiguas de archivo hablaban de una lista larga de herederos de J2K.

**TachiyomiJ2K (Jays2Kings)** · [fuente oficial por nombre] · 5.438 estrellas en GitHub · versión v1.8.1 (2026-08-15) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; en el grafo de GitHub figura como fork histórico de `starfish23/mangafeed`.

**TachiyomiJ2K (cuong-tran)** · [fuente oficial por nombre] · 10 estrellas en GitHub · versión sin release ni tags visibles (2026-12-31) · push 2024-08-15 · licencia Apache-2.0 · descripción citada: sin descripción en su casa · notas de la casa: sin archivar, pero **sin desarrollo activo** (push 2024-08-15, sin releases ni tags).

**Yōkai** · [fuente oficial por nombre] · 1.943 estrellas en GitHub · versión v1.10.2 (2026-09-23) · push 2026-12-14 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; continuación destacada de la línea visual J2K con casi dos mil estrellas y actividad hasta diciembre de 2026.

**Rokku** · [fuente oficial por nombre] · 78 estrellas en GitHub · versión v1.9.1 (2026-12-16) · push 2026-12-30 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android. Fork of Yōkai/TachiyomiJ2K/Mihon» · notas de la casa: activo y sin archivar; fork directo en GitHub de `null2264/yokai`.

**Reikai** · [fuente oficial por nombre] · 56 estrellas en GitHub · versión v0.5.2 (2026-12-24) · push 2026-12-27 · licencia Apache-2.0 · descripción citada: «One library for manga and light novels. A free and open source reader for Android, built on Mihon, with multi-source grouping and merge.» · notas de la casa: activo y sin archivar; declarado como construido sobre Mihon (`fork: false` en GitHub) con foco en biblioteca unificada para manga y novelas ligeras.

**Hayai** · [fuente oficial por nombre] · 51 estrellas en GitHub · versión tag v1.13.0 (2026-04-10, sin nueva release estable en repo principal) · push 2026-10-03 · licencia Apache-2.0 · descripción citada: «Hayai is a TachiyomiJ2K-based Android manga and light-novel reader with TachiyomiSY adult-source support and a Tsundoku-derived novel reader.» · notas de la casa: activo en código (`push 2026-10-03`) pero **sin release estable nueva** según su propio README, que remite compilaciones *nightly* a un repositorio separado con `applicationId` distinto.

**TachiyomiS97** · [fuente oficial por nombre] · 126 estrellas en GitHub · versión v1.7.5 (2026-07-17) · push 2026-08-01 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android. A faster version of Tachiyomi» · notas de la casa: activo y sin archivar; fork directo de `Jays2Kings/tachiyomiJ2K`.

**TachiyomiDNP** · [fuente oficial por nombre] · 6 estrellas en GitHub · versión v2.0.1 (2026-12-30) · push 2026-12-30 · licencia Apache-2.0 · descripción citada: «TachiyomiDNP Android - Free and open source manga reader for Android, based on TachiyomiJ2K» · notas de la casa: activo y sin archivar; derivado muy pequeño que declara basarse en TachiyomiJ2K (`fork: false` en GitHub).

*Nota sobre ruta desaparecida:* el repositorio `Zykrave/Nekoumy`, citado en inventarios históricos de la rama J2K, devolvió **HTTP 404** el 31 de diciembre de 2026.

## Rama Aniyomi y la familia de anime y seguimiento

Aquí aparece uno de los hallazgos más importantes de toda la revisión del 31 de diciembre de 2026: **el repositorio oficial `aniyomiorg/aniyomi` está archivado** (`archived: true`), congelado en la versión `v0.18.2.1` con último push del 14 de septiembre de 2026.

A partir de Aniyomi (que a su vez se declara basado en Tachiyomi/Mihon) se abren **dos caminos** muy distintos para el lector:

- **Rama «anime puro».** Quien solo quiere video creó clientes dedicados: **Animiru** (fork directo de Aniyomi, `v0.20.1.2`, `GPL-3.0`) y **Anikku** (basado en Aniyomi, `GPL-3.0`).
- **Rama híbrida.** **Animetail** y **Tadami-Aniyomi-fork** son forks directos de Aniyomi bajo `Apache-2.0` y combinan manga con anime (y novela en Tadami).

### La familia de seguimiento Saikou → Dantotsu → Dartotsu y la licencia UPL

Más allá del árbol directo de Aniyomi vive una familia paralela centrada en el seguimiento con AniList/MyAnimeList y experiencia multimedia: **Dantotsu**, **Dartotsu** y **ReDantotsu**.

Y de nuevo el estado real manda sobre el recuerdo: **`AsrOfficialDev/ReDantotsu` está archivado** (`archived: true`, push `2026-08-18`), mientras **`aayush2622/Dartotsu`** (multiplataforma, `v1.2.2`, push `2026-12-31`) e **`itsmechinmoy/Dantotsu`** (`v3.2.2+aad349c`, push `2026-12-30`) siguen activos.

*Nota de frontera editorial:* el cliente **AniZen** (solo anime/video) y **ShinKu** (solo manga/cómic/imagen) pertenecen a la **Publicación 17** de esta casa y no se re-evalúan aquí como si fueran novedades de esta rama.

**Aniyomi (oficial)** · [fuente oficial por nombre] · 7.929 estrellas en GitHub · versión v0.18.2.1 (2026-09-14) · push 2026-09-14 · licencia Apache-2.0 · descripción citada: «An app for manga and anime» · notas de la casa: **archivado (`archived: true`)** desde el 14 de septiembre de 2026 (`v0.18.2.1`).

**Animiru** · [fuente oficial por nombre] · 974 estrellas en GitHub · versión v0.20.1.2 (2026-11-18) · push 2026-12-28 · licencia GPL-3.0 · descripción citada: «video player and library manager» · notas de la casa: activo y sin archivar; fork directo de `aniyomiorg/aniyomi` orientado exclusivamente a video y gestión de biblioteca (sin manga).

**Anikku** · [fuente oficial por nombre] · 1.224 estrellas en GitHub · versión v0.2.1 (2026-12-28) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «Free and open source anime watcher for Android» · notas de la casa: activo y sin archivar; alojado bajo `komikku-app`, su README declara basarse en Aniyomi (`fork: false` en grafo) como reproductor dedicado a anime/video.

**Animetail** · [fuente oficial por nombre] · 652 estrellas en GitHub · versión v0.20.4.0 (2026-08-05) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Official fork of Aniyomi» · notas de la casa: activo y sin archivar; fork directo de `aniyomiorg/aniyomi` con licencia `Apache-2.0` que conserva el enfoque combinado de manga y anime.

**Tadami (fork de Aniyomi)** · [fuente oficial por nombre] · 325 estrellas en GitHub · versión v0.73-Rewind (2026-12-27) · push 2026-12-27 · licencia Apache-2.0 · descripción citada: «An app for manga, anime and ranobe» · notas de la casa: activo y sin archivar; fork directo de `aniyomiorg/aniyomi` bajo `Apache-2.0` que reúne anime, manga y novela ligera (`ranobe`).

**Tadami (tadamiorg, prototipo)** · [fuente oficial por nombre] · 63 estrellas en GitHub · versión v1.17.0 (2026-10-30) · push 2026-11-12 · licencia sin licencia detectada (no hay archivo LICENSE en raíz) · descripción citada: sin descripción en su casa · notas de la casa: activo en código (`push 2026-11-12`), pero su README avisa explícitamente que es un proyecto de aprendizaje inspirado en Tachiyomi, no apto para producción.

**Dartotsu** · [fuente oficial por nombre] · 615 estrellas en GitHub · versión v1.2.2 (2026-11-24) · push 2026-12-31 · licencia Unabandon Public License (UPL) en `LICENSE.md` (API: `NOASSERTION`) · descripción citada: «A multiplatform tracking client based on Dantotsu» · notas de la casa: activo y sin archivar; cliente multiplataforma de seguimiento y biblioteca basado en la línea Dantotsu.

**Dantotsu** · [fuente oficial por nombre] · 118 estrellas en GitHub · versión v3.2.2+aad349c (2026-12-25) · push 2026-12-30 · licencia Unabandon Public License (UPL) en `LICENSE.md` (API: `NOASSERTION`) · descripción citada: «Anilist client based on Saikou» · notas de la casa: activo y sin archivar; su descripción declara basarse en Saikou.

**ReDantotsu** · [fuente oficial por nombre] · 155 estrellas en GitHub · versión v1.0.7 (2026-06-26) · push 2026-08-18 · licencia Unabandon Public License (UPL) en `LICENSE.md` (API: `NOASSERTION`) · descripción citada: «ReDantotsu is a Remake version of the original Dantotsu app. It is built on a foundation that has been tested and works well. ReDantotsu features a new user interface, MyAnimeList rating integration, Liquid Glass theme, etc. This is the best way to keep track of your anime and your manga.» · notas de la casa: **archivado (`archived: true`)** con último push del 18 de agosto de 2026 (`v1.0.7`).

## Árbol vecino: de Kotatsu archivado a Kotatsu-Redo, Futon, Usagi, Kototoro y Kaisoku

El segundo gran linaje histórico de Android no desciende de Tachiyomi ni de Mihon: es el **árbol de Kotatsu**.

Al abrir hoy `KotatsuApp/Kotatsu` se comprueba que el repositorio está **archivado (`archived: true`)**, sin releases formales publicadas en la página principal de Releases (solo el tag `v9.4.1` del 3 de noviembre de 2025, push 4 de noviembre de 2025).

De ese tronco archivado brotaron cinco proyectos vivos que al 31 de diciembre de 2026 mantienen caminos muy distintos:

- **Kotatsu-Redo** es el continuador directo más cercano en estructura y nombre (`fork: true` de `KotatsuApp/Kotatsu`, licencia `GPL-3.0`, release `9.9.2` del 19 de diciembre de 2026).
- **Futon** también figura como fork directo de `KotatsuApp/Kotatsu` (`GPL-3.0`, `v10.0` del 5 de diciembre de 2026), pero amplía el alcance hacia lectura de manga **y novelas ligeras**.
- **Usagi** (`UsagiApp/Usagi`) se mantiene vivo bajo `GPL-3.0` (`v1.2` de octubre de 2026, push 30 de diciembre de 2026), con `fork: false` en el grafo de GitHub y soporte desde Android 5.0+.
- **Kototoro** (`Kototoro-app/Kototoro`) dio un salto mayor: su licencia es **`Apache-2.0`** (distinta de la `GPL-3.0` de Kotatsu), reescribe su enfoque como app Compose-first y agrupa manga, novelas y video en una misma aplicación, además de mencionar OCR local y traducción automática.
- **Kaisoku** (`glitch-228/Kaisoku`) es fork directo de `KotatsuApp/Kotatsu` (`GPL-3.0`, `v9.8.8`), pero merece leer su propia advertencia en la primera línea del README: se presenta honestamente como un proyecto mantenido mediante *vibecode* sin garantía de estabilidad completa.

La regla práctica de la casa para todo este árbol vecino es clara: **no mezcles copias de seguridad ni promesas de compatibilidad con Mihon**.

**Kotatsu (oficial)** · [fuente oficial por nombre] · 9.018 estrellas en GitHub · versión tag v9.4.1 (2025-11-03) · push 2025-11-04 · licencia GPL-3.0 · descripción citada: «Manga reader for Android» · notas de la casa: **archivado (`archived: true`)**; sin entrada en `/releases/latest`, último tag visible `v9.4.1` (2025-11-03) y push `2025-11-04`.

**Kotatsu-Redo** · [fuente oficial por nombre] · 1.195 estrellas en GitHub · versión 9.9.2 (2026-12-19) · push 2026-12-26 · licencia GPL-3.0 · descripción citada: «Manga reader for Android» · notas de la casa: activo y sin archivar; fork directo en GitHub de `KotatsuApp/Kotatsu`, bajo `GPL-3.0`.

**Futon** · [fuente oficial por nombre] · 531 estrellas en GitHub · versión v10.0 (2026-12-05) · push 2026-12-29 · licencia GPL-3.0 · descripción citada: «Manga and novel reader for Android» · notas de la casa: activo y sin archivar; fork directo de `KotatsuApp/Kotatsu` bajo `GPL-3.0`.

**Usagi** · [fuente oficial por nombre] · 325 estrellas en GitHub · versión v1.2 (2026-10-03) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Just a simple, free and open-source manga reader for Android 5.0+» · notas de la casa: activo y sin archivar; `fork: false` en GitHub aunque forma parte funcional del árbol vecino heredero de Kotatsu/Yukimi.

**Kototoro** · [fuente oficial por nombre] · 803 estrellas en GitHub · versión v2.8.5 (2026-12-31) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Manga, Novel, and Video reader for Android» · notas de la casa: activo y sin archivar; cambio notable de licencia a `Apache-2.0` (`fork: false` en GitHub).

**Kaisoku** · [fuente oficial por nombre] · 66 estrellas en GitHub · versión v9.8.8 (2026-12-30) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Manga reader for Android» · notas de la casa: activo y sin archivar; fork directo de `KotatsuApp/Kotatsu` bajo `GPL-3.0`.

## Ramas nuevas e inmersión: DropSauce, Miyorare y Chimahon

En la frontera entre los dos grandes árboles —Mihon y Kotatsu— nacieron durante 2026 proyectos pequeños que mezclan ideas de ambas casas o persiguen objetivos muy específicos.

- **DropSauce** (`HuzaifaKhalid1311/DropSauce`) apuesta por una interfaz moderna (Material 3 Expressive) para leer cómic y novela ligera, y anuncia compatibilidad tanto con extensiones estilo Mihon como con plugins estilo LNReader.
- **Miyorare** (`Noirero/Miyorare`) es un ejemplo cristalino de **linaje cruzado documentado**: su propia descripción oficial dice que es un fork de DropSauce basado en Kotatsu, ajustado al gusto de su autor (`v1.4.33`, push 31 de diciembre de 2026, `GPL-3.0`).
- **Chimahon** (`Chimahon/chimahon`) no intenta ser solo un visor más cómodo: apunta a la **inmersión y aprendizaje de idiomas** (principalmente japonés).

*Nota sobre una ruta perdida en la frontera multi-plataforma:* el repositorio `kodjodevf/mangayomi`, citado en numerosos inventarios de 2026 como lector multiplataforma en Flutter, devolvió **HTTP 404** el 31 de diciembre de 2026.

**DropSauce** · [fuente oficial por nombre] · 317 estrellas en GitHub · versión v1.3.0 (2026-12-28) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «A comic and novel reading app designed with Material Expressive that works with a wide range of extensions» · notas de la casa: activo y sin archivar; `fork: false` en GitHub.

**Miyorare** · [fuente oficial por nombre] · 29 estrellas en GitHub · versión v1.4.33 (2026-12-22) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «A comic/novel reader forked DropSauce - based on Kotatsu, built to my own taste, feature requests welcome.» · notas de la casa: activo y sin archivar; su descripción documenta un linaje cruzado («forked DropSauce - based on Kotatsu»).

**Chimahon** · [fuente oficial por nombre] · 298 estrellas en GitHub · versión v2.6.1 (2026-12-27) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Mihon immersion fork with native dictionary lookup (Yomitan), Mokuro manga and anime support, Novel EPUB reader, and instant Anki card mining.» · notas de la casa: activo y sin archivar; su README declara ser un fork de Mihon orientado a inmersión lingüística (Yomitan, Mokuro, EPUB y tarjetas Anki).

## La sala de las novelas: LNReader, LightNovelReader, ranobe, bunori, NoveLA y vecinos

El mundo de las novelas ligeras y novelas web en Android tuvo durante años un desarrollo más silencioso que el del manga, pero en 2026 muestra una vitalidad sorprendente —y también una diversidad de licencias que conviene leer antes de copiar o derivar nada: **`MIT`**, **`Apache-2.0`**, **`Unlicense`**, **`GPL-3.0`** y **`GPL-2.0`**.

Las novelas no son páginas de imagen: son texto fluido que permite cambiar tipografía, tamaño, lectura en voz alta (TTS), exportación a EPUB y traducción asistida.

En esta sala conviven siete referencias verificadas el 31 de diciembre de 2026:

- **LNReader** (`lnreader/lnreader`) es la referencia clásica del segmento bajo licencia **`MIT`**.
- **LightNovelReader** (`dmzz-yyhyy/LightNovelReader`) es un lector moderno basado en Jetpack Compose bajo **`Apache-2.0`**, con enfoque fuerte en comunidad sinófona, exportación EPUB, estilos personalizados y recordatorios de actualización (`1.2.4`, push 29 de diciembre de 2026).
- **ranobe** (`ranobe-org/ranobe`) destaca por su sencillez y por usar licencia **`Unlicense`** (`v0.0.20`, push 15 de noviembre de 2026).
- **bunori** (`bunoriapp/bunori`) apuesta por el ciclo completo: leer, organizar, descargar y exportar novelas ligeras bajo **`GPL-3.0`** (`v2.0.5` el 30 de diciembre de 2026).
- **NoveLA** (`HnDK0/NoveLA`) cubre novelas web, ligeras, *ranobe*, *webtoons* y archivos locales EPUB/FB2, e incluye TTS y funciones de traducción automática declaradas en su descripción (`v1.6.1`, push 27 de diciembre de 2026, `GPL-3.0`).
- **Novery** (`1Finn2me/Novery`) ofrece lectura offline y TTS bajo `GPL-3.0`, pero su último push y release (`v1.0.2`) datan del **3 de mayo de 2026**: casi ocho meses de quietud al corte, que conviene vigilar antes de elegirlo para una migración nueva.
- **Wenku8 Android** (`MewX/light-novel-library_Wenku8_Android`) es un veterano histórico iniciado en 2014 bajo **`GPL-2.0`** centrado en Wenku8, y muestra con crudeza lo frágil que es depender de APIs ajenas: su propia descripción explica que tuvo que montar un relé intermedio para mitigar abusos y cortes de la API del sitio.

**LNReader** · [fuente oficial por nombre] · 3.090 estrellas en GitHub · versión v2.1.5 (2026-12-06) · push 2026-12-31 · licencia MIT · descripción citada: «Light novel reader for Android.» · notas de la casa: activo y sin archivar; la API normaliza la ruta en minúsculas (`lnreader/lnreader`).

**LightNovelReader** · [fuente oficial por nombre] · 2.442 estrellas en GitHub · versión 1.2.4 (2026-10-16) · push 2026-12-29 · licencia Apache-2.0 · descripción citada: «一款基于Compose的多数据源轻小说阅读器。支持epub导出，自定义背景样式，本地书架和更新提醒等功能。» · notas de la casa: activo y sin archivar; arquitectura Compose, licencia `Apache-2.0`.

**ranobe** · [fuente oficial por nombre] · 274 estrellas en GitHub · versión v0.0.20 (2026-10-26) · push 2026-11-15 · licencia Unlicense · descripción citada: «A simple extensible light novel reader» · notas de la casa: activo y sin archivar; licencia `Unlicense` (dominio público declarado).

**bunori** · [fuente oficial por nombre] · 52 estrellas en GitHub · versión v2.0.5 (2026-12-30) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Read, Manage, Download & Export Light Novels, all in one Android app.» · notas de la casa: activo y sin archivar; licencia `GPL-3.0`.

**NoveLA** · [fuente oficial por nombre] · 128 estrellas en GitHub · versión v1.6.1 (2026-09-24) · push 2026-12-27 · licencia GPL-3.0 · descripción citada: «Free Android reader for web novels, light novels, ranobe, webtoons & EPUB, FB2. 25+ sources, built-in Google/Gemini translator, TTS, offline reading, Cloudflare bypass. Alternative to LNReader & NovelDokusha.» · notas de la casa: activo y sin archivar; licencia `GPL-3.0`.

**Novery** · [fuente oficial por nombre] · 66 estrellas en GitHub · versión v1.0.2 (2026-05-03) · push 2026-05-03 · licencia GPL-3.0 · descripción citada: «A modern Android novel reader with multi-source support, TTS, and offline reading» · notas de la casa: sin archivar, pero **sin actividad nueva desde el 3 de mayo de 2026** (`v1.0.2`).

**Wenku8 Android** · [fuente oficial por nombre] · 4.173 estrellas en GitHub · versión v2.3.2 (2026-12-13) · push 2026-12-28 · licencia GPL-2.0 · descripción citada: «轻小说文库 (Wenku8) 安卓版第三方公益App，始于2014年的初版Material Design风格、非盈利、Play Store上安装包最小的轻小说阅读器 (light novel reader)。目前网站的API由于被大量滥用，已更新成我自己架的 Cloudflare Worker API 中继节点，不然的话网站关闭API就全军覆没了。» · notas de la casa: activo y sin archivar; licencia `GPL-2.0`.

## Del bolsillo al papel electrónico: Rakuyomi, KCC e Ichaival

Muchos lectores no terminan en la pantalla OLED del teléfono: quieren leer tomos largos sin cansar la vista en un lector de tinta electrónica (Kindle, Kobo u otros equipos compatibles con KOReader) o conectarse desde Android a una biblioteca propia que duerme en casa.

1. **Rakuyomi (`hanatsumi/rakuyomi`) está archivado.** En borradores antiguos circulaba otra dirección (`tachibana-shin/rakuyomi`) que hoy devuelve **HTTP 404**.
2. **KCC (Kindle Comic Converter)** sigue siendo el pilar clásico para convertir tus propios archivos de cómic y manga (por ejemplo CBZ/CBR o carpetas de imágenes) al formato y resolución exactos de tu lector de tinta electrónica.
3. **Ichaival** es un cliente Android de código abierto (`GPL-3.0`) para **LANraragi**, un servidor doméstico orientado a gestionar archivos locales de manga y doujinshi.

**Rakuyomi (hanatsumi)** · [fuente oficial por nombre] · 510 estrellas en GitHub · versión v1.22.2 (2025-06-22) · push 2026-01-05 · licencia AGPL-3.0 · descripción citada: «A manga reader plugin for KOReader.» · notas de la casa: **archivado (`archived: true`)**; última release `v1.22.2` (2025-06-22) y último push `2026-01-05`.

**Rakuyomi Bridge** · [fuente oficial por nombre] · 4 estrellas en GitHub · versión v3.0.1 (2026-11-15) · push 2026-11-15 · licencia AGPL-3.0 · descripción citada: «Android companion app for RakuYomi (KOReader manga reader plugin)» · notas de la casa: activo y sin archivar; app compañera para Android orientada a RakuYomi (`v3.0.1`, push `2026-11-15`, `AGPL-3.0`).

**KCC (Kindle Comic Converter)** · [fuente oficial por nombre] · 6.278 estrellas en GitHub · versión v13.0.4 (2026-11-22) · push 2026-12-30 · licencia ISC · descripción citada: «KCC (a.k.a. Kindle Comic Converter) is a comic and manga converter for ebook readers.» · notas de la casa: activo y sin archivar; licencia `ISC`.

**Ichaival** · [fuente oficial por nombre] · 222 estrellas en GitHub · versión v1.11.0 (2026-08-26) · push 2026-11-24 · licencia GPL-3.0 · descripción citada: «Android client for the LANraragi manga/doujinshi web manager.» · notas de la casa: activo y sin archivar; licencia `GPL-3.0`.

## Cómo elegir y migrar tu biblioteca sin perder capítulos ni progreso

Con cuarenta y cinco fichas sobre la mesa, la tentación es coleccionar iconos en la pantalla de inicio.

### Paso 1 · Identifica qué estás leyendo realmente

- **Solo manga, cómic o webtoon:** quédate dentro del tronco Mihon (`Mihon`, `Komikku`, `TachiyomiSY`, `Yōkai` o `Neko` si solo usas MangaDex) o dentro del árbol vecino (`Kotatsu-Redo` o `Usagi`).
- **Solo anime o video:** recuerda las opciones activas tras el archivado de Aniyomi (`Animiru` o `Anikku`), y contrasta con la **Publicación 17** si te interesa evaluar AniZen.
- **Manga + anime o manga + novelas en una sola app:** evalúa los híbridos activos (`Animetail` o `Tadami-Aniyomi-fork` en la rama Aniyomi; `Kototoro` o `Futon` en el árbol vecino; `DropSauce` o `Reikai` en la frontera nueva).
- **Solo novelas ligeras o web:** prioriza lectores dedicados con exportación EPUB (`LNReader`, `LightNovelReader`, `bunori` o `NoveLA`).
- **Colección propia y tinta electrónica:** usa `KCC` para preparar tus CBZ/EPUB locales, o `Suwayomi-Server` / `LANraragi` + `Ichaival` si mantienes un servidor en casa.

### Paso 2 · Comprueba cuatro datos antes de cambiar de app

1. **Estado del repositorio:** evita iniciar migraciones hacia `Aniyomi`, `Kotatsu`, `ReDantotsu`, `Rakuyomi (hanatsumi)` o `cuong-tran/tachiyomiJ2K`.
2. **Licencia y transparencia:** si ves `NOASSERTION`, abre `LICENSE.md` (por ejemplo `UPL` en Dantotsu/Dartotsu).
3. **Compatibilidad de copias de seguridad:** dentro de un mismo tronco (por ejemplo de `TachiyomiSY` a `Komikku` o de `Kotatsu` a `Kotatsu-Redo`) suele existir mayor afinidad de formatos de exportación, pero **nunca asumas compatibilidad al cien por cien sin probarla**.
4. **Identificador de paquete y firma:** instalar un fork nuevo nunca reemplaza limpiamente a otro si cambia la firma criptográfica; la regla de procedencia de APKs vive en la **Publicación 20**.

### Paso 3 · La regla de la convivencia temporal

Antes de borrar la app antigua (especialmente si vienes de `Aniyomi` o `Kotatsu` archivados):

1. Exporta **dos copias** de tu biblioteca y progreso, una fuera del teléfono según la **Publicación 21**.
2. Instala la app candidata **sin desinstalar la antigua**.
3. Importa la copia y revisa al azar al menos diez títulos: capítulos, marcadores, categorías y seguimiento.
4. Convive una semana con ambas; solo retira la vieja cuando confirmes que no perdiste listas ni progreso.

### Dos trampas de migración que ya han costado bibliotecas enteras

- **Confundir un cambio de *nombre* con un cambio de *árbol*.** Un lector con nombre parecido puede ser un prototipo distinto (`tadamiorg/tadami` vs `andarcanum/Tadami-Aniyomi-fork`) o un fork experimental (*vibecode* en `Kaisoku`).
- **Guardar tu único historial en una app atada a un sitio web.** Si una página cae o cambia su política, el cliente muestra errores y puedes perder tus listas si no exportaste una copia legible o una lista externa de títulos (como un archivo JSON, CSV o cuenta de seguimiento).

### Cómo separar el lector de la «fuente de contenido»
Una de las preguntas que más tiempo ahorra: **cuando un capítulo no carga, ¿falló la app o falló la página externa?** La app es el televisor; la página remota, la estación que transmite.

### Qué significa «compatibilidad de archivos» en la práctica

Aunque dos apps compartan familia, sus copias de seguridad no siempre se leen igual si una añadió categorías propias, soporte de novelas, estadísticas o claves de extensión distintas.

## 🧪 Lo que se probó, ⚖️ Veredicto, 🕳️ Huecos y 🔁 Vigencia

### 🧪 Lo que se probó

El 31 de diciembre de 2026 se ejecutaron consultas directas y documentales mediante `gh api` (API pública autenticada de GitHub) sobre **48 repositorios candidatos** extraídos de la temática de quince entradas históricas del archivo, más **2 repositorios adicionales** encontrados al buscar sustitutos de una ruta 404 (`hanatsumi/rakuyomi` y `yuuki-kagura/rakuyomi_bridge`):

- **Metadatos por API:** `full_name` (redirecciones o mayúsculas, p. ej. `LNReader/lnreader` → `lnreader/lnreader`), `stargazers_count`, `archived`, `fork`, `parent.full_name`, `pushed_at`, `license.spdx_id`, `description`, `releases/latest` y, si devolvió 404 o vacío, la lista de tags.
- **Comprobación de rutas 404:** se confirmó respuesta HTTP 404 para `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy`, y se lanzó una búsqueda en la API de GitHub para localizar posibles ubicaciones alternativas sin suponer sucesores no confirmados.
- **Lectura directa de archivos oficiales:** se leyeron cabeceras de `README.md` para avisos de cierre, redirecciones e inestabilidad declarada en proyectos clave.
- **Verificación manual de licencias ambiguas:** ante `NOASSERTION` en `Dartotsu`, `Dantotsu` y `ReDantotsu` se leyó `LICENSE.md`, confirmando en los tres la `Unabandon Public License (UPL)`.
- **Lo que NO se ejecutó:** sin descargas ni instalación de APKs, sin builds, sin pruebas de extensiones contra sitios, sin verificación de firmas, sin migración real y sin levantar `Suwayomi-Server`, `SyncYomi` ni `LANraragi`.

### ⚖️ Veredicto

**Qué se puede afirmar:** al 31 de diciembre de 2026 siguen activos referentes en cada familia —Mihon, TachiyomiSY, Komikku, Neko, Yōkai, Rokku, Animiru, Anikku, Kotatsu-Redo, Futon, Usagi, Kototoro, DropSauce, Miyorare, Chimahon, LNReader, LightNovelReader, bunori, NoveLA, KCC e Ichaival—, mientras que Aniyomi, Kotatsu, ReDantotsu y Rakuyomi están archivados y tres rutas históricas devuelven HTTP 404.
**Qué queda como hipótesis o decisión dependiente del caso:** qué lector resulta más cómodo y estable en un teléfono concreto, porque depende de tu versión de Android, del formato que lees y de si mantienes servidor propio o prefieres simplicidad local.
**Qué no se sabe:** no se ha probado el rendimiento real, la compatibilidad exacta de copias de seguridad entre forks cruzados ni la integridad de los binarios descargables en cada Release.

### 🕳️ Huecos declarados

- **Sin pruebas físicas ni builds:** todo el corte es documental y estático; no se instaló ningún APK ni se migró una biblioteca real entre aplicaciones.
- **Rutas 404 y forks menores no resueltos:** no existe confirmación oficial de un único sucesor para `kodjodevf/mangayomi` ni ubicación actual para `Zykrave/Nekoumy`.
- **Proyectos secundarios citados en borradores antiguos:** algunas notas viejas nombraban clientes de escritorio, servidores de libros o utilidades (`Calibre`, `Kavita`, `Komga`, `Aidoku`, `Venera`, `Epigraph`, `Kodex` y otros) que merecen revisión dedicada en bloques futuros.
- **Alcance legal y de contenido:** el texto solo transcribe licencias y avisos publicados por cada proyecto; no constituye asesoría legal (especialmente sobre la `Unabandon Public License` o sobre la legalidad de fuentes externas en cada país).
- **Frontera con piezas hermanas:** ShinKu/AniZen/Nox en la Publicación 17; catálogos de extensiones en las 13 y 20; respaldo general en la 21.

### 🔁 Actualización y vigencia

Medición cerrada el **31 de diciembre de 2026**. Los archivados y desapariciones ocurren sin previo aviso; re-consulta GitHub antes de cada migración importante, con revisión sugerida en junio de 2027. **Esta publicación no incluye vigilancia automática ni alertas futuras.**

## ❓ Preguntas frecuentes

**1. ¿Por qué `Aniyomi` sigue saliendo en recomendaciones si su repositorio está archivado?**
Porque las listas viejas, videos y respuestas de foros no se actualizan automáticamente cuando un mantenedor pulsa «Archive». Al 31 de diciembre de 2026 `aniyomiorg/aniyomi` está en modo solo lectura (`v0.18.2.1`, 14 de septiembre de 2026).

**2. ¿Cuál es la diferencia real entre `Animiru` y `Anikku` frente a `Animetail`?**
Animiru y Anikku recortaron la parte de lectura de manga para concentrarse en video y anime, y ambos cambiaron su licencia a `GPL-3.0`. Animetail mantiene el enfoque combinado de anime y manga como fork directo de Aniyomi bajo `Apache-2.0`.

**3. ¿`Suwayomi-Server` es un fork de `Mihon`?**
No. Aunque ejecuta extensiones compatibles con el ecosistema Mihon/Tachiyomi, su README declara expresamente que es software independiente y **no un fork**.

**4. ¿Por qué existen dos repositorios llamados `Tadami` y cuál está activo como fork de Aniyomi?**
Son dos proyectos distintos. `andarcanum/Tadami-Aniyomi-fork` es un fork directo de Aniyomi bajo `Apache-2.0` que combina anime, manga y novelas (`v0.73-Rewind`, 27 de diciembre de 2026). En cambio, `tadamiorg/tadami` se presenta en su README como un prototipo de aprendizaje inspirado en Tachiyomi y no tiene archivo `LICENSE` en la raíz.

**5. ¿`Kotatsu` desapareció por completo o se puede seguir usando?**
`KotatsuApp/Kotatsu` está archivado desde noviembre de 2025 (`v9.4.1`). Si lo tienes instalado, exporta tu biblioteca y evalúa migrar a `Kotatsu-Redo`, `Futon`, `Usagi` o `Kototoro` (esta última con licencia `Apache-2.0`).

**6. ¿Qué significa el aviso *vibecode* en `Kaisoku`?**
Significa que el propio autor declara en la cabecera del README que el proyecto se mantiene con desarrollo asistido (*vibecode*) y advierte que no garantiza estabilidad completa. Es una señal sana de honestidad documental: puedes probarlo por curiosidad con datos desechables, pero no deberías depender de él como único archivo de tu biblioteca.

**7. ¿Por qué `cuong-tran/tachiyomiJ2K` no tiene releases si todavía aparece en listas de forks?**
Porque quedó detenido desde el 15 de agosto de 2024 sin archivar. Su propio README lo explica en una línea y remite directamente a Komikku.

**8. ¿Qué pasó con `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy`?**
Las tres direcciones devolvieron **HTTP 404** en nuestra verificación directa del 31 de diciembre de 2026. En el caso de Rakuyomi, el plugin original de KOReader localizado es `hanatsumi/rakuyomi`, que aparece archivado (push 5 de enero de 2026), acompañado de la app independiente `rakuyomi_bridge`.

**9. ¿Qué es la `Unabandon Public License (UPL)` que aparece en `Dartotsu`, `Dantotsu` y `ReDantotsu`?**
Es una licencia personalizada incluida en el archivo `LICENSE.md` de esos tres repositorios (razón por la cual la API de GitHub devuelve `NOASSERTION`). Su preámbulo declara que parte de GPLv3 y exige mantener público el código fuente de obras derivadas.

**10. ¿Si uso `SyncYomi` o `Chimahon`, ya tengo copia de seguridad automática?**
No necesariamente. `SyncYomi` sincroniza progreso y biblioteca entre dispositivos compatibles, pero sincronizar no sustituye una copia externa con historial (como se explica en la Publicación 21). `Chimahon` es un cliente de lectura e inmersión: sigue necesitando exportaciones periódicas fuera del teléfono.

**11. ¿Por qué `Hayai` tiene código reciente pero no aparece una release estable nueva?**
Su README dice que no publicará release estable nueva hasta completar sus verificaciones de migración y que mientras tanto genera *nightly* en un repo separado con otro identificador. Para uso diario, espera la estable o asume el riesgo de la build de desarrollo.

**12. ¿Esta guía promete que las fuentes de manga, anime o novela funcionarán dentro de estas apps?**
No. Ningún lector garantiza que un sitio remoto siga en línea, permita acceso o mantenga su estructura web.

## 🔗 Enlaces

Por normas de formato en Meta, esta adaptación omite las direcciones completas. Consulta la lista de enlaces en la edición pública o busca cada proyecto por su propietario y nombre exacto (por ejemplo: mihonapp/mihon, komikku-app/komikku, aniyomiorg/aniyomi, KotatsuApp/Kotatsu, lnreader/lnreader), verificando siempre que corresponda al repositorio oficial.


## Notas al pie

- **Nota del corte — 31 de diciembre de 2026:** todos los metadatos de estrellas, versiones, tags, fechas de push, estados `archived`, grafo de forks (`parent`) y licencias de las 45 fichas/enlaces vivos provienen de la consulta realizada ese día a la API autenticada de GitHub (`gh api`) y lectura directa de `README.md` y `LICENSE.md`.
- **Nota de licencias no estándar — 31 de diciembre de 2026:** en `aayush2622/Dartotsu`, `itsmechinmoy/Dantotsu` y `AsrOfficialDev/ReDantotsu`, la API devuelve `NOASSERTION`; se leyó `LICENSE.md` en cada uno confirmando `Unabandon Public License (UPL)`. En `tadamiorg/tadami` (`license: null`) se verificó la ausencia de archivo `LICENSE` en la raíz.
- **Nota de rutas HTTP 404 — 31 de diciembre de 2026:** las rutas históricas `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy` devolvieron HTTP 404 en la consulta del corte; por esa razón no figuran como enlaces vivos en la sección `Enlaces`.
- **Nota de alcance — 31 de diciembre de 2026:** esta publicación reconstruye desde cero la temática de quince entradas históricas clasificadas como `SIN EQUIVALENTE` sobre genealogía de lectores de manga, cómic, anime, novela y puente a e-reader, sin copiar texto ni reciclar cifras antiguas. Las áreas de ShinKu/AniZen/Nox (Publicación 17), extensiones (Publicaciones 13 y 20) y respaldo general (Publicación 21) permanecen delimitadas en sus piezas hermanas.

— Me instalé siete forks distintos porque se parecían en el icono —confiesa el lector—.
— ¿Y alguno tenía tu copia de seguridad? —pregunta el archivero.

La Bandita informa a partir de fuentes fechadas.

Un fork vivo no hereda tu biblioteca por arte de magia: primero exportas tus listas, luego compruebas quién mantiene la casa nueva y solo al final apagas la vieja.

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
