# Publicación 22 — Archivo privado · Genealogía de lectores de manga, cómic, anime y novela en Android

La Bandita · 31 de diciembre de 2026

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

Cuando un lector de manga, anime o novelas desaparece, rara vez desaparece una sola aplicación: se dispersa un barrio entero. Un repositorio se archiva, tres personas sacan forks con nombres parecidos, un servidor independiente resulta no ser un fork en absoluto, y una dirección vieja empieza a devolver error 404. Quien busca por memoria o por un video de hace dos años termina instalando una rama congelada, perdiendo su historial de lectura o confiando en un proyecto joven sin saber si tiene licencia o mantenimiento real.

Esta guía reconstruye el mapa genealógico completo de los lectores abiertos de manga, cómic, anime, novela ligera y puente a tinta electrónica al corte del **31 de diciembre de 2026**. Todos los repositorios vivos citados se consultaron ese mismo día mediante la API oficial de GitHub y lectura directa de sus archivos `README.md` y `LICENSE.md` cuando el detector automático devolvió ambigüedad o ausencia de licencia. Entre los cambios más relevantes verificados en esta sesión destacan tres archivados explícitos (`aniyomiorg/aniyomi`, `KotatsuApp/Kotatsu` y `AsrOfficialDev/ReDantotsu`), el archivado del plugin de tinta electrónica `hanatsumi/rakuyomi` frente a la ruta antigua `tachibana-shin/rakuyomi` (que devuelve 404), y el hallazgo de que tres repositorios de la vieja bibliografía (`kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy`) ya no existen en sus direcciones originales.

El objetivo de esta publicación responde a la prueba básica de la casa: **qué ayuda a decidir mejor y qué pérdida evita**. Ayuda a distinguir con evidencia qué proyecto sigue recibiendo código y releases al cierre de 2026, qué parentesco está documentado en GitHub o en el propio README frente a lo que es mera inspiración o inferencia, y qué licencia real aplica (incluido el caso de la `Unabandon Public License` en Dartotsu, Dantotsu y ReDantotsu). Evita dos pérdidas frecuentes: quedar atrapado en una app archivada sin exportar tu copia de seguridad, y confundir una aplicación lectora con el catálogo o la disponibilidad de contenido de terceros.

Lo que NO encontrarás aquí son enlaces a sitios de lectura, listas de extensiones activas para descargar contenido, tutoriales para evadir bloqueos, APKs modificados ni promesas de que un repositorio seguirá vivo el año que viene. Este trabajo es estrictamente documental y estático: no se compilaron ni instalaron APKs, no se ejecutó ninguna migración real en teléfono, y no se promete vigilancia futura. Tampoco se duplica el terreno ya cubierto por publicaciones hermanas: la lógica general de extensiones y fuentes vive en la **Publicación 13**, el trío **ShinKu, AniZen y Project Nox** en la **Publicación 17** (recordando que ShinKu es exclusivamente manga/cómic/imagen y AniZen exclusivamente anime/video), la procedencia de paquetes y tiendas en la **Publicación 20**, y el respaldo general de datos personales en la **Publicación 21**.

Esta pieza recoge y actualiza con verificación en vivo la temática de quince entradas históricas clasificadas como `SIN EQUIVALENTE` sobre sucesiones de lectores, la rama J2K, la rama SY/Komikku, la rama de anime puro, la cadena de Kotatsu, Miyorare, DropSauce/Chimahon/Kaisoku, las novelas ligeras y el puente hacia e-readers. Ninguna cifra antigua de estrellas, versiones o fechas fue arrastrada de aquellos borradores: cada dato proviene de la consulta directa realizada el 31 de diciembre de 2026.

## Cómo leer un árbol de forks sin confundir parentesco con publicidad

En el mundo del software abierto se usa la palabra «fork» con mucha soltura, pero no significa siempre lo mismo. En una conversación rápida alguien llama «fork» a cualquier programa que se parezca a otro, incluso si fue escrito desde cero en otro lenguaje. En una genealogía rigurosa esa confusión sale cara, porque **la herencia de código determina si tus copias de seguridad, tus extensiones y tus errores serán compatibles**.

### Cuatro etiquetas que nunca conviene mezclar

1. **Fork en el grafo de GitHub (linaje técnico verificable).** GitHub registra un campo `parent` cuando un repositorio se bifurca mediante el botón de fork de la plataforma. Es el caso de `jobobby04/TachiyomiSY` (vinculado a `az4521/TachiyomiAZ`), `Jays2Kings/tachiyomiJ2K` (vinculado históricamente a `starfish23/mangafeed`), `rokku-app/rokku` (vinculado a `null2264/yokai`), `animiruorg/Animiru`, `Animetailapp/Animetail` y `andarcanum/Tadami-Aniyomi-fork` (vinculados a `aniyomiorg/aniyomi`), así como `Kotatsu-Redo/Kotatsu-Redo`, `AppFuton/Futon` y `glitch-228/Kaisoku` (vinculados a `KotatsuApp/Kotatsu`).
2. **Derivación declarada en el README (linaje documental sin grafo de fork).** Muchos proyectos nacen copiando el árbol de código en un repositorio nuevo o haciendo una reescritura progresiva, por lo que GitHub muestra `fork: false` aunque sí comparten raíz. Por ejemplo, `komikku-app/komikku` declara literalmente en su README que está basado en TachiyomiSY y Mihon/Tachiyomi; `komikku-app/anikku` declara estar basado en Aniyomi; `Noirero/Miyorare` declara ser un fork de DropSauce basado en Kotatsu; y `unseensnick/Reikai` e `HayaiApp/hayai` explican en su portada su base en Mihon y TachiyomiJ2K respectivamente.
3. **Software independiente compatible (misma interfaz, distinto motor).** Es el caso más malinterpretado del ecosistema. `Suwayomi/Suwayomi-Server` advierte en negrita en su README que es un programa independiente compatible con Mihon/Tachiyomi y que **no es un fork**. Lo mismo ocurre con `syncyomi/syncyomi`, que es un servidor de sincronización escrito aparte para conversar con clientes como TachiyomiSY, Komikku y Suwayomi.
4. **Inspiración o afinidad de categoría (sin código compartido acreditado).** `LNReader/lnreader` explica que está «inspired by Tachiyomi», pero su dominio es la lectura de novelas ligeras. `tadamiorg/tadami` se presenta como un proyecto de aprendizaje inspirado en Tachiyomi —distinto por completo del fork activo `andarcanum/Tadami-Aniyomi-fork`—. Llamar «sucesor oficial» a una app solo porque comparte estética o nombre parecido es una inferencia que no sostiene la evidencia.

### Archivado, detenido, prototipo y 404: cuatro silencios distintos

Cuando miras una ficha de GitHub antes de adoptar un lector, evita agrupar bajo «muerto» situaciones que implican decisiones muy distintas:

- **Archivado (`archived: true`).** El propietario congeló el repositorio en modo solo lectura. En esta revisión están archivados `aniyomiorg/aniyomi`, `KotatsuApp/Kotatsu`, `AsrOfficialDev/ReDantotsu` y `hanatsumi/rakuyomi`. Puedes consultar el código histórico, pero no esperes parches ni nuevas releases ahí.
- **Sin archivar, pero detenido o sin desarrollo activo.** El repositorio sigue abierto, pero no recibe código o su propia portada te manda a otro lado. El ejemplo más honesto es `cuong-tran/tachiyomiJ2K`: último push en agosto de 2024, sin releases y con una sola frase en su README invitando a probar Komikku.
- **Prototipo o herramienta experimental.** El proyecto se mueve, pero el propio autor advierte que no busca estabilidad de producción. Ocurre con `tadamiorg/tadami` (que además carece de archivo de licencia al corte) y con `glitch-228/Kaisoku`, cuyo README abre avisando que es mantenido mediante *vibecode* y sin garantía de estabilidad completa.
- **HTTP 404 (ruta desaparecida o movida).** No siempre significa que el proyecto se haya extinguido: puede haber cambiado de dueño, haber sido borrado o haber sido renombrado por motivos legales o personales. En esta auditoría devolvieron 404 tres rutas citadas en textos antiguos: `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy`. En lugar de enlazar direcciones rotas o inventar un reemplazo sin prueba, esta guía registra el 404 y, cuando existe una ruta verificada relacionada (como `hanatsumi/rakuyomi`, archivado, y la app compañera `yuuki-kagura/rakuyomi_bridge`), lo distingue con claridad.

### Qué sí y qué no te dice un número de estrellas

Un lector con nueve mil estrellas archivado (`KotatsuApp/Kotatsu`) conserva un peso histórico enorme y sirve para entender de dónde salieron sus sucesores, pero no te protege frente a un cambio de Android o de un formato web. A la inversa, un fork muy joven con menos de cien estrellas puede publicar cada semana —como `ruzhe85/MihonSY`, `rokku-app/rokku`, `Noirero/Miyorare` o `bunoriapp/bunori`—, lo cual demuestra pulso reciente pero **no** sustituye madurez, comunidad grande ni revisión independiente. Por eso cada ficha de esta guía incluye versión o tag con fecha, último push, estado de archivado y licencia real.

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

Esta tabla no ordena por «calidad» ni recomienda instalar todo a la vez. Es una brújula para que, antes de abrir una ficha, sepas en qué calle del barrio estás parado.

## Tronco Mihon, TachiyomiSY, Komikku, Neko y los servidores de apoyo

Tras la retirada del Tachiyomi original, **Mihon** se consolidó como el tronco de referencia para la lectura de manga y cómic en Android. Su diseño se apoya en una separación clara: la aplicación es un visor y gestor de biblioteca (local o mediante adaptadores externos), mientras que las extensiones de terceros viven fuera del repositorio central. Esa arquitectura explica por qué los archivos de copia de seguridad y las migraciones entre forks del mismo tronco suelen tener más afinidad entre sí que con árboles independientes como Kotatsu.

Alrededor de Mihon conviven tres perfiles clásicos y dos piezas de infraestructura que a menudo se confunden:

- **Mihon** actúa como base conservadora y estable (`v0.21.3` del 25 de octubre de 2026, con push el mismo 31 de diciembre de 2026). Es la primera parada para quien no necesita funciones experimentales.
- **TachiyomiSY** conserva su larga trayectoria sobre el grafo de `az4521/TachiyomiAZ`, incorporando mejoras históricas de gestión, fusión de entradas y funciones heredadas del ecosistema. Su última release estable visible (`1.13.2`) es de julio de 2026, pero el repositorio tuvo push el 20 de diciembre de 2026.
- **Komikku** declara explícitamente basarse en TachiyomiSY y Mihon/Tachiyomi. En la práctica funciona como un punto de convergencia que suma funciones modernas y mantiene un ritmo de releases muy frecuente (`v1.14.3` del 28 de diciembre de 2026).
- **Neko** no busca ser un lector universal multi-catálogo: está especializado como cliente no oficial de MangaDex para Android 8+. Esa especialización reduce complejidad a cambio de depender de una única plataforma.
- **MihonSY** (`ruzhe85/MihonSY`) y **Yomihon** (`yomihon/yomihon`) representan variantes recientes enfocadas en nichos concretos: mejora de imagen/webtoon y sincronización en MihonSY, y reconocimiento óptico de caracteres (OCR) en Yomihon. Ambas son jóvenes respecto a Mihon o Komikku y conviene seguir su historial antes de convertirlas en biblioteca única.

Los dos **servidores de apoyo** completan la foto sin ser apps de bolsillo tradicionales: **Suwayomi-Server** (bajo `MPL-2.0`, reescritura independiente para escritorio y servidor, **no es un fork**) y **SyncYomi** (bajo `GPL-2.0`, servidor ligero autoalojado pensado para sincronizar progreso y biblioteca entre dispositivos compatibles como TachiyomiSY, Komikku y Suwayomi). Si quieres leer en computadora y teléfono sin depender de una sola app, entender esta separación entre cliente y servidor te ahorra horas de frustración.

Además, recuerda el alcance de la serie: la anatomía de los catálogos de extensiones y sus políticas de publicación está detallada en la **Publicación 13** y en la **Publicación 20**; aquí nos concentramos únicamente en la genealogía de los lectores y servidores.

**Mihon** · https://github.com/mihonapp/mihon · ★26.700 · versión v0.21.3 (2026-10-25) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar al corte; tronco principal sucesor comunitario de Tachiyomi. Su enfoque se mantiene limpio: no integra fuentes por defecto ni promete disponibilidad de sitios externos. Licencia `Apache-2.0` verificada en API.

**TachiyomiSY** · https://github.com/jobobby04/TachiyomiSY · ★4.252 · versión 1.13.2 (2026-07-13) · push 2026-12-20 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; en el grafo de GitHub figura como fork de `az4521/TachiyomiAZ`. Última release estable `1.13.2` de julio de 2026, con actividad en código hasta diciembre de 2026. Quien busca ritmo de lanzamientos más frecuente suele compararlo con Komikku.

**MihonSY** · https://github.com/ruzhe85/MihonSY · ★64 · versión v1.5.0 (2026-12-31) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «MihonSY — A Mihon Fork focused on image enhancement, an enhanced webtoon experience and multi-device sync» · notas de la casa: activo y sin archivar; fork reciente orientado a mejora de imagen, experiencia webtoon y sincronización multidispositivo. Repo joven (`fork: false` en grafo, relación declarada en su propia descripción). Antes de migrar tu biblioteca principal, haz respaldo previo y revisa compatibilidad de copias.

**Komikku** · https://github.com/komikku-app/komikku · ★5.256 · versión v1.14.3 (2026-12-28) · push 2026-12-28 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su README declara linaje basado en TachiyomiSY y Mihon/Tachiyomi (`fork: false` en GitHub). Mantiene cadencia alta de lanzamientos al cierre de 2026 (`v1.14.3`). Buen ejemplo de derivación documentada fuera del campo `parent`.

**Neko** · https://github.com/nekomangaorg/Neko · ★2.831 · versión 3.9.1 (2026-12-31) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Unofficial MangaDex Reader for Android 8+» · notas de la casa: activo y sin archivar; lector especializado no oficial centrado en MangaDex para Android 8+. Menos generalista que Mihon o Komikku, pero muy activo al corte (`3.9.1` publicada el 31 de diciembre de 2026). No sustituye un lector general si lees desde múltiples formatos.

**Suwayomi-Server** · https://github.com/Suwayomi/Suwayomi-Server · ★8.278 · versión v2.4.2373 (2026-11-21) · push 2026-12-30 · licencia MPL-2.0 · descripción citada: «A rewrite of Tachiyomi for the Desktop» · notas de la casa: activo y sin archivar; licencia `MPL-2.0` distinta a la `Apache-2.0` habitual del tronco. Su README aclara expresamente que es software independiente compatible con Mihon/Tachiyomi y **no un fork**. Ideal para quien desea centralizar biblioteca en escritorio o servidor doméstico; no se probó despliegue real aquí.

**SyncYomi** · https://github.com/syncyomi/syncyomi · ★790 · versión v1.9.2 (2026-12-31) · push 2026-12-31 · licencia GPL-2.0 · descripción citada: «Self-hosted server that keeps your manga library and reading progress in sync across devices, for TachiyomiSY, Komikku and Suwayomi.» · notas de la casa: activo y sin archivar; licencia `GPL-2.0`. Servidor autoalojado que fusiona progreso de lectura y biblioteca entre clientes compatibles (TachiyomiSY, Komikku y Suwayomi según su descripción y README). No es un respaldo con historial cifrado: para copias de seguridad externas sigue siendo necesario exportar archivos y usar la disciplina de la Publicación 21.

**Yomihon** · https://github.com/yomihon/yomihon · ★150 · versión v0.5.0 (2026-12-26) · push 2026-12-21 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android - now with OCR (text recognition)» · notas de la casa: activo y sin archivar; variante joven enfocada en lectura de manga/cómics/webtoons con función OCR anunciada en su descripción oficial. Sin grafo de fork en GitHub (`fork: false`). Evalúalo primero con colecciones de prueba antes de mover años de historial.

*Nota de exclusión en esta familia:* el repositorio `nas3ts/mikku` (fork de `komikku-app/komikku`, sin releases ni tags visibles, push `2026-10-31`, `Apache-2.0`) figura como proyecto diminuto en nuestras comprobaciones; se deja constancia documental sin recomendarlo para uso diario.

## Rama J2K: herederos activos, forks detenidos y lectura híbrida

Si Mihon es la avenida central, **TachiyomiJ2K** es el barrio con diseño propio que marcó a toda una generación de lectores en Android por su rejilla, navegación de capítulos y experiencia visual. Su árbol es también uno de los que más confusión genera cuando circulan listas desactualizadas: varios «herederos» cambiaron de estado, uno redirige expresamente hacia Komikku y otro desapareció de GitHub.

Al 31 de diciembre de 2026, el panorama real de la rama J2K se entiende mejor separando cinco roles distintos:

1. **La raíz activa (`Jays2Kings/tachiyomiJ2K`).** Pese a las dudas periódicas sobre su continuidad, el repositorio original sigue abierto, sin archivar, con release `v1.8.1` de agosto de 2026 y push el mismísimo 31 de diciembre de 2026. En el grafo de GitHub arrastra el parentesco histórico con `starfish23/mangafeed`, y en su README reconoce la continuidad de Tachiyomi hacia Mihon.
2. **El fork detenido que señala otra puerta (`cuong-tran/tachiyomiJ2K`).** Aparece en muchas listas viejas de «reemplazos», pero su código no se mueve desde el 15 de agosto de 2024 y no tiene releases ni tags. El propio autor deja una nota directa en su README: explica que es un fork sin desarrollo e invita a probar Komikku. Un ejemplo perfecto de por qué leer la primera línea de un README evita perder una tarde.
3. **La continuación comunitaria de diseño J2K (`null2264/yokai`) y su hijo directo (`rokku-app/rokku`).** **Yōkai** ha sido la referencia moderna más estable dentro del estilo J2K (`v1.10.2`, push diciembre 2026). **Rokku** sí es un fork directo en GitHub de `null2264/yokai` y se mantiene muy activo (`v1.9.1` del 16 de diciembre de 2026).
4. **La convergencia hacia manga + novela ligera (`Reikai` y `Hayai`).** Ambos responden a un deseo clásico de los lectores: no tener dos aplicaciones separadas para viñetas y texto. **Reikai** declara en su portada estar construido sobre Mihon para unir manga y novelas ligeras en una biblioteca; **Hayai** se construye sobre la arquitectura de TachiyomiJ2K añadiendo soporte de novela derivado de Tsundoku. Ojo al detalle verificado en el README de Hayai: advierte explícitamente que **no hay todavía una nueva release estable publicada** en el repositorio principal (solo el tag histórico `v1.13.0` y builds de desarrollo *nightly* en un repositorio separado).
5. **Micro-forks y rutas desaparecidas.** `Saud-97/TachiyomiS97` (fork de `Jays2Kings/tachiyomiJ2K`, `v1.7.5` en julio de 2026) y `theordinaryguy23/TachiyomiDNP` (proyecto muy pequeño con `v2.0.1` en diciembre de 2026) muestran que la rama sigue inspirando variantes personales. En contraste, la ruta `Zykrave/Nekoumy` —mencionada en borradores históricos de 2026— devolvió **HTTP 404** al corte del 31 de diciembre de 2026 y no encontró sustituto verificable en la búsqueda de GitHub.

### Cómo no caer en la trampa de los «nueve herederos»

Las publicaciones antiguas de archivo hablaban de una lista larga de herederos de J2K. En la práctica, para un lector normal **no existe ninguna ventaja en ir saltando entre seis forks casi idénticos**. Antes de cambiar de J2K a Yōkai, Rokku, Hayai o Reikai, comprueba tres cosas concretas: si hay una release estable publicada en los últimos seis meses, si el proyecto documenta cómo importar tu copia de seguridad anterior, y si ofrece alguna función real que realmente te falte (como soporte de novelas o agrupación multi-fuente).

**TachiyomiJ2K (Jays2Kings)** · https://github.com/Jays2Kings/tachiyomiJ2K · ★5.438 · versión v1.8.1 (2026-08-15) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; en el grafo de GitHub figura como fork histórico de `starfish23/mangafeed`. Release `v1.8.1` de agosto de 2026 y push el 31 de diciembre de 2026. Su README describe la relación con Tachiyomi y Mihon.

**TachiyomiJ2K (cuong-tran)** · https://github.com/cuong-tran/tachiyomiJ2K · ★10 · versión sin release ni tags visibles (2026-12-31) · push 2024-08-15 · licencia Apache-2.0 · descripción citada: sin descripción en su casa · notas de la casa: sin archivar, pero **sin desarrollo activo** (push 2024-08-15, sin releases ni tags). Su README indica textualmente que no tiene desarrollo y redirige a Komikku. Se mantiene como ficha de advertencia histórica.

**Yōkai** · https://github.com/null2264/yokai · ★1.943 · versión v1.10.2 (2026-09-23) · push 2026-12-14 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; continuación destacada de la línea visual J2K con casi dos mil estrellas y actividad hasta diciembre de 2026. Si usas un fork aún más pequeño de esta familia, revisa primero si Yōkai ya cubre tu necesidad.

**Rokku** · https://github.com/rokku-app/rokku · ★78 · versión v1.9.1 (2026-12-16) · push 2026-12-30 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android. Fork of Yōkai/TachiyomiJ2K/Mihon» · notas de la casa: activo y sin archivar; fork directo en GitHub de `null2264/yokai`. Su descripción cita expresamente linaje Yōkai/TachiyomiJ2K/Mihon. Muy activo al cierre de diciembre de 2026, aunque de comunidad pequeña.

**Reikai** · https://github.com/unseensnick/Reikai · ★56 · versión v0.5.2 (2026-12-24) · push 2026-12-27 · licencia Apache-2.0 · descripción citada: «One library for manga and light novels. A free and open source reader for Android, built on Mihon, with multi-source grouping and merge.» · notas de la casa: activo y sin archivar; declarado como construido sobre Mihon (`fork: false` en GitHub) con foco en biblioteca unificada para manga y novelas ligeras. Proyecto joven (`v0.5.2`), adecuado para pruebas con copia de seguridad aparte.

**Hayai** · https://github.com/HayaiApp/hayai · ★51 · versión tag v1.13.0 (2026-04-10, sin nueva release estable en repo principal) · push 2026-10-03 · licencia Apache-2.0 · descripción citada: «Hayai is a TachiyomiJ2K-based Android manga and light-novel reader with TachiyomiSY adult-source support and a Tsundoku-derived novel reader.» · notas de la casa: activo en código (`push 2026-10-03`) pero **sin release estable nueva** según su propio README, que remite compilaciones *nightly* a un repositorio separado con `applicationId` distinto. Lee con cuidado su aviso de migración antes de probarlo.

**TachiyomiS97** · https://github.com/Saud-97/TachiyomiS97 · ★126 · versión v1.7.5 (2026-07-17) · push 2026-08-01 · licencia Apache-2.0 · descripción citada: «Free and open source manga reader for Android. A faster version of Tachiyomi» · notas de la casa: activo y sin archivar; fork directo de `Jays2Kings/tachiyomiJ2K`. Sin pushes nuevos desde el 1 de agosto de 2026 tras `v1.7.5`; conviene comprobar si retoma ritmo antes de adoptarlo.

**TachiyomiDNP** · https://github.com/theordinaryguy23/TachiyomiDNP · ★6 · versión v2.0.1 (2026-12-30) · push 2026-12-30 · licencia Apache-2.0 · descripción citada: «TachiyomiDNP Android - Free and open source manga reader for Android, based on TachiyomiJ2K» · notas de la casa: activo y sin archivar; derivado muy pequeño que declara basarse en TachiyomiJ2K (`fork: false` en GitHub). Actividad reciente en diciembre de 2026 (`v2.0.1`), pero con apenas 6 estrellas: útil para seguimiento documental, prematuro para migrar una biblioteca grande.

*Nota sobre ruta desaparecida:* el repositorio `Zykrave/Nekoumy`, citado en inventarios históricos de la rama J2K, devolvió **HTTP 404** el 31 de diciembre de 2026. No se inventa ni se enlaza una dirección alternativa no verificada.

## Rama Aniyomi y la familia de anime y seguimiento

Aquí aparece uno de los hallazgos más importantes de toda la revisión del 31 de diciembre de 2026: **el repositorio oficial `aniyomiorg/aniyomi` está archivado** (`archived: true`), congelado en la versión `v0.18.2.1` con último push del 14 de septiembre de 2026. Muchas listas compartidas en redes siguen recomendándolo como la opción principal vigente sin advertir que su árbol central ya quedó en modo solo lectura.

A partir de Aniyomi (que a su vez se declara basado en Tachiyomi/Mihon) se abren **dos caminos** muy distintos para el lector:

- **Rama «anime puro» (quitarse el manga de encima).** Quien solo quiere reproducir series y video sin cargar con funciones de lector de viñetas creó clientes dedicados. **Animiru** es fork directo de `aniyomiorg/aniyomi` en GitHub (`v0.20.1.2`, licencia **`GPL-3.0`** —un cambio clave respecto a la `Apache-2.0` de Aniyomi—). **Anikku** (alojado en la misma organización `komikku-app`) también declara basarse en Aniyomi bajo **`GPL-3.0`**, y cerró diciembre de 2026 con `v0.2.1` y push el día 31.
- **Rama híbrida (mantener anime, manga y en algunos casos novelas).** **Animetail** (fork directo de Aniyomi, `Apache-2.0`) y **Tadami-Aniyomi-fork** (`andarcanum/Tadami-Aniyomi-fork`, fork directo de Aniyomi, `Apache-2.0`, que añade soporte para novelas/ranobe) continúan recibiendo commits y releases en diciembre de 2026. **Ojo con la homonimia**: existe otro repositorio llamado `tadamiorg/tadami` que es un prototipo de aprendizaje inspirado en Tachiyomi, **sin archivo de licencia** en la raíz y con menos actividad. No son el mismo proyecto aunque compartan nombre.

### La familia de seguimiento Saikou → Dantotsu → Dartotsu y la licencia UPL

Más allá del árbol directo de Aniyomi vive una familia paralela centrada en el seguimiento con AniList/MyAnimeList y experiencia multimedia: **Dantotsu**, **Dartotsu** y **ReDantotsu**. Al consultar la API de GitHub, los tres devolvieron `NOASSERTION` en el campo de licencia. En lugar de repetir «sin licencia» o «GPL-3.0» por costumbre, abrimos directamente el archivo `LICENSE.md` de los tres repositorios: **todos declaran la `Unabandon Public License (UPL)`**, un texto personalizado que parte de GPLv3 y añade obligaciones para mantener el código fuente público de derivados. En esta casa eso se anota literalmente tal como aparece en la fuente, sin ofrecer interpretación jurídica.

Y de nuevo el estado real manda sobre el recuerdo: **`AsrOfficialDev/ReDantotsu` está archivado** (`archived: true`, push `2026-08-18`), mientras **`aayush2622/Dartotsu`** (multiplataforma, `v1.2.2`, push `2026-12-31`) e **`itsmechinmoy/Dantotsu`** (`v3.2.2+aad349c`, push `2026-12-30`) siguen activos. Además, tanto Dantotsu como ReDantotsu mencionan en sus propios archivos `privacy_policy.md` el uso de Firebase Crashlytics para reportes de fallo: un dato de transparencia útil para quien evalúa privacidad en el teléfono.

*Nota de frontera editorial:* el cliente **AniZen** (solo anime/video) y **ShinKu** (solo manga/cómic/imagen) pertenecen a la **Publicación 17** de esta casa y no se re-evalúan aquí como si fueran novedades de esta rama.

**Aniyomi (oficial)** · https://github.com/aniyomiorg/aniyomi · ★7.929 · versión v0.18.2.1 (2026-09-14) · push 2026-09-14 · licencia Apache-2.0 · descripción citada: «An app for manga and anime» · notas de la casa: **archivado (`archived: true`)** desde el 14 de septiembre de 2026 (`v0.18.2.1`). Su README declara haber nacido basado en Tachiyomi/Mihon. Se conserva como referencia genealógica obligatoria; no conviene iniciar instalaciones nuevas sobre un árbol congelado.

**Animiru** · https://github.com/animiruorg/Animiru · ★974 · versión v0.20.1.2 (2026-11-18) · push 2026-12-28 · licencia GPL-3.0 · descripción citada: «video player and library manager» · notas de la casa: activo y sin archivar; fork directo de `aniyomiorg/aniyomi` orientado exclusivamente a video y gestión de biblioteca (sin manga). Ojo al cambio de licencia respecto al padre: `GPL-3.0` frente a `Apache-2.0`.

**Anikku** · https://github.com/komikku-app/anikku · ★1.224 · versión v0.2.1 (2026-12-28) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «Free and open source anime watcher for Android» · notas de la casa: activo y sin archivar; alojado bajo `komikku-app`, su README declara basarse en Aniyomi (`fork: false` en grafo) como reproductor dedicado a anime/video. Licencia `GPL-3.0` y push el 31 de diciembre de 2026.

**Animetail** · https://github.com/Animetailapp/Animetail · ★652 · versión v0.20.4.0 (2026-08-05) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Official fork of Aniyomi» · notas de la casa: activo y sin archivar; fork directo de `aniyomiorg/aniyomi` con licencia `Apache-2.0` que conserva el enfoque combinado de manga y anime. Release estable `v0.20.4.0` de agosto de 2026 con push hasta el 31 de diciembre de 2026.

**Tadami (fork de Aniyomi)** · https://github.com/andarcanum/Tadami-Aniyomi-fork · ★325 · versión v0.73-Rewind (2026-12-27) · push 2026-12-27 · licencia Apache-2.0 · descripción citada: «An app for manga, anime and ranobe» · notas de la casa: activo y sin archivar; fork directo de `aniyomiorg/aniyomi` bajo `Apache-2.0` que reúne anime, manga y novela ligera (`ranobe`). No confundir con `tadamiorg/tadami`.

**Tadami (tadamiorg, prototipo)** · https://github.com/tadamiorg/tadami · ★63 · versión v1.17.0 (2026-10-30) · push 2026-11-12 · licencia sin licencia detectada (no hay archivo LICENSE en raíz) · descripción citada: sin descripción en su casa · notas de la casa: activo en código (`push 2026-11-12`), pero su README avisa explícitamente que es un proyecto de aprendizaje inspirado en Tachiyomi, no apto para producción. Tampoco tiene archivo de licencia en la raíz del repo. Se incluye aquí para evitar confusiones por homonimia con `andarcanum/Tadami-Aniyomi-fork`.

**Dartotsu** · https://github.com/aayush2622/Dartotsu · ★615 · versión v1.2.2 (2026-11-24) · push 2026-12-31 · licencia Unabandon Public License (UPL) en `LICENSE.md` (API: `NOASSERTION`) · descripción citada: «A multiplatform tracking client based on Dantotsu» · notas de la casa: activo y sin archivar; cliente multiplataforma de seguimiento y biblioteca basado en la línea Dantotsu. Verifica qué módulos o conectores externos usas y recuerda que UPL es una licencia personalizada basada en GPLv3, no una SPDX estándar.

**Dantotsu** · https://github.com/itsmechinmoy/Dantotsu · ★118 · versión v3.2.2+aad349c (2026-12-25) · push 2026-12-30 · licencia Unabandon Public License (UPL) en `LICENSE.md` (API: `NOASSERTION`) · descripción citada: «Anilist client based on Saikou» · notas de la casa: activo y sin archivar; su descripción declara basarse en Saikou. Su política de privacidad en el propio repositorio declara uso de Firebase Crashlytics (actualizada en diciembre de 2026).

**ReDantotsu** · https://github.com/AsrOfficialDev/ReDantotsu · ★155 · versión v1.0.7 (2026-06-26) · push 2026-08-18 · licencia Unabandon Public License (UPL) en `LICENSE.md` (API: `NOASSERTION`) · descripción citada: «ReDantotsu is a Remake version of the original Dantotsu app. It is built on a foundation that has been tested and works well. ReDantotsu features a new user interface, MyAnimeList rating integration, Liquid Glass theme, etc. This is the best way to keep track of your anime and your manga.» · notas de la casa: **archivado (`archived: true`)** con último push del 18 de agosto de 2026 (`v1.0.7`). Su línea editorial pasa a ser referencia histórica; quienes exploren esta familia deben mirar hacia las ramas activas declaradas.

## Árbol vecino: de Kotatsu archivado a Kotatsu-Redo, Futon, Usagi, Kototoro y Kaisoku

El segundo gran linaje histórico de Android no desciende de Tachiyomi ni de Mihon: es el **árbol de Kotatsu**. Su propuesta técnica original era distinta —integrar una biblioteca de parsers propios dentro de la experiencia de lectura— y su desenlace a finales de 2025 ofrece una lección inolvidable sobre el riesgo de concentrar código y fuentes en una sola casa.

Al abrir hoy `KotatsuApp/Kotatsu` se comprueba que el repositorio está **archivado (`archived: true`)**, sin releases formales publicadas en la página principal de Releases (solo el tag `v9.4.1` del 3 de noviembre de 2025, push 4 de noviembre de 2025). En la cabecera de su README, el equipo explica abiertamente la decisión de cerrar el proyecto y terminar el soporte ante presiones legales de Kakao Entertainment Corp y la entonces próxima política de verificación de sideloading de Google.

De ese tronco archivado brotaron cinco proyectos vivos que al 31 de diciembre de 2026 mantienen caminos muy distintos:

- **Kotatsu-Redo** es el continuador directo más cercano en estructura y nombre (`fork: true` de `KotatsuApp/Kotatsu`, licencia `GPL-3.0`, release `9.9.2` del 19 de diciembre de 2026).
- **Futon** también figura como fork directo de `KotatsuApp/Kotatsu` (`GPL-3.0`, `v10.0` del 5 de diciembre de 2026), pero amplía el alcance hacia lectura de manga **y novelas ligeras**.
- **Usagi** (`UsagiApp/Usagi`) se mantiene vivo bajo `GPL-3.0` (`v1.2` de octubre de 2026, push 30 de diciembre de 2026), con `fork: false` en el grafo de GitHub y soporte desde Android 5.0+. Es una de las alternativas más ligeras del barrio vecino.
- **Kototoro** (`Kototoro-app/Kototoro`) dio un salto mayor: su licencia es **`Apache-2.0`** (distinta de la `GPL-3.0` de Kotatsu), reescribe su enfoque como app Compose-first y agrupa manga, novelas y video en una misma aplicación, además de mencionar OCR local y traducción automática. Cerró 2026 con `v2.8.5` publicada el mismo 31 de diciembre.
- **Kaisoku** (`glitch-228/Kaisoku`) es fork directo de `KotatsuApp/Kotatsu` (`GPL-3.0`, `v9.8.8`), pero merece leer su propia advertencia en la primera línea del README: se presenta honestamente como un proyecto mantenido mediante *vibecode* sin garantía de estabilidad completa.

La regla práctica de la casa para todo este árbol vecino es clara: **no mezcles copias de seguridad ni promesas de compatibilidad con Mihon**. Aunque algunas apps modernas aceptan extensiones compatibles o formatos de migración, se trata de arquitecturas distintas. Y si una app incluye fuentes integradas o conectores propios, recuerda que la disponibilidad real de sitios externos cambia a diario y no la garantiza ninguna publicación de La Bandita.

**Kotatsu (oficial)** · https://github.com/KotatsuApp/Kotatsu · ★9.018 · versión tag v9.4.1 (2025-11-03) · push 2025-11-04 · licencia GPL-3.0 · descripción citada: «Manga reader for Android» · notas de la casa: **archivado (`archived: true`)**; sin entrada en `/releases/latest`, último tag visible `v9.4.1` (2025-11-03) y push `2025-11-04`. Su README explica el cierre ante acciones legales y cambios de políticas de distribución en Android. Base histórica de todo el árbol vecino.

**Kotatsu-Redo** · https://github.com/Kotatsu-Redo/Kotatsu-Redo · ★1.195 · versión 9.9.2 (2026-12-19) · push 2026-12-26 · licencia GPL-3.0 · descripción citada: «Manga reader for Android» · notas de la casa: activo y sin archivar; fork directo en GitHub de `KotatsuApp/Kotatsu`, bajo `GPL-3.0`. Es el sucesor comunitario más cercano a la línea clásica de Kotatsu. La publicación no valida el funcionamiento ni la legalidad de fuentes externas anunciadas en su README.

**Futon** · https://github.com/AppFuton/Futon · ★531 · versión v10.0 (2026-12-05) · push 2026-12-29 · licencia GPL-3.0 · descripción citada: «Manga and novel reader for Android» · notas de la casa: activo y sin archivar; fork directo de `KotatsuApp/Kotatsu` bajo `GPL-3.0`. Suma lectura de novela ligera al esquema de manga. Release mayor `v10.0` del 5 de diciembre de 2026 y push el 29 de diciembre de 2026.

**Usagi** · https://github.com/UsagiApp/Usagi · ★325 · versión v1.2 (2026-10-03) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Just a simple, free and open-source manga reader for Android 5.0+» · notas de la casa: activo y sin archivar; `fork: false` en GitHub aunque forma parte funcional del árbol vecino heredero de Kotatsu/Yukimi. Licencia `GPL-3.0`, soporte amplio (Android 5.0+ según README) y actividad hasta el 30 de diciembre de 2026.

**Kototoro** · https://github.com/Kototoro-app/Kototoro · ★803 · versión v2.8.5 (2026-12-31) · push 2026-12-31 · licencia Apache-2.0 · descripción citada: «Manga, Novel, and Video reader for Android» · notas de la casa: activo y sin archivar; cambio notable de licencia a `Apache-2.0` (`fork: false` en GitHub). Proyecto Compose-first que integra manga, novelas y video; anuncia OCR local y traducción automática. Release `v2.8.5` el mismo 31 de diciembre de 2026. No se probó su migración desde `v2.3` ni su rendimiento real en móvil.

**Kaisoku** · https://github.com/glitch-228/Kaisoku · ★66 · versión v9.8.8 (2026-12-30) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Manga reader for Android» · notas de la casa: activo y sin archivar; fork directo de `KotatsuApp/Kotatsu` bajo `GPL-3.0`. Su README incluye un aviso frontal de que está mantenido por *vibecode* y sin garantía de estabilidad total: pruébalo solo con bibliotecas de ensayo.

## Ramas nuevas e inmersión: DropSauce, Miyorare y Chimahon

En la frontera entre los dos grandes árboles —Mihon y Kotatsu— nacieron durante 2026 proyectos pequeños que mezclan ideas de ambas casas o persiguen objetivos muy específicos. Son exactamente los casos donde más fácil es dejarse llevar por el diseño bonito del README sin revisar madurez ni alcance:

- **DropSauce** (`HuzaifaKhalid1311/DropSauce`) apuesta por una interfaz moderna (Material 3 Expressive) para leer cómic y novela ligera, y anuncia compatibilidad tanto con extensiones estilo Mihon como con plugins estilo LNReader. Al corte va por `v1.3.0` (28 de diciembre de 2026) bajo `GPL-3.0`.
- **Miyorare** (`Noirero/Miyorare`) es un ejemplo cristalino de **linaje cruzado documentado**: su propia descripción oficial dice que es un fork de DropSauce basado en Kotatsu, ajustado al gusto de su autor (`v1.4.33`, push 31 de diciembre de 2026, `GPL-3.0`). Con 29 estrellas, es una obra personal muy activa pero dependiente de un único mantenedor.
- **Chimahon** (`Chimahon/chimahon`) no intenta ser solo un visor más cómodo: apunta a la **inmersión y aprendizaje de idiomas** (principalmente japonés). Combina una base declarada en Mihon con búsqueda de diccionario integrada (Yomitan), soporte Mokuro para texto seleccionable en manga/anime, lectura de novelas EPUB y creación de tarjetas de estudio para Anki (`v2.6.1` del 27 de diciembre de 2026, `GPL-3.0`).

*Nota sobre una ruta perdida en la frontera multi-plataforma:* el repositorio `kodjodevf/mangayomi`, citado en numerosos inventarios de 2026 como lector multiplataforma en Flutter, devolvió **HTTP 404** el 31 de diciembre de 2026. En la búsqueda de GitHub aparecen forks y repositorios comunitarios más pequeños (como `DattatreyaReddy/mangayomi` o `01826B/mangayomi-glitch`) y repositorios de extensiones, pero al no existir un relevo único oficial confirmado desde la cuenta original, **esta guía no designa a ninguno como sucesor oficial** y solo registra el hecho del 404.

**DropSauce** · https://github.com/HuzaifaKhalid1311/DropSauce · ★317 · versión v1.3.0 (2026-12-28) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «A comic and novel reading app designed with Material Expressive that works with a wide range of extensions» · notas de la casa: activo y sin archivar; `fork: false` en GitHub. Propone leer cómics y novelas en una interfaz Material 3 Expressive y anuncia soporte para extensiones de Mihon y LNReader. Buena actividad al cierre de diciembre de 2026; conviene comprobar compatibilidad concreta antes de migrar.

**Miyorare** · https://github.com/Noirero/Miyorare · ★29 · versión v1.4.33 (2026-12-22) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «A comic/novel reader forked DropSauce - based on Kotatsu, built to my own taste, feature requests welcome.» · notas de la casa: activo y sin archivar; su descripción documenta un linaje cruzado («forked DropSauce - based on Kotatsu»). Licencia `GPL-3.0` y ritmo de publicación muy alto (`v1.4.33`, push 2026-12-31), pero con comunidad muy pequeña (29 estrellas): mantén siempre exportación externa si lo usas.

**Chimahon** · https://github.com/Chimahon/chimahon · ★298 · versión v2.6.1 (2026-12-27) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Mihon immersion fork with native dictionary lookup (Yomitan), Mokuro manga and anime support, Novel EPUB reader, and instant Anki card mining.» · notas de la casa: activo y sin archivar; su README declara ser un fork de Mihon orientado a inmersión lingüística (Yomitan, Mokuro, EPUB y tarjetas Anki). Licencia `GPL-3.0` distinta de la `Apache-2.0` de Mihon. Muy especializado y útil para estudiantes; no se probó aquí la integración con Anki ni con diccionarios.

## La sala de las novelas: LNReader, LightNovelReader, ranobe, bunori, NoveLA y vecinos

El mundo de las novelas ligeras y novelas web en Android tuvo durante años un desarrollo más silencioso que el del manga, pero en 2026 muestra una vitalidad sorprendente —y también una diversidad de licencias que conviene leer antes de copiar o derivar nada: **`MIT`**, **`Apache-2.0`**, **`Unlicense`**, **`GPL-3.0`** y **`GPL-2.0`**.

Las novelas no son páginas de imagen: son texto fluido que permite cambiar tipografía, tamaño, lectura en voz alta (TTS), exportación a EPUB y traducción asistida. Por eso aquí el criterio de decisión cambia ligeramente respecto al manga: **importa muchísimo si la aplicación exporta tus libros o capítulos en un formato estándar como EPUB**, para que tu biblioteca sobreviva aunque un conector web se rompa o la app deje de mantenerse.

En esta sala conviven siete referencias verificadas el 31 de diciembre de 2026:

- **LNReader** (`lnreader/lnreader`) es la referencia clásica del segmento bajo licencia **`MIT`**. Su README indica que se inspiró en Tachiyomi (no es un fork de código). Publicó `v2.1.5` el 6 de diciembre de 2026 y tuvo push el 31 de diciembre. *(El repositorio separado de plugins `LNReader/lnreader-plugins` se analizó como catálogo de procedencia en la Publicación 20.)*
- **LightNovelReader** (`dmzz-yyhyy/LightNovelReader`) es un lector moderno basado en Jetpack Compose bajo **`Apache-2.0`**, con enfoque fuerte en comunidad sinófona, exportación EPUB, estilos personalizados y recordatorios de actualización (`1.2.4`, push 29 de diciembre de 2026).
- **ranobe** (`ranobe-org/ranobe`) destaca por su sencillez y por usar licencia **`Unlicense`** (`v0.0.20`, push 15 de noviembre de 2026). Es pequeño pero constante en su diseño extensible.
- **bunori** (`bunoriapp/bunori`) apuesta por el ciclo completo: leer, organizar, descargar y exportar novelas ligeras bajo **`GPL-3.0`** (`v2.0.5` el 30 de diciembre de 2026).
- **NoveLA** (`HnDK0/NoveLA`) cubre novelas web, ligeras, *ranobe*, *webtoons* y archivos locales EPUB/FB2, e incluye TTS y funciones de traducción automática declaradas en su descripción (`v1.6.1`, push 27 de diciembre de 2026, `GPL-3.0`). Como advertencia prudente de la casa: si una app promete traducción por API externa (como Google o Gemini), revisa qué texto y qué claves propias salen del dispositivo antes de activarla.
- **Novery** (`1Finn2me/Novery`) ofrece lectura offline y TTS bajo `GPL-3.0`, pero su último push y release (`v1.0.2`) datan del **3 de mayo de 2026**: casi ocho meses de quietud al corte, que conviene vigilar antes de elegirlo para una migración nueva.
- **Wenku8 Android** (`MewX/light-novel-library_Wenku8_Android`) es un veterano histórico iniciado en 2014 bajo **`GPL-2.0`** centrado en Wenku8.com, y muestra con crudeza lo frágil que es depender de APIs ajenas: su propia descripción explica que tuvo que montar un relé intermedio para mitigar abusos y cortes de la API del sitio.

**LNReader** · https://github.com/lnreader/lnreader · ★3.090 · versión v2.1.5 (2026-12-06) · push 2026-12-31 · licencia MIT · descripción citada: «Light novel reader for Android.» · notas de la casa: activo y sin archivar; la API normaliza la ruta en minúsculas (`lnreader/lnreader`). Licencia `MIT`. Inspirado en Tachiyomi según su README (no fork de código). Referencia consolidada para novelas ligeras; plugins documentados aparte en la Publicación 20.

**LightNovelReader** · https://github.com/dmzz-yyhyy/LightNovelReader · ★2.442 · versión 1.2.4 (2026-10-16) · push 2026-12-29 · licencia Apache-2.0 · descripción citada: «一款基于Compose的多数据源轻小说阅读器。支持epub导出，自定义背景样式，本地书架和更新提醒等功能。» · notas de la casa: activo y sin archivar; arquitectura Compose, licencia `Apache-2.0`. Anuncia exportación EPUB y estantería local en su descripción (en chino). Casi dos mil quinientas estrellas y push el 29 de diciembre de 2026.

**ranobe** · https://github.com/ranobe-org/ranobe · ★274 · versión v0.0.20 (2026-10-26) · push 2026-11-15 · licencia Unlicense · descripción citada: «A simple extensible light novel reader» · notas de la casa: activo y sin archivar; licencia `Unlicense` (dominio público declarado). Proyecto minimalista y extensible en fase `0.0.x` (`v0.0.20`). Verifica el idioma de sus conectores antes de adoptarlo para lectura en español.

**bunori** · https://github.com/bunoriapp/bunori · ★52 · versión v2.0.5 (2026-12-30) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Read, Manage, Download & Export Light Novels, all in one Android app.» · notas de la casa: activo y sin archivar; licencia `GPL-3.0`. Enfocado en leer, gestionar, descargar y exportar novelas ligeras (`v2.0.5` del 30 de diciembre de 2026). Comunidad pequeña (52 estrellas): prueba su exportación EPUB con un libro de ensayo.

**NoveLA** · https://github.com/HnDK0/NoveLA · ★128 · versión v1.6.1 (2026-09-24) · push 2026-12-27 · licencia GPL-3.0 · descripción citada: «Free Android reader for web novels, light novels, ranobe, webtoons & EPUB, FB2. 25+ sources, built-in Google/Gemini translator, TTS, offline reading, Cloudflare bypass. Alternative to LNReader & NovelDokusha.» · notas de la casa: activo y sin archivar; licencia `GPL-3.0`. Soporta archivos locales EPUB y FB2 además de funciones declaradas de traducción y TTS. Aviso honesto: esta guía no evalúa el comportamiento ni la legalidad de sus mecanismos de evasión de Cloudflare ni de sus traductores externos.

**Novery** · https://github.com/1Finn2me/Novery · ★66 · versión v1.0.2 (2026-05-03) · push 2026-05-03 · licencia GPL-3.0 · descripción citada: «A modern Android novel reader with multi-source support, TTS, and offline reading» · notas de la casa: sin archivar, pero **sin actividad nueva desde el 3 de mayo de 2026** (`v1.0.2`). Útil como referencia comparativa; si buscas mantenimiento muy reciente, contrasta con LNReader, bunori o NoveLA.

**Wenku8 Android** · https://github.com/MewX/light-novel-library_Wenku8_Android · ★4.173 · versión v2.3.2 (2026-12-13) · push 2026-12-28 · licencia GPL-2.0 · descripción citada: «轻小说文库 (Wenku8.com) 安卓版第三方公益App，始于2014年的初版Material Design风格、非盈利、Play Store上安装包最小的轻小说阅读器 (light novel reader)。目前网站的API由于被大量滥用，已更新成我自己架的 Cloudflare Worker API 中继节点，不然的话网站关闭API就全军覆没了。» · notas de la casa: activo y sin archivar; licencia `GPL-2.0`. Veterano iniciado en 2014 dedicado a un sitio específico (Wenku8.com). Su descripción advierte sobre la dependencia de un relé intermedio ante cambios de la API remota: gran lección sobre fragilidad de clientes atados a una sola web.

## Del bolsillo al papel electrónico: Rakuyomi, KCC e Ichaival

Muchos lectores no terminan en la pantalla OLED del teléfono: quieren leer tomos largos sin cansar la vista en un lector de tinta electrónica (Kindle, Kobo u otros equipos compatibles con KOReader) o conectarse desde Android a una biblioteca propia que duerme en casa. En el puente entre el teléfono y el papel digital aparecieron tres herramientas clave —y una corrección de estado muy necesaria al 31 de diciembre de 2026:

1. **Rakuyomi (`hanatsumi/rakuyomi`) está archivado.** En borradores antiguos circulaba otra dirección (`tachibana-shin/rakuyomi`) que hoy devuelve **HTTP 404**. El repositorio real localizado en GitHub es `hanatsumi/rakuyomi`, que aparece **`archived: true`** con release `v1.22.2` del 22 de junio de 2025 y último push del 5 de enero de 2026 bajo `AGPL-3.0`. Mientras tanto, existe una aplicación compañera muy pequeña y activa para Android llamada **Rakuyomi Bridge** (`yuuki-kagura/rakuyomi_bridge`, `v3.0.1` del 15 de noviembre de 2026, `AGPL-3.0`), y en la búsqueda de GitHub aparecen plugins derivados independientes como `evanspn/bobo-koreader`. Esta guía distingue con claridad el plugin original archivado del ecosistema comunitario que lo rodea.
2. **KCC (Kindle Comic Converter)** sigue siendo el pilar clásico para convertir tus propios archivos de cómic y manga (por ejemplo CBZ/CBR o carpetas de imágenes) al formato y resolución exactos de tu lector de tinta electrónica. Es software activo bajo licencia **`ISC`**, con `v13.0.4` publicada el 22 de noviembre de 2026 y push el 30 de diciembre de 2026. No depende de servidores ni extensiones web: trabaja sobre archivos que ya son tuyos.
3. **Ichaival** es un cliente Android de código abierto (`GPL-3.0`) para **LANraragi**, un servidor doméstico orientado a gestionar archivos locales de manga y doujinshi. Representa el modelo opuesto al de las extensiones efímeras: tú curas tu propia colección en tu equipo de casa y el teléfono solo actúa como ventana de lectura (`v1.11.0`, push 24 de noviembre de 2026).

**Rakuyomi (hanatsumi)** · https://github.com/hanatsumi/rakuyomi · ★510 · versión v1.22.2 (2025-06-22) · push 2026-01-05 · licencia AGPL-3.0 · descripción citada: «A manga reader plugin for KOReader.» · notas de la casa: **archivado (`archived: true`)**; última release `v1.22.2` (2025-06-22) y último push `2026-01-05`. Licencia `AGPL-3.0`. La dirección histórica `tachibana-shin/rakuyomi` devuelve HTTP 404 al corte. Conservar como referencia histórica del plugin de manga para KOReader.

**Rakuyomi Bridge** · https://github.com/yuuki-kagura/rakuyomi_bridge · ★4 · versión v3.0.1 (2026-11-15) · push 2026-11-15 · licencia AGPL-3.0 · descripción citada: «Android companion app for RakuYomi (KOReader manga reader plugin)» · notas de la casa: activo y sin archivar; app compañera para Android orientada a RakuYomi (`v3.0.1`, push `2026-11-15`, `AGPL-3.0`). Proyecto muy pequeño (4 estrellas): revísalo como complemento experimental y no como reemplazo total de un plugin archivado.

**KCC (Kindle Comic Converter)** · https://github.com/ciromattia/kcc · ★6.278 · versión v13.0.4 (2026-11-22) · push 2026-12-30 · licencia ISC · descripción citada: «KCC (a.k.a. Kindle Comic Converter) is a comic and manga converter for ebook readers.» · notas de la casa: activo y sin archivar; licencia `ISC`. Conversor de escritorio para preparar archivos propios de cómic y manga hacia e-readers. Muy activo al corte (`v13.0.4` de noviembre de 2026, push el 30 de diciembre de 2026). No se ejecutaron conversiones ni se midió calidad visual en un Kindle o Kobo físico.

**Ichaival** · https://github.com/Utazukin/Ichaival · ★222 · versión v1.11.0 (2026-08-26) · push 2026-11-24 · licencia GPL-3.0 · descripción citada: «Android client for the LANraragi manga/doujinshi web manager.» · notas de la casa: activo y sin archivar; licencia `GPL-3.0`. Cliente Android para el servidor doméstico LANraragi. Útil si quieres mantener una colección local ordenada en casa y leerla desde el móvil sin depender de conectores de terceros. No se desplegó servidor LANraragi en esta revisión.

## Cómo elegir y migrar tu biblioteca sin perder capítulos ni progreso

Con cuarenta y cinco fichas sobre la mesa, la tentación es coleccionar iconos en la pantalla de inicio. No hace falta. En la vida real casi todo el mundo resuelve su lectura con **una sola aplicación principal** (más un conversor o cliente de servidor si tiene e-reader o colección en casa). Este recorrido corto te ayuda a decidir con calma y a migrar sin quemar puentes:

### Paso 1 · Identifica qué estás leyendo realmente

- **Solo manga, cómic o webtoon:** quédate dentro del tronco Mihon (`Mihon`, `Komikku`, `TachiyomiSY`, `Yōkai` o `Neko` si solo usas MangaDex) o dentro del árbol vecino (`Kotatsu-Redo` o `Usagi`).
- **Solo anime o video:** recuerda las opciones activas tras el archivado de Aniyomi (`Animiru` o `Anikku`), y contrasta con la **Publicación 17** si te interesa evaluar AniZen.
- **Manga + anime o manga + novelas en una sola app:** evalúa los híbridos activos (`Animetail` o `Tadami-Aniyomi-fork` en la rama Aniyomi; `Kototoro` o `Futon` en el árbol vecino; `DropSauce` o `Reikai` en la frontera nueva). Ten presente que unir más formatos también aumenta la superficie de fallos.
- **Solo novelas ligeras o web:** prioriza lectores dedicados con exportación EPUB (`LNReader`, `LightNovelReader`, `bunori` o `NoveLA`).
- **Colección propia y tinta electrónica:** usa `KCC` para preparar tus CBZ/EPUB locales, o `Suwayomi-Server` / `LANraragi` + `Ichaival` si mantienes un servidor en casa.

### Paso 2 · Comprueba cuatro datos antes de cambiar de app

1. **Estado del repositorio:** evita iniciar migraciones hacia `Aniyomi`, `Kotatsu`, `ReDantotsu`, `Rakuyomi (hanatsumi)` o `cuong-tran/tachiyomiJ2K`.
2. **Licencia y transparencia:** si ves `NOASSERTION`, abre `LICENSE.md` (por ejemplo `UPL` en Dantotsu/Dartotsu). Si ves ausencia de licencia (`tadamiorg/tadami`), trátalo como prototipo no verificado.
3. **Compatibilidad de copias de seguridad:** dentro de un mismo tronco (por ejemplo de `TachiyomiSY` a `Komikku` o de `Kotatsu` a `Kotatsu-Redo`) suele existir mayor afinidad de formatos de exportación, pero **nunca asumas compatibilidad al cien por cien sin probarla**.
4. **Identificador de paquete y firma:** instalar un fork nuevo nunca reemplaza limpiamente a otro si cambia la firma criptográfica; la regla de procedencia de APKs vive en la **Publicación 20**.

### Paso 3 · La regla de la convivencia temporal

Antes de borrar la app antigua (especialmente si vienes de `Aniyomi` o `Kotatsu` archivados):

1. Exporta **dos copias** de tu biblioteca y progreso (una en el teléfono y otra fuera del teléfono, por cable o con las pautas de la **Publicación 21**).
2. Instala la app candidata **sin desinstalar la antigua**.
3. Importa la copia y revisa al azar al menos diez títulos: capítulos leídos, marcadores, categorías y estado de seguimiento.
4. Convive una semana con ambas instaladas. Solo cuando confirmes que no perdiste listas ni progreso, archiva o retira la app vieja.

### Dos trampas de migración que ya han costado bibliotecas enteras

- **Confundir un cambio de *nombre* con un cambio de *árbol*.** Un lector con nombre parecido puede ser un prototipo distinto (`tadamiorg/tadami` vs `andarcanum/Tadami-Aniyomi-fork`) o un fork experimental (*vibecode* en `Kaisoku`). Lee siempre `owner/repo` completo.
- **Guardar tu único historial en una app atada a un sitio web.** Si una página cae o cambia su política, el cliente muestra errores y puedes perder tus listas si no exportaste una copia legible o una lista externa de títulos (como un archivo JSON, CSV o cuenta de seguimiento).

### Tabla rápida de estado y licencias (corte 31 de diciembre de 2026)

| Proyecto | Familia | Estado | Release o tag visible | Push | Licencia verificada |
|---|---|---|---|---|---|
| Mihon | Tronco Mihon | Activo | v0.21.3 (2026-10-25) | 2026-12-31 | Apache-2.0 |
| TachiyomiSY | Tronco Mihon | Activo | 1.13.2 (2026-07-13) | 2026-12-20 | Apache-2.0 |
| MihonSY | Tronco Mihon | Activo | v1.5.0 (2026-12-31) | 2026-12-31 | Apache-2.0 |
| Komikku | Tronco Mihon | Activo | v1.14.3 (2026-12-28) | 2026-12-28 | Apache-2.0 |
| Neko | Tronco Mihon | Activo | 3.9.1 (2026-12-31) | 2026-12-31 | Apache-2.0 |
| Suwayomi-Server | Servidor indep. | Activo | v2.4.2373 (2026-11-21) | 2026-12-30 | MPL-2.0 |
| SyncYomi | Servidor sync | Activo | v1.9.2 (2026-12-31) | 2026-12-31 | GPL-2.0 |
| Yomihon | Tronco Mihon (OCR) | Activo | v0.5.0 (2026-12-26) | 2026-12-21 | Apache-2.0 |
| TachiyomiJ2K (Jays2Kings) | Rama J2K | Activo | v1.8.1 (2026-08-15) | 2026-12-31 | Apache-2.0 |
| TachiyomiJ2K (cuong-tran) | Rama J2K | Detenido | sin releases/tags | 2024-08-15 | Apache-2.0 |
| Yōkai | Rama J2K | Activo | v1.10.2 (2026-09-23) | 2026-12-14 | Apache-2.0 |
| Rokku | Rama J2K | Activo | v1.9.1 (2026-12-16) | 2026-12-30 | Apache-2.0 |
| Reikai | Híbrido (Mihon) | Activo | v0.5.2 (2026-12-24) | 2026-12-27 | Apache-2.0 |
| Hayai | Híbrido (J2K) | Activo (sin rel. nueva) | tag v1.13.0 (2026-04-10) | 2026-10-03 | Apache-2.0 |
| TachiyomiS97 | Rama J2K | Activo (pausa leve) | v1.7.5 (2026-07-17) | 2026-08-01 | Apache-2.0 |
| TachiyomiDNP | Rama J2K | Activo (muy chico) | v2.0.1 (2026-12-30) | 2026-12-30 | Apache-2.0 |
| Aniyomi | Rama Aniyomi | **Archivado** | v0.18.2.1 (2026-09-14) | 2026-09-14 | Apache-2.0 |
| Animiru | Anime puro | Activo | v0.20.1.2 (2026-11-18) | 2026-12-28 | GPL-3.0 |
| Anikku | Anime puro | Activo | v0.2.1 (2026-12-28) | 2026-12-31 | GPL-3.0 |
| Animetail | Híbrido (Aniyomi) | Activo | v0.20.4.0 (2026-08-05) | 2026-12-31 | Apache-2.0 |
| Tadami (andarcanum) | Híbrido (Aniyomi) | Activo | v0.73-Rewind (2026-12-27) | 2026-12-27 | Apache-2.0 |
| Tadami (tadamiorg) | Prototipo indep. | Activo (prototipo) | v1.17.0 (2026-10-30) | 2026-11-12 | sin archivo LICENSE |
| Dartotsu | Línea Dantotsu | Activo | v1.2.2 (2026-11-24) | 2026-12-31 | UPL (`LICENSE.md`) |
| Dantotsu | Línea Dantotsu | Activo | v3.2.2+aad349c (2026-12-25) | 2026-12-30 | UPL (`LICENSE.md`) |
| ReDantotsu | Línea Dantotsu | **Archivado** | v1.0.7 (2026-06-26) | 2026-08-18 | UPL (`LICENSE.md`) |
| Kotatsu | Árbol Kotatsu | **Archivado** | tag v9.4.1 (2025-11-03) | 2025-11-04 | GPL-3.0 |
| Kotatsu-Redo | Árbol Kotatsu | Activo | 9.9.2 (2026-12-19) | 2026-12-26 | GPL-3.0 |
| Futon | Árbol Kotatsu | Activo | v10.0 (2026-12-05) | 2026-12-29 | GPL-3.0 |
| Usagi | Árbol Kotatsu | Activo | v1.2 (2026-10-03) | 2026-12-30 | GPL-3.0 |
| Kototoro | Árbol Kotatsu | Activo | v2.8.5 (2026-12-31) | 2026-12-31 | Apache-2.0 |
| Kaisoku | Árbol Kotatsu | Activo (*vibecode*) | v9.8.8 (2026-12-30) | 2026-12-30 | GPL-3.0 |
| DropSauce | Frontera nueva | Activo | v1.3.0 (2026-12-28) | 2026-12-30 | GPL-3.0 |
| Miyorare | Frontera nueva | Activo | v1.4.33 (2026-12-22) | 2026-12-31 | GPL-3.0 |
| Chimahon | Inmersión (Mihon) | Activo | v2.6.1 (2026-12-27) | 2026-12-30 | GPL-3.0 |
| LNReader | Novelas | Activo | v2.1.5 (2026-12-06) | 2026-12-31 | MIT |
| LightNovelReader | Novelas | Activo | 1.2.4 (2026-10-16) | 2026-12-29 | Apache-2.0 |
| ranobe | Novelas | Activo | v0.0.20 (2026-10-26) | 2026-11-15 | Unlicense |
| bunori | Novelas | Activo | v2.0.5 (2026-12-30) | 2026-12-30 | GPL-3.0 |
| NoveLA | Novelas | Activo | v1.6.1 (2026-09-24) | 2026-12-27 | GPL-3.0 |
| Novery | Novelas | Sin archivar (quieto) | v1.0.2 (2026-05-03) | 2026-05-03 | GPL-3.0 |
| Wenku8 Android | Novelas | Activo | v2.3.2 (2026-12-13) | 2026-12-28 | GPL-2.0 |
| Rakuyomi (hanatsumi) | E-reader (KOReader) | **Archivado** | v1.22.2 (2025-06-22) | 2026-01-05 | AGPL-3.0 |
| Rakuyomi Bridge | E-reader (Android) | Activo (muy chico) | v3.0.1 (2026-11-15) | 2026-11-15 | AGPL-3.0 |
| KCC | E-reader (desktop) | Activo | v13.0.4 (2026-11-22) | 2026-12-30 | ISC |
| Ichaival | Cliente LANraragi | Activo | v1.11.0 (2026-08-26) | 2026-11-24 | GPL-3.0 |

### Cómo separar el lector de la «fuente de contenido»

Una de las preguntas que más tiempo ahorra es esta: **cuando un capítulo no carga, ¿falló la app o falló la página externa?** En casi todos los casos de lectores extensibles (tronco Mihon, rama Aniyomi, LNReader) o lectores con parsers integrados (árbol Kotatsu), la aplicación funciona como un televisor y la página remota como la estación que transmite. Que el televisor esté encendido no garantiza que la estación siga emitiendo. Por eso **La Bandita nunca promete disponibilidad de títulos ni recomienda sitios no verificados**; esta guía te da el mapa de las aplicaciones y de sus mantenedores, no un catálogo de contenidos.

### Qué significa «compatibilidad de archivos» en la práctica

Aunque dos apps compartan familia, sus copias de seguridad no siempre se leen igual si una añadió categorías propias, soporte de novelas, estadísticas o claves de extensión distintas. El hábito más sano es mantener, además del respaldo nativo de tu lector, un registro sencillo de tus títulos en un formato portátil —por ejemplo, una lista exportada en texto/CSV o un tracker compatible— y, para cómics y novelas que posees localmente, conservar los archivos CBZ, PDF o EPUB en carpetas ordenadas por serie. Así ninguna reestructuración de un fork te deja en cero.

## 🧪 Lo que se probó, ⚖️ Veredicto, 🕳️ Huecos y 🔁 Vigencia

### 🧪 Lo que se probó

El 31 de diciembre de 2026 se ejecutaron consultas directas y documentales mediante `gh api` (API pública autenticada de GitHub) sobre **48 repositorios candidatos** extraídos de la temática de quince entradas históricas del archivo, más **2 repositorios adicionales** encontrados al buscar sustitutos de una ruta 404 (`hanatsumi/rakuyomi` y `yuuki-kagura/rakuyomi_bridge`):

- **Metadatos comprobados por API:** `full_name` (para detectar redirecciones o normalización de mayúsculas, como `LNReader/lnreader` → `lnreader/lnreader`), `stargazers_count`, `archived`, `fork`, `parent.full_name`, `pushed_at`, `license.spdx_id`, `description`, `releases/latest` y, cuando ese endpoint devolvió 404 o vacío, lista de `tags` con fecha del commit asociado.
- **Comprobación de rutas 404:** se confirmó respuesta HTTP 404 para `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy`, y se lanzó una búsqueda en la API de GitHub para localizar posibles ubicaciones alternativas sin suponer sucesores no confirmados.
- **Lectura directa de archivos oficiales:** se leyeron las cabeceras de `README.md` de los proyectos clave para verificar avisos de cierre/archivado (`KotatsuApp/Kotatsu`), redirecciones (`cuong-tran/tachiyomiJ2K` → Komikku), advertencias de estabilidad (`HayaiApp/hayai`, `tadamiorg/tadami`, `glitch-228/Kaisoku`) y declaraciones explícitas de linaje o independencia (`Suwayomi/Suwayomi-Server`, `komikku-app/komikku`, `komikku-app/anikku`, `aniyomiorg/aniyomi`, `Noirero/Miyorare`, `Chimahon/chimahon`, `LNReader/lnreader`).
- **Verificación manual de licencias ambiguas:** ante `NOASSERTION` en `Dartotsu`, `Dantotsu` y `ReDantotsu` se leyó `LICENSE.md`, confirmando en los tres la `Unabandon Public License (UPL)`. En `tadamiorg/tadami` (`license: null`) se comprobó la raíz del repositorio y no había archivo `LICENSE`.
- **Lo que NO se ejecutó:** no se descargaron ni instalaron APKs, no se realizaron builds, no se probaron extensiones ni conectores contra sitios web, no se verificaron firmas criptográficas de binarios, no se ejecutó ninguna migración real de bibliotecas y no se levantaron instancias de `Suwayomi-Server`, `SyncYomi` ni `LANraragi`.

### ⚖️ Veredicto

**Qué se puede afirmar:** al 31 de diciembre de 2026 siguen activos y sin archivar referentes claros en cada familia —Mihon, TachiyomiSY, Komikku, Neko, Yōkai, Rokku, Animiru, Anikku, Animetail, Tadami-Aniyomi-fork, Dartotsu, Dantotsu, Kotatsu-Redo, Futon, Usagi, Kototoro, DropSauce, Miyorare, Chimahon, LNReader, LightNovelReader, bunori, NoveLA, KCC e Ichaival—, mientras que `aniyomiorg/aniyomi`, `KotatsuApp/Kotatsu`, `AsrOfficialDev/ReDantotsu` y `hanatsumi/rakuyomi` están oficialmente archivados, y `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy` devuelven HTTP 404.
**Qué queda como hipótesis o decisión dependiente del caso:** qué lector resulta más cómodo y estable en un teléfono concreto, porque depende de tu versión de Android, del formato que lees y de si mantienes servidor propio o prefieres simplicidad local.
**Qué no se sabe:** no se ha probado el rendimiento real, la compatibilidad exacta de copias de seguridad entre forks cruzados ni la integridad de los binarios descargables en cada Release.

### 🕳️ Huecos declarados

- **Sin pruebas físicas ni builds:** todo el corte es documental y estático; no se instaló ningún APK ni se migró una biblioteca real entre aplicaciones.
- **Rutas 404 y forks menores no resueltos:** no existe confirmación oficial de un único sucesor para `kodjodevf/mangayomi` ni ubicación actual para `Zykrave/Nekoumy`. El fork `nas3ts/mikku` (0 estrellas, sin releases) quedó solo anotado como exclusión documental.
- **Proyectos secundarios citados en borradores antiguos:** algunas notas viejas de archivo nombraban clientes adicionales de escritorio, servidores de libros o utilidades (`Calibre`, `Kavita`, `Komga`, `Aidoku`, `Suwatte`, `Paperback`, `YACReader`, `Thorium`, `FMD2`, `FrankYomik`, `Venera`, `Epigraph`, `Kodex`, `Bokumi`, `Wammy`, `Kiroku`, `Tsuki`, `Foxlations`, `WebnovelReader`, `InvalidDavid/UMA`). Esas líneas merecen su propia revisión dedicada en bloques futuros; aquí se prefirió no inventar ni mezclar estados no verificados hoy.
- **Alcance legal y de contenido:** el texto solo transcribe licencias y avisos publicados por cada proyecto; no constituye asesoría legal (especialmente sobre la `Unabandon Public License` o sobre la legalidad de fuentes externas en cada país).
- **Frontera con piezas hermanas:** el estado de `ShinKu`, `AniZen` y `Project Nox` se consulta en la Publicación 17; los catálogos de extensiones (`Keiyoushi`, `Yuzono`, `LNReader plugins`) en las Publicaciones 13 y 20; y la política de respaldo general en la Publicación 21.

### 🔁 Actualización y vigencia

Medición cerrada el **31 de diciembre de 2026**. En el ecosistema de lectores abiertos los archivados, renombrados, cambios de licencia y desapariciones ocurren sin previo aviso —como demostraron `Aniyomi`, `Kotatsu`, `ReDantotsu` y `Rakuyomi` entre 2025 y 2026—. Conviene volver a consultar el estado del repositorio en GitHub antes de cada migración importante; se sugiere una revisión trimestral o semestral (por ejemplo, junio de 2027) para las ramas más cambiantes. **Esta publicación no incluye vigilancia automática ni alertas futuras.**

## ❓ Preguntas frecuentes

**1. ¿Por qué `Aniyomi` sigue saliendo en recomendaciones si su repositorio está archivado?**
Porque las listas viejas, videos y respuestas de foros no se actualizan automáticamente cuando un mantenedor pulsa «Archive». Al 31 de diciembre de 2026 `aniyomiorg/aniyomi` está en modo solo lectura (`v0.18.2.1`, 14 de septiembre de 2026). Para instalaciones nuevas conviene revisar derivados activos como Animiru, Anikku (si solo buscas video), Animetail o Tadami-Aniyomi-fork.

**2. ¿Cuál es la diferencia real entre `Animiru` y `Anikku` frente a `Animetail`?**
Animiru y Anikku recortaron la parte de lectura de manga para concentrarse en video y anime, y ambos cambiaron su licencia a `GPL-3.0`. Animetail mantiene el enfoque combinado de anime y manga como fork directo de Aniyomi bajo `Apache-2.0`. La elección depende de si quieres una app dedicada solo a video o un reproductor/lector todo en uno.

**3. ¿`Suwayomi-Server` es un fork de `Mihon`?**
No. Aunque ejecuta extensiones compatibles con el ecosistema Mihon/Tachiyomi, su README declara expresamente que es software independiente y **no un fork**. Además usa licencia `MPL-2.0`, distinta de la `Apache-2.0` habitual en Mihon.

**4. ¿Por qué existen dos repositorios llamados `Tadami` y cuál está activo como fork de Aniyomi?**
Son dos proyectos distintos. `andarcanum/Tadami-Aniyomi-fork` es un fork directo de Aniyomi bajo `Apache-2.0` que combina anime, manga y novelas (`v0.73-Rewind`, 27 de diciembre de 2026). En cambio, `tadamiorg/tadami` se presenta en su README como un prototipo de aprendizaje inspirado en Tachiyomi y no tiene archivo `LICENSE` en la raíz. Comprueba siempre `owner/repo` antes de descargar nada.

**5. ¿`Kotatsu` desapareció por completo o se puede seguir usando?**
El repositorio original `KotatsuApp/Kotatsu` está archivado desde noviembre de 2025 (`v9.4.1`) tras los avisos documentados en su README. Si ya lo tienes instalado, exporta tu biblioteca y evalúa migrar a una continuación mantenida como `Kotatsu-Redo`, `Futon` (si también lees novelas), `Usagi` o `Kototoro`, recordando que `Kototoro` cambió de licencia a `Apache-2.0`.

**6. ¿Qué significa el aviso *vibecode* en `Kaisoku`?**
Significa que el propio autor declara en la cabecera del README que el proyecto se mantiene con desarrollo asistido (*vibecode*) y advierte que no garantiza estabilidad completa. Es una señal sana de honestidad documental: puedes probarlo por curiosidad con datos desechables, pero no deberías depender de él como único archivo de tu biblioteca.

**7. ¿Por qué `cuong-tran/tachiyomiJ2K` no tiene releases si todavía aparece en listas de forks?**
Porque quedó detenido desde el 15 de agosto de 2024 sin archivar. Su propio README lo explica en una línea y remite directamente a Komikku. Es un buen ejemplo de que «no archivado» no equivale a «mantenido».

**8. ¿Qué pasó con `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy`?**
Las tres direcciones devolvieron **HTTP 404** en nuestra verificación directa del 31 de diciembre de 2026. En el caso de Rakuyomi, el plugin original de KOReader localizado es `hanatsumi/rakuyomi`, que aparece archivado (push 5 de enero de 2026), acompañado de la app independiente `rakuyomi_bridge`. Para `mangayomi` y `Nekoumy` no hay un relevo único oficial confirmado desde los repositorios originales, por lo que no se enlaza ningún sustituto no verificado.

**9. ¿Qué es la `Unabandon Public License (UPL)` que aparece en `Dartotsu`, `Dantotsu` y `ReDantotsu`?**
Es una licencia personalizada incluida en el archivo `LICENSE.md` de esos tres repositorios (razón por la cual la API de GitHub devuelve `NOASSERTION`). Su preámbulo declara que parte de GPLv3 y exige mantener público el código fuente de obras derivadas. Si piensas redistribuir o modificar el código, revisa el texto completo o consulta criterio legal; esta guía solo la registra textualmente.

**10. ¿Si uso `SyncYomi` o `Chimahon`, ya tengo copia de seguridad automática?**
No necesariamente. `SyncYomi` sincroniza progreso y biblioteca entre dispositivos compatibles, pero sincronizar no sustituye una copia externa con historial (como se explica en la Publicación 21). `Chimahon` es un cliente de lectura e inmersión: sigue necesitando exportaciones periódicas fuera del teléfono.

**11. ¿Por qué `Hayai` tiene código reciente pero no aparece una release estable nueva?**
El propio README de `HayaiApp/hayai` explica que no publicará una nueva release estable en el repositorio principal hasta completar sus verificaciones de migración, y que mientras tanto genera compilaciones *nightly* en un repositorio separado con identificador de aplicación distinto. Para uso diario prudente conviene esperar a una release estable o asumir los riesgos de una build de desarrollo.

**12. ¿Esta guía promete que las fuentes de manga, anime o novela funcionarán dentro de estas apps?**
No. Ningún lector garantiza que un sitio remoto siga en línea, permita acceso o mantenga su estructura web. Además, aquí no se listan sitios de lectura ni extensiones de contenido: para entender cómo funcionan las extensiones consulta la Publicación 13 y la Publicación 20, y para `ShinKu` / `AniZen` / `Project Nox` consulta la Publicación 17.

## 🔗 Enlaces

- **Mihon:** https://github.com/mihonapp/mihon
- **TachiyomiSY:** https://github.com/jobobby04/TachiyomiSY
- **MihonSY:** https://github.com/ruzhe85/MihonSY
- **Komikku:** https://github.com/komikku-app/komikku
- **Neko:** https://github.com/nekomangaorg/Neko
- **Suwayomi-Server:** https://github.com/Suwayomi/Suwayomi-Server
- **SyncYomi:** https://github.com/syncyomi/syncyomi
- **Yomihon:** https://github.com/yomihon/yomihon
- **TachiyomiJ2K (Jays2Kings):** https://github.com/Jays2Kings/tachiyomiJ2K
- **TachiyomiJ2K (cuong-tran, inactivo):** https://github.com/cuong-tran/tachiyomiJ2K
- **Yōkai:** https://github.com/null2264/yokai
- **Rokku:** https://github.com/rokku-app/rokku
- **Reikai:** https://github.com/unseensnick/Reikai
- **Hayai:** https://github.com/HayaiApp/hayai
- **TachiyomiS97:** https://github.com/Saud-97/TachiyomiS97
- **TachiyomiDNP:** https://github.com/theordinaryguy23/TachiyomiDNP
- **Aniyomi (archivado):** https://github.com/aniyomiorg/aniyomi
- **Animiru:** https://github.com/animiruorg/Animiru
- **Anikku:** https://github.com/komikku-app/anikku
- **Animetail:** https://github.com/Animetailapp/Animetail
- **Tadami (tadamiorg, prototipo):** https://github.com/tadamiorg/tadami
- **Tadami-Aniyomi-fork (andarcanum):** https://github.com/andarcanum/Tadami-Aniyomi-fork
- **Dartotsu:** https://github.com/aayush2622/Dartotsu
- **Dantotsu:** https://github.com/itsmechinmoy/Dantotsu
- **ReDantotsu (archivado):** https://github.com/AsrOfficialDev/ReDantotsu
- **Kotatsu (archivado):** https://github.com/KotatsuApp/Kotatsu
- **Kotatsu-Redo:** https://github.com/Kotatsu-Redo/Kotatsu-Redo
- **Futon:** https://github.com/AppFuton/Futon
- **Usagi:** https://github.com/UsagiApp/Usagi
- **Kototoro:** https://github.com/Kototoro-app/Kototoro
- **Kaisoku:** https://github.com/glitch-228/Kaisoku
- **DropSauce:** https://github.com/HuzaifaKhalid1311/DropSauce
- **Miyorare:** https://github.com/Noirero/Miyorare
- **Chimahon:** https://github.com/Chimahon/chimahon
- **LNReader:** https://github.com/lnreader/lnreader
- **LightNovelReader:** https://github.com/dmzz-yyhyy/LightNovelReader
- **ranobe:** https://github.com/ranobe-org/ranobe
- **bunori:** https://github.com/bunoriapp/bunori
- **NoveLA:** https://github.com/HnDK0/NoveLA
- **Novery:** https://github.com/1Finn2me/Novery
- **Wenku8 Android:** https://github.com/MewX/light-novel-library_Wenku8_Android
- **Rakuyomi (hanatsumi, archivado):** https://github.com/hanatsumi/rakuyomi
- **Rakuyomi Bridge:** https://github.com/yuuki-kagura/rakuyomi_bridge
- **KCC (Kindle Comic Converter):** https://github.com/ciromattia/kcc
- **Ichaival:** https://github.com/Utazukin/Ichaival

## Notas al pie

- **Nota del corte — 31 de diciembre de 2026:** todos los metadatos de estrellas, versiones, tags, fechas de push, estados `archived`, grafo de forks (`parent`) y licencias de las 45 fichas/enlaces vivos provienen de la consulta realizada ese día a la API autenticada de GitHub (`gh api`) y lectura directa de `README.md` y `LICENSE.md`.
- **Nota de licencias no estándar — 31 de diciembre de 2026:** en `aayush2622/Dartotsu`, `itsmechinmoy/Dantotsu` y `AsrOfficialDev/ReDantotsu`, la API devuelve `NOASSERTION`; se leyó `LICENSE.md` en cada uno confirmando `Unabandon Public License (UPL)`. En `tadamiorg/tadami` (`license: null`) se verificó la ausencia de archivo `LICENSE` en la raíz.
- **Nota de rutas HTTP 404 — 31 de diciembre de 2026:** las rutas históricas `kodjodevf/mangayomi`, `tachibana-shin/rakuyomi` y `Zykrave/Nekoumy` devolvieron HTTP 404 en la consulta del corte; por esa razón no figuran como enlaces vivos en la sección `Enlaces`.
- **Nota de alcance — 31 de diciembre de 2026:** esta publicación reconstruye desde cero la temática de quince entradas históricas clasificadas como `SIN EQUIVALENTE` sobre genealogía de lectores de manga, cómic, anime, novela y puente a e-reader, sin copiar texto ni reciclar cifras antiguas. Las áreas de ShinKu/AniZen/Nox (Publicación 17), extensiones (Publicaciones 13 y 20) y respaldo general (Publicación 21) permanecen delimitadas en sus piezas hermanas.

— Me instalé siete forks distintos porque se parecían en el icono —confiesa el lector—.
— ¿Y alguno tenía tu copia de seguridad? —pregunta el archivero.

La Bandita informa a partir de fuentes fechadas.

Un fork vivo no hereda tu biblioteca por arte de magia: primero exportas tus listas, luego compruebas quién mantiene la casa nueva y solo al final apagas la vieja.

## Apéndice privado de trazabilidad · 31-dic-2026

### Alcance de esta copia privada

Esta copia mantiene íntegra la sustancia de la edición pública de la pieza 22. Solo cambian el título, que añade la mención «Archivo privado», y este apéndice de trazabilidad interna. Las cuarenta y cinco fichas se heredan de la verificación documental practicada el 31 de diciembre de 2026 y descrita en la sección «Lo que se probó» de la propia pieza; esta continuación no reabrió la lista completa de repositorios ni sustituyó ninguna fecha por otra de observación posterior. Si en el futuro una ficha cambia, la corrección debe anotarse con fecha y aplicarse el mismo día a las tres variantes, sin reescribir el pasado en silencio.

### Registro de hechos, inferencias y límites

«Hecho» es lo observado y citado en las fichas al corte del 31 de diciembre de 2026; «inferencia» es la lectura práctica para decidir entre familias; «hueco» es lo que no se probó ni se ejecutó. Ninguna fila constituye auditoría de seguridad, prueba de compatibilidad entre copias de seguridad ni asesoría legal.

| Familia | Hecho observado al corte | Inferencia limitada | Hueco que permanece |
|---|---|---|---|
| Tronco Mihon y servidores | Mihon, TachiyomiSY, Komikku y Neko activos; Suwayomi-Server se declara independiente y no fork, bajo MPL-2.0; SyncYomi bajo GPL-2.0 | La afinidad de copia de origen es mayor dentro del tronco que hacia el árbol vecino | No se levantó ningún servidor ni se probó una migración real |
| Rama J2K | TachiyomiJ2K de Jays2Kings activo; el derivado de cuong-tran detenido desde 2024-08-15 y sin releases; Zykrave/Nekoumy con HTTP 404 | «Sin archivar» no equivale a mantenido, y un nombre repetido no acredita linaje vigente | No se probó la importación cruzada entre derivados J2K |
| Rama Aniyomi y seguimiento | aniyomiorg/aniyomi y AsrOfficialDev/ReDantotsu archivados; Animiru y Anikku bajo GPL-3.0; Dartotsu, Dantotsu y ReDantotsu declaran UPL en LICENSE.md | La rama activa se reparte entre anime puro, híbridos y una línea de seguimiento con licencia no estándar | No se ejecutó reproducción de video ni sincronización con cuentas de seguimiento |
| Árbol vecino Kotatsu | KotatsuApp/Kotatsu archivado; Kotatsu-Redo, Futon, Usagi y Kototoro activos; Kaisoku advierte mantenimiento por vibecode sin estabilidad completa | El tronco archivado se lee mejor como referencia histórica que como puerta de entrada nueva | No se validó compatibilidad de bibliotecas con el tronco Mihon |
| Ramas nuevas e inmersión | DropSauce, Miyorare y Chimahon activos en diciembre de 2026; Miyorare documenta linaje cruzado DropSauce/Kotatsu | La actividad reciente no sustituye madurez: Miyorare reúne muy pocas estrellas pese a su ritmo | No se probaron diccionarios, tarjetas Anki ni paquetes de fuentes |
| Sala de novelas | LNReader, LightNovelReader, ranobe, bunori, NoveLA y Wenku8 activos; Novery sin actividad nueva desde 2026-05-03; licencias MIT, Apache-2.0, Unlicense, GPL-3.0 y GPL-2.0 conviven | En novela pesa tanto la licencia como la exportación a EPUB u otro formato legible fuera de la app | No se exportó ningún libro ni se midió la traducción automática anunciada |
| Puente a papel electrónico | hanatsumi/rakuyomi archivado; tachibana-shin/rakuyomi con HTTP 404; KCC e Ichaival activos | El plugin archivado y su app compañera deben distinguirse para no buscar en la dirección equivocada | No se ejecutó conversión alguna ni se desplegó LANraragi |

### Secuencia reproducible para una futura re-verificación

1. Consultar la API de GitHub para cada repositorio (`full_name`, `archived`, `fork` y `parent`, `pushed_at`, `stargazers_count`, `license.spdx_id`, `description`) y su endpoint de última release; si devuelve vacío, revisar la lista de tags con la fecha del commit asociado.
2. Leer los primeros párrafos del README para avisos de cierre, redirección a otro proyecto, inestabilidad declarada o independencia del tronco conocido.
3. Si la licencia llega como `NOASSERTION` o nula, leer directamente el archivo de licencia en la raíz antes de anotar «sin licencia»; ese fue el caso de la UPL en la línea Dantotsu y de la ausencia en el prototipo tadamiorg/tadami.
4. Comprobar con respuesta HTTP las rutas históricas señaladas como 404 antes de enlazar cualquier sustituto; un fork menor localizado en una búsqueda no se convierte en sucesor oficial sin confirmación del origen.
5. Registrar fecha, motivo y cambio en las tres variantes el mismo día en que se corrija un dato, conservando la ficha anterior en el historial de informes.

### Observación de no instalación y cambios de esta edición

No se descargaron ni instalaron APKs, no se compilaron proyectos, no se ejecutó migración alguna entre lectores, no se levantaron Suwayomi-Server, SyncYomi ni LANraragi y no se realizaron conversiones con KCC. La presente copia privada y la adaptación para Meta se elaboraron en la continuación de la pieza 22 tras el checkpoint `f32bcec`, que rescató la edición pública escrita por la instancia anterior: aquella instancia quedó interrumpida por cuota antes de entregar las variantes, y la figura del mapa de la guía quedó corregida de trece a doce entradas por Jarvis en ese mismo rescate, como muestra el mapa vigente de doce secciones. La única corrección aplicada por esta continuación sobre la pública ya commiteada es puntual y verificable: donde decía «treinta y nueve fichas» ahora dice «cuarenta y cinco fichas», porque el conteo por script de las líneas de ficha, de los símbolos de estrella y de las URL vivas devuelve cuarenta y cinco en los tres casos; el cambio queda registrado en el informe del bloque y no altera ningún dato de repositorio.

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
