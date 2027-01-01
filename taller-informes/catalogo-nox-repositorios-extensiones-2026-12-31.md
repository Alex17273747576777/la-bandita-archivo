# Catálogo de repositorios de extensiones del ecosistema Project Nox y afines — 2026-12-31

**Qué es esto.** Un inventario documental, fechado y verificable, de los repositorios públicos cuyo propósito es distribuir **extensiones/proveedores** (catálogos compilados, código-fuente, runtimes, librerías de stubs o herramientas directas de extensión) para las aplicaciones del ecosistema que esta casa ya trata: Project Nox, Mihon y sucesores, TachiyomiSY/Komikku, Aniyomi/AniZen y LNReader.

**Qué no es.** No es una recomendación de instalación ni una valoración de qué extensión en español conviene: eso queda para otra tarea. Aquí solo se enlaza y se describe lo publicado; ninguna ficha certifica que una extensión funcione, sea segura o sea legítima en su origen de contenido.

**Sede y estado.** Este catálogo vive en `taller-informes/` (documento de taller, no publicación del molde). El commit que lo entrega incluye además el directorio crudo de auditoría `taller-informes/nox-audit-raw-2026-12-31/` como evidencia reproducible (JSON de la API de GitHub por organización, muestra de búsquedas, detalle por repo fichado y sondeos 404/redirecciones). Sin push: la publicación en GitHub y GitLab queda para la revisión de Jarvis.

**Fecha de consulta.** Bloque de datos en vivo: 2026-12-31 (hora local del entorno, AST). El repo base de este trabajo es `la-bandita-archivo`, rama `main`, HEAD `33d52f83e5aa1fe84368297d2d53d3b934556f88` (confirmado por `git log`, `git status` y `git ls-remote` contra GitHub y GitLab: ambos devolvieron ese mismo hash en `HEAD` y en `refs/heads/main`).

## Plantilla Feynman (antes de las tablas)

**En palabras simples.** Imagina cada app de lectura como una tele sin antena: la app es la caja, pero no trae canales de serie. Cada repositorio de este catálogo es un *listín* más o menos cuidado que le dice a la app dónde están las antenas (las extensiones): unos listines son el propio índice ya impreso (catálogos compilados, tipo A), otros guardan el taller donde se fabrican las antenas (código-fuente, tipo B), otros son las piezas base/tornillos (librerías de stubs, tipo C) y otros son el destornillador para probar si una antena funciona (inspectores/testers, tipos D/E).

**Ejemplo.** `keiyoushi/extensions-source` es el taller (código Kotlin); `keiyoushi/extensions` es el listín impreso que la app descarga; Mihon es la tele. Si el taller cierra (archivado) pero el listín viejo sigue en las teles, la tele seguirá mostrando canales viejos hasta que la antena concreta se rompa. Project Nox hace lo mismo por su cuenta: tres talleres y tres listines (anime, manga, novela).

**Lo que aún no sé.** Este catálogo no comprobó (a) que cada extensión individual funcione hoy contra su sitio destino, (b) la firma de ningún APK, (c) los contenidos concretos de cada fuente, ni (d) el estado legal de los sitios que cada extensión lee. Tampoco agota los cientos de repos personales de una sola extensión: van agrupados con su conteo (sección «Cola larga»).

**Verificado así.** Cada fila se construyó contra la API pública de GitHub (`gh api`) el 2026-12-31 y su README en bruto. Los conteos de barrido salen de enumerar organizaciones completas (página a página) y de las búsquedas declaradas. Lo no recuperable se marca en la propia fila con el motivo y la fecha, nunca con una estimación.

## Método, alcance y límites honestos

### Perímetro declarado

Se considera «repositorio de extensiones» todo repo público cuyo propósito acreditado (README y/o descripción de la API) sea: (A) catálogo compilado de extensiones/plugins, (B) código-fuente de extensiones, (C) librería/stubs de la API de extensión, (D) inspector/probador directo de extensiones, o (E) herramienta/skill directa para desarrollarlas. Cada repo fichado cuenta **una sola vez** en los totales, en su tabla principal, aunque sirva a varias apps (se indica en su fila).

El perímetro son las líneas que alimentan a las apps ya tratadas en esta casa (piezas 13, 17, 22, 23 y 24): **Project Nox** (completa), **Mihon y sucesores** (Komikku, TachiyomiSY, ShinKu como apps lectoras de esas extensiones), **Aniyomi/Anikku/AniZen** (anime) y **LNReader** (novela). Ecosistemas vecinos con formato incompatible propio (Kotatsu, Mangayomi, Shosetsu, Tsundoku/NovelSourcery, CloudStream) quedan fuera del perímetro principal: se detectaron en las búsquedas y se declaran agrupados, sin fichar uno a uno, para no mezclarlos con los anteriores.

### Barrido de organizaciones (conteos que cuadran)

| Organización barrida completa | Repos públicos | Fichados como extensiones | Excluidos por criterio* |
|---|---|---|---|
| `ProjectNox-org` | 12 | 7 | 5 |
| `mihonapp` | 9 | 1 | 8 |
| `aniyomiorg` | 9 | 4 | 5 |
| `tachiyomiorg` | 14 | 3 | 11 |
| `lnreader` (org. LNReader) | 7 | 3 | 4 |
| `keiyoushi` | 10 | 5 | 5 |
| `komikku-app` | 19 | 7 | 12 |
| `yuzono` | 8 | 6 | 2 |
| **Total barrido de organizaciones** | **88** | **36** | **52** |

\* Excluidos por criterio: apps base, webs, librerías ajenas a la extensión, actions genéricas y documentación de proyecto. El detalle por nombre de los 52 excluidos queda en el anexo A; la evidencia JSON de cada organización está en el directorio crudo citado en la cabecera.

### Reconciliación 36 → 43

Los 36 fichados del barrido de organizaciones se amplían a **43 fichados en total** con **7 repos externos distinguidos** encontrados por búsqueda (no pertenecen a las 8 organizaciones barridas): `cuong-tran/manga-repo`, `mojuru/cursed-manga-repo`, `mojuru/anime-repo`, `Secozzi/aniyomi-extensions`, `salmanbappi/extensions-repo`, `salmanbappi/sb-extensions-source` y `amrkmn/x`. Criterio de distinción declarado: oficialidad respecto a una app ya tratada (AniZen) o ≥30 estrellas visibles con push en 2026 en la búsqueda del día. El resto de externos va a la cola larga agrupada.

### Búsquedas complementarias y cola larga

Búsquedas en la API de GitHub (2026-12-31, resultados ordenados por actualización, revisadas las 30 primeras por consulta): `mihon extensions` (321 resultados), `aniyomi extensions` (213), `tachiyomi extensions` (220), `lnreader plugins` (94), `komikku extensions` (21), `tachiyomisY extensions` (3), `shinku extensions` (3), `aniZen extensions` (5). Son 880 «hits» brutos con solapes entre consultas (no sumables como repos únicos). La muestra revisada reúne **192 repos únicos**; la evidencia completa de esa muestra viaja en `taller-informes/nox-audit-raw-2026-12-31/search-unique.json`.

Propietarios enumerados además por nombre en esas búsquedas: `mojuru` (4 repos), `aniyomi-addons` (21, una extensión por repo, agrupados), `ranobe-org` (2), `NovelSourcery` (5, fuera de perímetro), `salmanbappi` (70), `cuong-tran` (74), `Secozzi` (17), `amrkmn` (41), `jobobby04` (26; propietario de TachiyomiSY: sin repo de extensiones propio para SY) y `Harrys-HQ` (3; propietario de ShinKu: sin repo de extensiones). De esos propietarios salen los 7 externos fichados; el resto es cola larga (forks personales, repos de una sola fuente, espejos sin actividad distinguible) y se cuenta aquí agrupado, no inventariado uno a uno.

### Límites y notas de lectura

- **Ventana de commits:** conteo de commits en la rama por defecto desde `2026-12-01T00:00:00Z` hasta la consulta (2026-12-31 local), vía API con `per_page=100`; `≥100` significa «cien o más, tope de página», no un total exacto. No se encontró límite de la API (403/rate) en esta corrida: el cupo llegaba a ~4.880 llamadas restantes al inicio del detalle.

- **«Última actualización»** es la fecha del último push visible (`pushed_at`) con día exacto; la columna de release añade el tag y su fecha cuando existe. Muchos catálogos publican releases automáticas cuyo tag es un hash corto del índice: se cita tal cual, sin interpretarlas como versiones de producto.

- **Licencia:** texto del campo de licencia de la API; cuando la API no devolvía licencia se buscó archivo en raíz (`LICENSE`, `LICENSE.md`, `LICENCE`, `COPYING`). Entre los 43 fichados no apareció ningún `NOASSERTION`; los 8 casos sin licencia localizada se abrieron y se declaran como «sin licencia en raíz», no como «sin licencia» a secas sobre todo el árbol.

- **Bloqueo DMCA:** `yuzono/aniyomi-extensions` responde HTTP 451 («Repository access blocked», aviso del 2026-02-04, creado el 2026-02-05). Su fila se sostiene con el listado de organización (push 2026-02-05, Apache-2.0) y el resto de campos se marca «no recuperable (bloqueo DMCA 451, 2026-12-31)».

- **Ortografía fijada:** Project Nox, AniYomi se escribe **Aniyomi** en los repos oficiales (la grafía «AniYomi» es de listas y encargos), Mihon, LNReader, TachiyomiSY, Komikku, ShinKu, AniZen.

## Tablas por ecosistema

Columnas: repo (enlace canónico verificado) · plataforma destino · app(s) base compatibles · última actualización (push) · commits dic-2026 · última release · licencia · funcionalidad según README. Tipos: A catálogo compilado · B código-fuente · C stubs/librería · D inspector/tester · E herramienta/skill/docs.

### 1. Project Nox — la casa (anime + manga + novela)

| Repo | Plataforma | App(s) base | Últ. actualización | Commits dic-2026 | Última release | Licencia | Funcionalidad (según README) |
|---|---|---|---|---|---|---|---|
| [ProjectNox-org/anime-extensoes](https://github.com/ProjectNox-org/anime-extensoes) | Android | Aniyomi, Anikku y compatibles | 2026-12-30 | ≥100 (tope de página; dic-2026) | sin release numerada visible | AGPL-3.0 | Catálogo oficial compilado de extensiones de anime (índice para instalar desde la app). README: «Catálogo oficial de extensões de anime para Aniyomi, Anikku e aplicativos compatíveis». |
| [ProjectNox-org/anime-fonte-extensoes](https://github.com/ProjectNox-org/anime-fonte-extensoes) | Android | Aniyomi, Anikku y forks (base Yuzono/Aniyomi) | 2026-12-30 | ≥100 (tope de página; dic-2026) | sin release numerada visible | AGPL-3.0 | Código-fuente Kotlin con parsers y extractors de anime. El README avisa: quien solo quiere instalar no necesita este repo, sino el catálogo compilado. |
| [ProjectNox-org/manga-extensoes](https://github.com/ProjectNox-org/manga-extensoes) | Android | Mihon y compatibles | 2026-12-31 | ≥100 (tope de página; dic-2026) | `887005b` (2026-12-31) | AGPL-3.0 | Catálogo oficial compilado de extensiones de manga. README: «Catálogo oficial de extensões de mangá para Mihon e aplicativos compatíveis». |
| [ProjectNox-org/manga-fonte-extensoes](https://github.com/ProjectNox-org/manga-fonte-extensoes) | Android | Mihon y forks (base Keiyoushi/Tachiyomi) | 2026-12-31 | ≥100 (tope de página; dic-2026) | sin release numerada visible | AGPL-3.0 | Código-fuente Kotlin, tests y automatización de compilación de manga. README: código y automatización «para Mihon e forks (base Keiyoushi / Tachiyomi)». |
| [ProjectNox-org/novel-extensoes](https://github.com/ProjectNox-org/novel-extensoes) | Android | LNReader y compatibles | 2026-12-30 | 69 (dic-2026) | sin release numerada visible | AGPL-3.0 | Catálogo oficial compilado de plugins de novela ligera/webnovela. README: «Catálogo oficial de plugins de novels para LNReader e aplicativos compatíveis». |
| [ProjectNox-org/novel-fonte-extensoes](https://github.com/ProjectNox-org/novel-fonte-extensoes) | Android | LNReader y compatibles (base LNReader Plugins) | 2026-12-30 | 80 (dic-2026) | sin release numerada visible | AGPL-3.0 | Código-fuente TypeScript, parsers y automatización de los plugins de novela. README lo declara «base LNReader Plugins» con enlace al repo oficial. |
| [ProjectNox-org/nox-extension-developer](https://github.com/ProjectNox-org/nox-extension-developer) | Multi (herramienta, sin app de usuario) | Agentes de IA que crean/corrigien extensiones Keiyoushi, Yuzono y LNReader (no es un proveedor en sí) | 2026-12-28 | 28 (dic-2026) | `v2.1.1` (2026-11-21) | AGPL-3.0 | Skill abierta para agentes de IA: crear, corregir y probar extensiones de manga, anime y novela siguiendo los estándares Keiyoushi, Yuzono y LNReader. |

### 2. Manga — Mihon, Komikku, TachiyomiSY y ShinKu (Kotlin/APK)

| Repo | Plataforma | App(s) base | Últ. actualización | Commits dic-2026 | Última release | Licencia | Funcionalidad (según README) |
|---|---|---|---|---|---|---|---|
| [keiyoushi/extensions](https://github.com/keiyoushi/extensions) | Android | Mihon y variantes | 2026-12-31 | 68 (dic-2026) | `de7742e` (2026-12-31) | sin licencia en raíz (API: ninguna; ver nota) | Catálogo compilado principal de manga (índice JSON/APK) para añadir en la app. README «Keiyoushi Extensions» con guía de «adding-the-extension-repo». |
| [keiyoushi/extensions-source](https://github.com/keiyoushi/extensions-source) | Android | Mihon y variantes (alimenta keiyoushi/extensions) | 2026-12-31 | ≥100 (tope de página; dic-2026) | sin release numerada visible | Apache-2.0 | Código-fuente Kotlin del que se compila el catálogo anterior. La descripción API lo dice literal: fuente de las extensiones publicadas en keiyoushi/extensions. |
| [keiyoushi/runtime](https://github.com/keiyoushi/runtime) | Android | Mihon y variantes que usan extensiones Keiyoushi | 2026-12-23 | 14 (dic-2026) | `v3` (2026-12-23) | Apache-2.0 | Extensión-runtime compartida: código común que algunas extensiones Keiyoushi necesitan instalado una sola vez como extensión propia (README: «Shared code that some Keiyoushi extensions need»). |
| [keiyoushi/extensions-lib](https://github.com/keiyoushi/extensions-lib) · **archivado** | Android | Mihon/Tachiyomi 0.x (herramienta de desarrollo) | 2026-08-31 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Biblioteca de stubs TachiyomiX (solo interfaces; la implementación vive en la app anfitriona). Archivado al corte. |
| [keiyoushi/extensions-inspector](https://github.com/keiyoushi/extensions-inspector) · **archivado** | Escritorio/multi (JVM headless) | Herramienta para mantenedores (inspecciona APKs de extensiones) | 2026-05-06 | 0 (dic-2026) | `v1.5.0` (2026-05-06) | MPL-2.0 | Inspector headless que extrae información de los APK de extensiones. Archivado al corte. |
| [mihonapp/tachiyomix](https://github.com/mihonapp/tachiyomix) | Android | Mihon 0.x (herramienta de desarrollo) | 2026-12-10 | 5 (dic-2026) | sin release numerada visible | Apache-2.0 | Stubs oficiales de Mihon para compilar extensiones (`compileOnly`): la app provee la implementación real. |
| [komikku-app/extensions-lib](https://github.com/komikku-app/extensions-lib) | Android | Komikku y Mihon/forks (desarrollo) | 2026-06-10 | 0 (dic-2026) | `1.7.0` (2024-07-04) | Apache-2.0 | Biblioteca de stubs de Komikku para extensiones (`com.github.komikku-app:extensions-lib`). |
| [komikku-app/tachiyomix](https://github.com/komikku-app/tachiyomix) | Android | Mihon/Komikku (desarrollo) | 2026-05-11 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Copia de la biblioteca TachiyomiX en la casa Komikku: README «The extensions library used in Mihon» con dependencia hacia mihonapp:tachiyomix. |
| [komikku-app/extensions-inspector](https://github.com/komikku-app/extensions-inspector) | Escritorio/multi (JVM headless) | Herramienta para mantenedores | 2026-06-26 | 0 (dic-2026) | sin release numerada visible | MPL-2.0 | Inspector headless de APKs de extensiones, gemelo del de Keiyoushi/Tachiyomi. |
| [komikku-app/tracker-extensions](https://github.com/komikku-app/tracker-extensions) | Android | Komikku (seguimiento en AniList/MyAnimeList/etc.) | 2025-02-01 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Fuentes de trackers para Komikku: no aporta series, aporta la conexión de seguimiento con servicios externos. |
| [tachiyomiorg/extensions](https://github.com/tachiyomiorg/extensions) · **archivado** | Android | Tachiyomi (histórico) | 2024-01-08 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Catálogo/fuente histórico de Tachiyomi, retirado junto a la app. Archivado; último push 2024-01-08. |
| [tachiyomiorg/extensions-lib](https://github.com/tachiyomiorg/extensions-lib) · **archivado** | Android | Tachiyomi 0.x (histórico, desarrollo) | 2023-10-14 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Stubs históricos de Tachiyomi (`libVersion = '1.4'`). Archivado. |
| [tachiyomiorg/tachiyomi-extensions-inspector](https://github.com/tachiyomiorg/tachiyomi-extensions-inspector) · **archivado** | Escritorio/multi (JVM headless) | Herramienta histórica de mantenedores | 2023-09-15 | 0 (dic-2026) | `v1.4.2` (2023-02-11) | MPL-2.0 | Inspector original del que descienden los demás inspectores. Archivado. |
| [yuzono/tachiyomi-extensions](https://github.com/yuzono/tachiyomi-extensions) | Android | Komikku, Mihon y forks | 2026-12-31 | ≥100 (tope de página; dic-2026) | sin release numerada visible | Apache-2.0 | Código-fuente Kotlin de extensiones de manga de la casa Yuzono (Komikku/Mihon). Su README enlaza el botón de instalación hacia yuzono/manga-repo. |
| [yuzono/cursed-manga-extensions](https://github.com/yuzono/cursed-manga-extensions) | Android | Komikku, Mihon y forks | 2026-12-25 | 88 (dic-2026) | sin release numerada visible | Apache-2.0 | Segunda línea de fuentes Yuzono («cursed»): fuentes alternativas para Komikku/Mihon; su catálogo compilado es mojuru/cursed-manga-repo. |
| [yuzono/manga-repo](https://github.com/yuzono/manga-repo) | Android | Mihon y variantes | 2026-08-18 | 0 (dic-2026) | sin release numerada visible | sin licencia en raíz (API: ninguna; ver nota) | Catálogo compilado de la casa Yuzono (índice para la app). Su README conserva la cabecera Keiyoushi por herencia de plantilla. |
| [cuong-tran/manga-repo](https://github.com/cuong-tran/manga-repo) | Android | Komikku, Mihon y forks | 2026-12-31 | 53 (dic-2026) | `9ecc99c` (2026-12-31) | sin licencia en raíz (API: ninguna; ver nota) | Catálogo compilado mantenido por cuong-tran (botón de instalación tachiyomi:// hacia su index.pb; build enlazado al flujo Yuzono). |
| [mojuru/cursed-manga-repo](https://github.com/mojuru/cursed-manga-repo) | Android | Komikku, Mihon y forks | 2026-12-25 | 2 (dic-2026) | `7430784` (2026-12-25) | sin licencia en raíz (API: ninguna; ver nota) | Catálogo compilado de la línea «cursed» de Yuzono, publicado bajo mojuru (índice index.min.json). |

### 3. Anime — Aniyomi, Anikku, Animiru y AniZen (Kotlin/APK)

| Repo | Plataforma | App(s) base | Últ. actualización | Commits dic-2026 | Última release | Licencia | Funcionalidad (según README) |
|---|---|---|---|---|---|---|---|
| [aniyomiorg/aniyomi-extensions](https://github.com/aniyomiorg/aniyomi-extensions) · **archivado** | Android | Aniyomi (histórico) | 2024-08-19 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Fuentes/catálogo histórico de anime de Aniyomi. Archivado; último push 2024-08-19. Sus sucesores viven en Komikku/Yuzono y casas personales. |
| [aniyomiorg/extensions-lib](https://github.com/aniyomiorg/extensions-lib) | Android | Aniyomi (desarrollo) | 2026-09-14 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Stubs de la librería de extensiones de anime de Aniyomi (`extensions-lib:v17`, solo interfaces). |
| [aniyomiorg/unstable-extensions-lib-docs](https://github.com/aniyomiorg/unstable-extensions-lib-docs) | Multi (documentación) | Desarrollo de extensiones Aniyomi (lib inestable) | 2026-09-14 | 0 (dic-2026) | sin release numerada visible | sin licencia en raíz (API: ninguna; ver nota) | Documentación HTML de la librería inestable de extensiones. Sin README localizado en raíz: la clasificación sale de su nombre y descripción vacía de la API. |
| [aniyomiorg/aniyomi-extensions-inspector](https://github.com/aniyomiorg/aniyomi-extensions-inspector) | Escritorio/multi (JVM headless) | Herramienta para mantenedores Aniyomi | 2024-02-14 | 0 (dic-2026) | `v1.4.4` (2024-02-14) | MPL-2.0 | Inspector de APKs de extensiones de anime, derivado del inspector de Tachiyomi. |
| [komikku-app/aniyomi-extensions-lib](https://github.com/komikku-app/aniyomi-extensions-lib) | Android | Aniyomi/Anikku (desarrollo) | 2026-09-02 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Stubs de anime en la casa Komikku para Anikku y forks de Aniyomi. |
| [komikku-app/aniyomi-extensions-inspector](https://github.com/komikku-app/aniyomi-extensions-inspector) | Escritorio/multi (JVM headless) | Herramienta para mantenedores | 2026-08-29 | 0 (dic-2026) | `v1.5.0.2` (2026-08-29) | MPL-2.0 | Inspector de extensiones de anime de la casa Komikku. |
| [komikku-app/aniyomi-extensions-tester](https://github.com/komikku-app/aniyomi-extensions-tester) | Escritorio/multi (JVM; Linux/Android según README) | Herramienta para mantenedores | 2024-11-29 | 0 (dic-2026) | sin release numerada visible | MPL-2.0 | Probador rápido de extensiones de anime: «test aniyomi extensions quickly and easily». |
| [yuzono/aniyomi-extensions](https://github.com/yuzono/aniyomi-extensions) | Android | Aniyomi y forks (histórico/bloqueado) | 2026-02-05 (listado de la organización; detalle bloqueado) | no recuperable (bloqueo DMCA 451, 2026-12-31) | no recuperable (bloqueo DMCA 451, 2026-12-31) | Apache-2.0 (listado de la organización) | Fuentes de anime de Yuzono para Aniyomi/forks. Al corte el acceso está bloqueado por DMCA (HTTP 451); ver sección de bloqueados. |
| [yuzono/anime-extensions](https://github.com/yuzono/anime-extensions) | Android | Anikku, Animiru y compatibles | 2026-12-30 | ≥100 (tope de página; dic-2026) | sin release numerada visible | Apache-2.0 | Catálogo compilado de anime «Anikku/Animiru Extensions": «available extension catalogues» para Anikku/Animiru (README). |
| [yuzono/kohi-den](https://github.com/yuzono/kohi-den) | Android | Aniyomi y forks | 2026-05-12 | 0 (dic-2026) | sin release numerada visible | Apache-2.0 | Fuentes complementarias de anime (Kohi-den): el README manda pegar su índice index.min.json en el repo de anime de la app. |
| [mojuru/anime-repo](https://github.com/mojuru/anime-repo) | Android | Aniyomi, Anikku y compatibles | 2026-12-30 | 1 (dic-2026) | sin release numerada visible | sin licencia en raíz (API: ninguna; ver nota) | Catálogo compilado de anime publicado bajo mojuru; su README conserva los enlaces legacy yuzono/anime-repo y pide mantener esa URL. |
| [Secozzi/aniyomi-extensions](https://github.com/Secozzi/aniyomi-extensions) | Android | Aniyomi y compatibles | 2026-12-27 | 2 (dic-2026) | `053175d` (2026-12-27) | Apache-2.0 | Catálogo compilado de anime de Secozzi (index.pb): «extension catalogues for the Aniyomi fork» (README). |
| [salmanbappi/extensions-repo](https://github.com/salmanbappi/extensions-repo) | Android | AniZen y Aniyomi | 2026-12-31 | 1 (dic-2026) | sin release numerada visible | sin licencia en raíz (API: ninguna; ver nota) | Catálogo compilado de AniZen (index.min.json/index.pb). README: «AniZen & Aniyomi Extension Repository». Fichado ya en la pieza 23 de esta casa. |
| [salmanbappi/sb-extensions-source](https://github.com/salmanbappi/sb-extensions-source) | Android | AniZen y reproductores compatibles | 2026-12-31 | ≥100 (tope de página; dic-2026) | `r-1905` (2026-12-31) | Apache-2.0 | Monorepo de código-fuente de las extensiones de SalmanBappi que alimenta el catálogo anterior. |

### 4. Novela — LNReader y afines (JavaScript/TypeScript)

| Repo | Plataforma | App(s) base | Últ. actualización | Commits dic-2026 | Última release | Licencia | Funcionalidad (según README) |
|---|---|---|---|---|---|---|---|
| [lnreader/lnreader-plugins](https://github.com/lnreader/lnreader-plugins) | Multi (Android: LNReader; escritorio vía lnreader/cli) | LNReader y apps compatibles con sus plugins | 2026-12-30 | 84 (dic-2026) | `v2.0.0` (2024-03-21) | MIT | Repositorio comunitario de plugins de novela (TypeScript/JS) de LNReader: aloja los plugins y gestiona peticiones y fallos (README). |
| [lnreader/snippets](https://github.com/lnreader/snippets) | Android | LNReader | 2026-01-20 | 0 (dic-2026) | sin release numerada visible | sin licencia en raíz (API: ninguna; ver nota) | Snippets CSS/JS de personalización para LNReader (adyacente: no son proveedores de fuentes). |
| [lnreader/cli](https://github.com/lnreader/cli) | Escritorio/multi (terminal, Node ≥22) | LNReader (misma familia de plugins, fuera de la app) | 2026-12-01 | 2 (dic-2026) | sin release numerada visible | MIT | CLI que ejecuta los plugins de LNReader en terminal para buscar/descargar novelas como EPUB 3, con servidor MCP para agentes (README). |

### 5. Agregadores multiapp

| Repo | Plataforma | App(s) base | Últ. actualización | Commits dic-2026 | Última release | Licencia | Funcionalidad (según README) |
|---|---|---|---|---|---|---|---|
| [amrkmn/x](https://github.com/amrkmn/x) | Multi (índices web para apps Android) | Mihon y Aniyomi | 2026-12-31 | ≥100 (tope de página; dic-2026) | `v0.936.0` (2026-12-31) | MIT | Agregador que sincroniza varios catálogos upstream (Keiyoushi, Yuzono Cursed, Secozzi, Yuzono Anime) y republica un índice único; se actualiza cada 4 horas según su README. |

## Archivados, bloqueados, movidos y 404 relevantes (verificados el 2026-12-31)

- **Archivados entre los fichados (6):** `keiyoushi/extensions-lib`, `keiyoushi/extensions-inspector`, `tachiyomiorg/extensions`, `tachiyomiorg/extensions-lib`, `tachiyomiorg/tachiyomi-extensions-inspector` y `aniyomiorg/aniyomi-extensions`. Siguen accesibles como referencia histórica; su mantenimiento vive en las casas sucesoras (mihonapp/Komikku/Yuzono).

- **Bloqueado por DMCA (1):** `yuzono/aniyomi-extensions` (HTTP 451 desde 2026-02-05). No confundir con archivado: GitHub bloquea el acceso al repo completo.

- **Redirecciones vivas (la API resuelve al nombre canónico actual):** `komikku-app/komikku-extensions` → `yuzono/tachiyomi-extensions`; `komikku-app/extensions` → `cuong-tran/manga-repo`; `LNReader/lnreader-extensions` → `lnreader/lnreader-plugins`. Los enlaces viejos siguen funcionando por redirección, pero el nombre canónico es el de la derecha.

- **404 comprobados (no existen con ese nombre al 2026-12-31):** `mihonapp/extensions`, `aniyomiorg/anime-extensions`, `ProjectNox-org/anime-extensions`, `ProjectNox-org/manga-extensions` (el Proyecto Nox usa el portugués `*-extensoes`), `tachiyomisyrang/TachiyomiSY` y `tachiyomisyrang/extensions` (la organización `tachiyomisyrang` no existe: TachiyomiSY vive en `jobobby04/TachiyomiSY`), `keiyoushi/extensions-repo`, `salmanbappi/aniyomi-extensions-repo`, `yuzono/manga-extensions`, `Suwayomi/extensions`. Evidencia: `sondeos-404-redirecciones.json` en el directorio crudo.

- **Sin repo de extensiones propio localizado:** TachiyomiSY (su propietario `jobobby04` no publica catálogo/fuente de extensiones para SY; usa el ecosistema Keiyoushi/Yuzono/Komikku) y ShinKu (`Harrys-HQ/ShinKu` + `ShinKu-Assets`; la búsqueda `shinku extensions` devolvió 3 resultados no relacionados). Ambos leen, por compatibilidad declarada en sus README de linaje, las extensiones de las tablas 2 y 3.

## Anexo A. Excluidos por criterio en el barrido de organizaciones (52)

No son repos de extensiones según el criterio declarado; se listan para que el conteo cuadre (88 = 36 + 52) y para que nadie los eche en falta por descuido. Motivo abreviado entre paréntesis.

- **ProjectNox-org (5):** .github (perfil), ProjectNox-org.github.io (web), project-nox-app (app base), project-nox-requests (solicitudes), project-nox-tracker (panel de seguimiento — adyacente, no proveedor).

- **mihonapp (8):** .github, bitmap.kt, image-decoder, injekt (archivado), mihon (app base), mihon-preview (builds), subsampling-scale-image-view, website.

- **aniyomiorg (5):** aniyomi (app base, archivada), aniyomi-mpv-lib, aniyomi-preview, aniyomi-website, issue-moderator-action.

- **tachiyomiorg (11):** .github, conductor-support-preference, DirectionalViewPager, Image, image-decoder, issue-moderator-action, subsampling-scale-image-view, tachimage, UniFile, user-agents, website (archivo de la org histórica).

- **lnreader (4):** lnreader (app base), lnreader-bot (bot de Discord), remote-service, website.

- **keiyoushi (5):** issue-moderator-action, keiyoushi.github.io, rco-script (archivado), user-agents (datos), webnovel-upload-time (archivado).

- **komikku-app (12):** android-shortcut-gradle-plugin, anikku (app), anikku-preview, debug-resources, kaiserbh (fork lector), komikku (app base), komikku-app.github.io, komikku-preview, mhx-api-rfc (propuesta v2 sin README), nanohttpd, UniFile, user-agents.

- **yuzono (2):** aniyomi-issue-moderator-action, yuzono.github.io.

Total excluidos: 5+8+5+11+4+5+12+2 = **52**. Con los 36 fichados del barrido y los 7 externos distinguidos: 36+52 = 88 (organizaciones) y 36+7 = 43 (fichados en tablas).

## Propuesta de siguientes pasos

1. **Cruce con «mejores extensiones en español» (tarea aparte, no adelantada aquí):** este catálogo aporta los repositorios candidatos; la valoración por idioma/fuente deberá hacerse extensión a extensión contra cada catálogo A (índices `index.min.json`/`index.pb`) y nunca desde el nombre de la app.

2. **Spot-check de Jarvis contra la API** antes del push: organizaciones (88 repos), los 6 archivados, el bloqueo DMCA de `yuzono/aniyomi-extensions` y las 3 redirecciones son los puntos de mayor caducidad.

3. **Revisión caduca por capas:** pushes y releases cambian a diario (varios catálogos publican a diario); el estado archivado/bloqueado cambia en meses. Reabrir cada ficha antes de citarla en una pieza pública.

4. **Higiene de enlaces en piezas viejas:** donde se cite `komikku-app/komikku-extensions` o `LNReader/lnreader-extensions`, vale la redirección, pero conviene migrar al nombre canónico de la tabla.


*Catálogo documental de taller. Cortesía metodológica: ninguna ficha de esta tabla recomienda instalar. Antes de instalar cualquier extensión, verifica el repositorio exacto, su licencia y su índice del día.*
