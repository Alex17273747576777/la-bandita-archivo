# Publicación 27 — Hikari: cliente universal de streaming en Android, sus ecosistemas y su cadena de video

La Bandita · 1 de enero de 2027

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Hikari hoy: ficha, versiones y mantenimiento
├── Los ecosistemas que integra: Stremio, scrapers, CloudStream, SkyStream y Vega
├── La cadena de video: del tronco Mihon a AniZen y Hikari
├── Cómo elegir hoy: criterios, compatibilidad y riesgos
├── Cobertura de formatos de lectura y video (enriquecimiento)
├── Censo del Proyecto Nox (enriquecimiento)
├── Tutorial de evaluación responsable en casa
├── 🧾 Lo que se probó
├── ⚖️ Veredicto
├── 🕳️ Huecos declarados
└── 🔁 Actualización y vigencia, ❓ Preguntas frecuentes y 🔗 Enlaces

## ⚡ En una página

Hikari es hoy una aplicación de streaming universal para Android publicada por `codegeasse1/hikari` bajo licencia «Other» (NOASSERTION en la API de GitHub). Su README la define como «a universal streaming app». Una sola app reúne ecosistemas que antes vivían separados: addons de Stremio (cualquier URL de addon, catálogos, búsqueda y reproducción), scrapers universales por reglas JSON sin escribir código, plugins `.cs3` de CloudStream (etapa 2), extensiones de SkyStream (etapa 3) y proveedores de Vega ejecutados dentro de la app. La interfaz es Material 3 moderna y la reproducción usa HLS/DASH con cabeceras por fuente y subtítulos, escrito en Kotlin + Compose.

El corte documental es el **1 de enero de 2027**. Los datos de ficha se reverificaron contra la API pública de GitHub: ★259, 14 bifurcaciones, creado el 16 de agosto de 2026, último push el 30 de diciembre de 2026, sin archivar al corte. El método fue documental y estático: no se compiló la app ni se instaló APK alguno. Lo que no se pudo comprobar queda declarado como hueco al final.

## Hikari hoy: ficha, versiones y mantenimiento

### Qué es Hikari y qué problema intenta resolver

Hikari se presenta como un reproductor «todo en uno» que evita tener una app para Stremio, otra para CloudStream y otra para scrapers. Su lista de ecosistemas es explícita en el README:

- **Stremio addons** — se añade cualquier URL de addon, se navegan catálogos, se busca y se reproduce.
- **Scrapers universales** — reglas JSON por sitio, sin escribir código.
- **CloudStream `.cs3`** — etapa 2, los plugins `.cs3` existentes funcionan sin cambios.
- **SkyStream extensions** — etapa 3.
- **Vega providers** — el ecosistema del repositorio `Zenda-Cross/vega-providers` se ejecuta dentro de la app (documento `docs/VEGA.md`).

Su interfaz es Material 3 y el reproductor soporta HLS/DASH con cabeceras por fuente y subtítulos.

### Ficha documental al corte

**Hikari** · https://github.com/codegeasse1/hikari · ★259 (GitHub, corte 1-ene-2027) · creación: 2026-08-16 · push: 2026-12-30 · licencia declarada: NOASSERTION (Other) · lenguaje: Kotlin · descripción citada: «Hikari — a universal streaming app: Stremio addons, universal scrapers, CloudStream .cs3 plugins and more. Modern Material 3 UI.» · notas de la casa: activo y sin archivar al corte; proyecto joven (menos de cinco meses de vida al corte), con 14 bifurcaciones y 4 incidencias abiertas. No es un fork en el grafo de GitHub (sin campo `parent`), así que su ascendencia no se puede leer desde el grafo; su documentación habla de ecosistemas integrados, no de una base Aniyomi heredada.

### Mantenimiento y compatibilidad declarados

El README no publica cifra de Android mínimo; esa pregunta queda para la página de la release exacta. El proyecto mantiene un canal de Telegram (`t.me/CodegeasseHikari`), un canal de anuncios, un Discord y un subreddit `r/HikariApp`, lo que sugiere una comunidad activa alrededor de la app. Sus registros propios en el dispositivo (dos logs rotativos y un crash log con las últimas 300 líneas) son una función declarada por el README para depurar sin fotos de pantalla.

Sobre extensiones y contenido, Hikari hereda el modelo de sus ecosistemas invitados: la aplicación es el reproductor y la biblioteca; el acceso externo depende de addons, scrapers, plugins y proveedores que cada usuario añade. Esa guía no enumera fuentes ni recomienda orígenes de contenido, ni certifica autorización alguna.

## Los ecosistemas que integra: Stremio, scrapers, CloudStream, SkyStream y Vega

La propuesta de Hikari es interoperabilidad por capas. El dato oficial del README basta para fichar cada capa:

| Ecosistema | Qué aporta | Estado declarado |
|---|---|---|
| Stremio addons | URL de addon, catálogos, búsqueda y reproducción | Activo |
| Scrapers universales | Reglas JSON por sitio, sin código | Activo |
| CloudStream `.cs3` | Plugins existentes sin cambios | Etapa 2 |
| SkyStream extensions | Extensiones de SkyStream | Etapa 3 |
| Vega providers | Scrapers de `Zenda-Cross/vega-providers` | Activo (docs/VEGA.md) |

## La cadena de video: del tronco Mihon a AniZen y Hikari

La cadena que se ficha en la Publicación 23 sigue vigente al corte: Mihon como tronco de lectura, Aniyomi como puente que añadió video, Anikku como recorte solo-video y una generación de forks (Animiru, Animetail, Tadami, AniZen, Hikaru). Hikari no figura en el grafo de forks de AniZen: se presenta como una app independiente que integra ecosistemas de terceros (Stremio, CloudStream, Vega), no como bifurcación de Aniyomi. El parentesco, por tanto, es de tarea (cliente de video en Android) y no de código.

## Cómo elegir hoy: criterios, compatibilidad y riesgos

Hikari interesa a quien ya usa varios ecosistemas y quiere una sola interfaz para explorarlos. Quien busque el cliente con más recorrido en Android tiene a AniZen en la Publicación 23; quien lea manga tiene ShinKu en la Publicación 24. Para instalar Hikari, la recomendación es la de siempre: bajar el APK firmado de la página de releases del repositorio citado, anotar versión y fecha, y no encadenar actualizaciones sin leer la nota de cada una.

## Cobertura de formatos de lectura y video (enriquecimiento)

| Categoría | ¿Qué cubre en esta pieza? | Dónde se ficha | Nota metodológica |
|---|---|---|---|
| **Anime** | Animación japonesa (TV, OVA, ONA, película, especial) | Reproductor de video vía addons y scrapers | Sin lista de orígenes; depende del addon/scraper añadido. |
| **Donghua** | Animación china | Reproductor de video vía addons y scrapers | Misma capa que anime; el índice no distingue. |
| **Series / Películas** | Video live-action, cine, TV general | Stremio addons, scrapers, CloudStream | Anotados como agregadores del ecosistema, no como fuente propia. |
| **Doramas** | Drama live-action asiático | Addons/scrapers de terceros | No hay fansub dedicado en la app. |
| **+18 Animado** | Hentai, ecchi, animación adulta | Addons/scrapers de terceros | Hikari no declara control propio de contenido adulto. |
| **+18 Real** | Video adulto live-action | Addons/scrapers de terceros | Ídem. |
| **Manga / Cómic** | Páginas de lectura | No es tarea de Hikari (es video) | La app no es lector de manga; para eso está ShinKu (Pub. 24). |
| **Novela** | Texto | No es tarea de Hikari | Ídem. |

**Principios de esta casa:** la anotación de formato no certifica procedencia ni autorización; el dato procede del README cuando lo declara y, cuando no, se marca como hueco.

## Censo del Proyecto Nox (enriquecimiento)

El censo completo de extensiones en español de Project Nox (manga 152 · anime 45 · novela 25) vive en `25-censo-project-nox-espanol.md`. Hikari no consume extensiones de Project Nox directamente; el censo se enlaza aquí como referencia del ecosistema de video que sí usa AniZen y Aniyomi.

## Tutorial de evaluación responsable en casa

1. Define la tarea: «quiero ver un video autorizado» o «quiero comparar ecosistemas».
2. Instala solo desde la página de releases del repositorio citado.
3. Anota versión, fecha y tipo de licencia (Hikari publica «Other», no una licencia SPDX cerrada).
4. Prueba con un video local o una fuente cuya autorización ya conozcas.
5. Revisa los registros de la app (Ajustes → Logs & diagnostics) si algo falla.
6. Cierra la decisión con la frase completa: versión, fecha, fuente del paquete y qué quedó fuera sin comprobar.

## 🧾 Lo que se probó

- Lectura desde la API pública de GitHub el 1 de enero de 2027: repositorio, estrellas, bifurcaciones, licencia, fechas y descripción.
- Lectura directa del README del repositorio al corte.
- No se probó compilación, instalación ni reproducción en dispositivo.

## ⚖️ Veredicto

Hikari es una propuesta de reproductor universal atractiva para quien ya vive entre Stremio, CloudStream y scrapers. Su juventud y su licencia no cerrada son riesgos a considerar. Recomendado con condiciones: para quien verifica el artefacto y usa fuentes autorizadas; no para quien confunde la app con una autorización de contenido.

## 🕳️ Huecos declarados

- No se localizó archivo LICENSE con licencia SPDX cerrada al corte (API devuelve NOASSERTION).
- El README no publica versión mínima de Android.
- No se probó la app en dispositivo ni el funcionamiento de addons, scrapers o plugins.
- No se verificó la procedencia ni legalidad de los ecosistemas de terceros que integra.

## 🔁 Actualización y vigencia, ❓ Preguntas frecuentes y 🔗 Enlaces

**Nota del corte — 1 de enero de 2027:** datos de ficha reverificados el 1 de enero de 2027 contra la API de GitHub.

- Repositorio: https://github.com/codegeasse1/hikari
- Releases: https://github.com/codegeasse1/hikari/releases/latest
- Telegram: https://t.me/CodegeasseHikari
- Discord: https://discord.gg/h8cDgZGY9p
- Reddit: https://www.reddit.com/r/HikariApp/
- Vega providers: https://github.com/Zenda-Cross/vega-providers

*💓 La Bandita informa a partir de fuentes fechadas.*
