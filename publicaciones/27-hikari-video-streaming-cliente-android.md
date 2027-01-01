# Publicación 27 — Hikari: cliente universal de streaming en Android, sus ecosistemas y su cadena de video

La Bandita · 1 de enero de 2027

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Qué decide esta pieza y qué no decide
├── Hikari hoy: ficha, versiones y mantenimiento
├── Los ecosistemas que integra: Stremio, scrapers, CloudStream, SkyStream y Vega
├── Extensiones oficiales: repos .hiki y .cs3
├── La cadena de video: del tronco Mihon a AniZen y Hikari
├── Cómo elegir hoy: criterios, compatibilidad y riesgos
├── Cobertura de formatos de lectura y video (enriquecimiento)
├── Censo del Proyecto Nox (enriquecimiento)
├── Tutorial de evaluación responsable en casa
├── 🧾 Lo que se probó
├── ⚖️ Veredicto
├── 🕳️ Huecos declarados
├── 🔁 Actualización y vigencia
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces y 🗒️ Notas al pie

## ⚡ En una página

Hikari es hoy una aplicación de streaming universal para Android publicada por `codegeasse1/hikari` bajo licencia «Other» (NOASSERTION en la API de GitHub). Su README la define como «a universal streaming app». Una sola app reúne ecosistemas que antes vivían separados: addons de Stremio (cualquier URL de addon, catálogos, búsqueda y reproducción), scrapers universales por reglas JSON sin escribir código, plugins `.cs3` de CloudStream (etapa 2), extensiones de SkyStream (etapa 3) y proveedores de Vega ejecutados dentro de la app. La interfaz es Material 3 moderna y la reproducción usa HLS/DASH con cabeceras por fuente y subtítulos, escrito en Kotlin + Compose.

El corte documental es el **1 de enero de 2027**. Los datos de ficha se reverificaron contra la API pública de GitHub: ★259, 14 bifurcaciones, creado el 16 de agosto de 2026, último push el 30 de diciembre de 2026, sin archivar al corte. El método fue documental y estático: no se compiló la app ni se instaló APK alguno. Lo que no se pudo comprobar queda declarado como hueco al final.

## Qué decide esta pieza y qué no decide

Decide el estado documental de Hikari al corte: qué ecosistemas integra, en qué etapa está cada uno según su propio roadmap, qué extensiones oficiales publica y con qué tipos declarados, y dónde se sitúa frente a la cadena AniZen sin inventarle un parentesco de código. No decide la legalidad de los contenidos que cada addon, scraper o proveedor de terceros sirva en cada casa; no certifica el funcionamiento de la app en un dispositivo concreto (no se instaló nada); y no sustituye la comparativa de clientes de video de la Publicación 23, a la que remite en vez de duplicarla.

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

**Hikari** · https://github.com/codegeasse1/hikari · ★259 (GitHub, corte 1-ene-2027) · creación: 2026-08-16 · push: 2026-12-30 · licencia declarada: NOASSERTION (Other) · lenguaje: Kotlin · descripción citada: «Hikari — a universal streaming app: Stremio addons, universal scrapers, CloudStream .cs3 plugins and more. Modern Material 3 UI.» · notas de la casa: activo y sin archivar al corte; proyecto joven (menos de cinco meses de vida al corte), con 14 bifurcaciones y 4 incidencias abiertas. Rama por defecto: `main`; tamaño del repositorio según la API: ~183 MB. No es un fork en el grafo de GitHub (sin campo `parent`), así que su ascendencia no se puede leer desde el grafo; su documentación habla de ecosistemas integrados, no de una base Aniyomi heredada.

### Mantenimiento y compatibilidad declarados

El README no publica cifra de Android mínimo; esa pregunta queda para la página de la release exacta. El proyecto mantiene un canal de Telegram (`t.me/CodegeasseHikari`), un canal de anuncios, un Discord y un subreddit `r/HikariApp`, lo que sugiere una comunidad activa alrededor de la app. Sus registros propios en el dispositivo (dos logs rotativos y un crash log con las últimas 300 líneas) son una función declarada por el README para depurar sin fotos de pantalla.

Sobre extensiones y contenido, Hikari hereda el modelo de sus ecosistemas invitados: la aplicación es el reproductor y la biblioteca; el acceso externo depende de addons, scrapers, plugins y proveedores que cada usuario añade. Esa guía no enumera fuentes ni recomienda orígenes de contenido, ni certifica autorización alguna.

## Los ecosistemas que integra: Stremio, scrapers, CloudStream, SkyStream y Vega

La propuesta de Hikari es interoperabilidad por capas. El dato oficial del README basta para fichar cada capa, y el roadmap publicado da el estado real de cada una al corte:

| Ecosistema | Qué aporta | Estado declarado (roadmap del README) |
|---|---|---|
| Stremio addons | URL de addon, catálogos, búsqueda y reproducción | Etapa 1 ✅ (hecha) |
| Scrapers universales | Reglas JSON por sitio, sin código | Etapa 1 ✅ (hecha) |
| CloudStream `.cs3` | Plugins existentes sin cambios | Etapa 2 ✅ (hecha) |
| SkyStream extensions | Extensiones de SkyStream | Etapa 3 en curso: faltan los *shims* |
| Vega providers | Scrapers de `Zenda-Cross/vega-providers` | Activo (docs/VEGA.md), motor embebido |

### Stremio addons

Se añade cualquier URL de addon (debe servir su `manifest.json`) desde Extensions → *Add Stremio addon*. No hay lista curada de la casa: el catálogo, la búsqueda y la reproducción dependen del addon que cada persona pegue. En el repo oficial de extensiones `.hiki` viaja incluso un proveedor adaptador (`phisher-StremioAddon`), señal de que el ecosistema se trata como una fuente más entre otras, no como la aplicación misma.

### Scrapers universales, en dos modos

- **Modo HTML clásico:** reglas con selectores CSS por sitio (`element@attr` lee un atributo; `{query}`, `{page}` y `{href}` se sustituyen en tiempo de ejecución). El detalle fija título, póster y sinopsis; los episodios con su número; y los streams pueden ser `video` directo, `source[type*=m3u8]` o un `iframe` seguido recursivamente.
- **Modo JSON-API (para SPA):** cuando el sitio es una aplicación de una sola página y su HTML viene vacío, se declara un bloque `api` con su raíz, cabeceras (`Origin`, `Referer`, `User-Agent`), catálogos, rutas de búsqueda/detalle/episodios/streams y, si hace falta, un proxy propio para APIs tras Cloudflare. El README trae una configuración de trabajo completa (JustAnime) lista para pegar en *Add scraper*: con ella el sitio aparece en Home y Search.

La distinción importa al fichar: un scraper HTML se rompe cuando el sitio cambia su marcado; un scraper de API se rompe cuando cambia el contrato JSON. Ninguno de los dos modos declara idioma ni autorización en esta pieza.

### CloudStream `.cs3` (etapa 2 ✅)

El cargador es una capa de compatibilidad nativa con la API de cloudstream3 (MainAPI, modelos, fábricas, `nicehttp` como `app`, M3u8Helper, loadExtractor, WebViewResolver, CloudflareKiller). Se instala un repo entero pegando su `repo.json`, o un `.cs3` suelto por URL o fichero; la instalación es verificada por checksum, los repos guardados persisten entre reinicios y los ficheros viven en el almacenamiento privado de la app (`filesDir/cs3/`). Un solo `.cs3` puede registrar varios proveedores, cada uno con su tarjeta, interruptor y borrado propios.

### SkyStream (etapa 3 en curso)

Declarado en la primera lista de ecosistemas del README y, a la vez, «still to come» en el roadmap: los *shims* de SkyStream están pendientes dentro de la etapa 3. Se ficha como anunciado, no como disponible.

### Vega providers

Los scrapers de Vega son módulos CommonJS que Hikari ejecuta en un motor embebido (documento `docs/VEGA.md` del repositorio). El repo oficial `Zenda-Cross/vega-providers` ya viene cargado en Extensions → *Vega repos*; añadir otro repo es pegar la URL de su `manifest.json` (o el nombre corto `vega`).

## Extensiones oficiales: los dos repos del propio Hikari

Además de los ecosistemas invitados, Hikari publica dos repos oficiales de extensiones instalables con un toque. Ambos listados se contaron el 1 de enero de 2027 desde sus `repo.json` públicos:

### Repo `.hiki` (extensiones nativas)

`hikari-extensions` publica un `repo.json` con **205 plugins** al corte. Por tipo declarado en el propio listado: `movie` a secas 154, `series,movie` 47 y `movie,tv` 4. Por familia de nombre: 71 empiezan con el prefijo `phisher-`, 34 con `cncverse-` y 4 con `anime-`; el resto son nombres sueltos de proveedores. Ejemplos fichados con su versión y tipos tal como los declara el listado: **Anime4i** v2 (`series,movie`), **Anime** v3 (`movie,tv`), **Castle TV** v3 (`movie,tv`) y **AniKoto** v2 (`series,movie`).

Cómo se añade: pestaña Extensions → *Add Hikari repo* → pegar la URL del `repo.json` (o incluso un enlace corto `github.com/owner/repo`: la app localiza el `repo.json` sola) → tocar la tarjeta del repo → *Install* junto a cada extensión. Aparecen al momento en Home y Search.

**Hueco metodológico de esta casa:** el `repo.json` declara nombre, URL, versión y `tvTypes`, pero **no declara idioma ni marca de adulto por plugin**. Por tanto ningún plugin de esta lista se anota aquí como «en español» ni como «sin adulto» por el nombre: eso sería inventar el dato que el índice no trae (la misma vara que en la Publicación 25, donde el índice sí declara `language`). Que haya proveedores con nombres de contenido adulto en la lista general no se certifica ni se niega plugin por plugin desde este documento.

### Repo `.cs3` (CloudStream)

`codegeasse-cloudstream-repos` publica su `repo.json` apuntando a una lista con **34 proveedores** al corte (entre ellos AniKageProvider, AnikotoProvider, Anime4iProvider, AnimeKhorProvider, AnimeXinProvider y AninekoProvider). La instalación es verificada por checksum y cada proveedor se puede instalar o desinstalar con un toque, persistiendo entre reinicios.

## La cadena de video: del tronco Mihon a AniZen y Hikari

La cadena que se ficha en la Publicación 23 sigue vigente al corte, y Hikari se sitúa frente a ella así:

### El tronco: Mihon (lectura)

La casa común de la que cuelga la familia es un lector de manga. Su tarea es leer páginas con extensiones de origen; el video llega después, por derivación. La ficha completa está en las Publicaciones 23 y 24; aquí basta la posición: sin el tronco no hay cadena que contar.

### El puente: Aniyomi (lectura + video)

Aniyomi añadió la reproducción de video sobre la misma idea de extensiones, separando sede de lectura y sede de anime. Es el momento en que «fuente en español» empieza a significar dos veces: paquete de lectura con fuentes en español, y paquete de video con sede propia. Esa distinción gobierna todas las fichas de la Publicación 25.

### Los recortes y forks de video: Anikku, Animiru, AniZen

De ese puente salen recortes solo-video (Anikku dentro de la casa Komikku) y una generación de forks cuyo fichaje completo vive en la Publicación 23: Animiru (que cambió la licencia al volverse video puro), Animetail, Tadami, AniZen y Hikaru. Comparten el grafo de bifurcaciones: su parentesco se puede leer en GitHub campo `parent` por campo `parent`.

### Hikari: integrador independiente, no eslabón del grafo

Hikari **no figura en el grafo de forks de AniZen**: no tiene campo `parent` y su historial (creado el 16 de agosto de 2026) lo presenta como proyecto nuevo, no como continuación. Su documentación no habla de una base Aniyomi heredada, sino de ecosistemas integrados (Stremio, scrapers, CloudStream, Vega) con un roadmap por etapas propio: etapa 1 ✅ núcleo y reproductor Media3, etapa 2 ✅ cargador `.cs3`, etapa 3 en curso (descargas, favoritos/continuar viendo, controles personalizables; pendientes: *shims* de SkyStream, motor torrent vía infoHash de Stremio y Trakt).

El parentesco de Hikari con la cadena es, por tanto, **de tarea** (cliente de video en Android que reúne fuentes ajenas) y **no de código**. Contarlo como «otro fork de AniZen» sería repetir el error que esta casa ya corrigió una vez: sumar espejos como si fueran fuentes.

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
| **Manga / Cómic** | Páginas de lectura vía extensiones | Pestaña Manga en las capturas del README; ningún plugin oficial declara tipo manga en `tvTypes` (solo `movie`/`series`/`tv`) | La interfaz muestra la pestaña, pero el README no la describe como función al corte: queda como hueco declarado. El lector dedicado sigue siendo ShinKu (Pub. 24). |
| **Novela** | Texto | No declarada en el README ni en los listados oficiales | Ídem: sin capítulo propio al corte. |
| **IPTV / TV en vivo** | Canales y listas M3U vía proveedores | Proveedores M3U/IPTV dentro del repo oficial `.hiki` y pestaña IPTV en las capturas del README | El stream entra como cualquier otra fuente del reproductor; no hay guía electrónica propia declarada. |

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
- Conteos propios del 1 de enero de 2027 sobre los `repo.json` oficiales: 205 plugins `.hiki` (por tipo y por familia de nombre) y 34 proveedores `.cs3` de la lista pública enlazada.
- No se probó compilación, instalación ni reproducción en dispositivo.

## ⚖️ Veredicto

Hikari es una propuesta de reproductor universal atractiva para quien ya vive entre Stremio, CloudStream y scrapers. Su juventud y su licencia no cerrada son riesgos a considerar. Recomendado con condiciones: para quien verifica el artefacto y usa fuentes autorizadas; no para quien confunde la app con una autorización de contenido.

## 🕳️ Huecos declarados

- No se localizó archivo LICENSE con licencia SPDX cerrada al corte (API devuelve NOASSERTION).
- El README no publica versión mínima de Android.
- No se probó la app en dispositivo ni el funcionamiento de addons, scrapers o plugins.
- No se verificó la procedencia ni legalidad de los ecosistemas de terceros que integra.
- La pieza existe hoy solo en versión pública: sus variantes META y PRIVADA quedan para su pasada individual siguiente, sin darlas por hechas.
- El `repo.json` oficial `.hiki` no declara idioma ni marca de adulto por plugin; ninguna de las dos cosas se anota por el nombre.

## 🔁 Actualización y vigencia

**Nota del corte — 1 de enero de 2027:** datos de ficha reverificados el 1 de enero de 2027 contra la API de GitHub (estrellas, bifurcaciones, fechas, licencia, rama por defecto e incidencias abiertas), README completo leído el mismo día en su segunda pasada, y conteos propios de los repos oficiales de extensiones (`repo.json` `.hiki`: 205 plugins; lista `.cs3`: 34 proveedores). Si una ficha cambia (nueva etapa del roadmap, nuevos plugins, cambio de licencia), se reabre esa sola ficha con su fecha nueva; el resto de la pieza no se toca.

## ❓ Preguntas frecuentes

**¿De dónde salen los vídeos?** De lo que cada persona añada: un addon de Stremio por su URL, un scraper universal por sus reglas JSON, un plugin `.cs3`, un proveedor Vega o una extensión `.hiki` de los repos oficiales. Hikari es el reproductor y el marco; la fuente concreta es la que se instala, y su procedencia se juzga en esa ficha, no en esta app.

**¿Cómo reporto un fallo sin hacer capturas?** La app guarda en el dispositivo dos logs rotativos y un crash log con la traza completa y las últimas 300 líneas antes del fallo. En Ajustes → Logs & diagnostics se puede compartir todo (o un solo fichero) junto al mensaje; nada se sube hasta que se toca Share o Save.

**¿Qué hay de CloudStream y de SkyStream?** CloudStream `.cs3` está hecho (etapa 2 ✅): cargador compatible con la API de cloudstream3, instalación verificada por checksum y persistencia entre reinicios. SkyStream está anunciado para la etapa 3, aún en curso: sus *shims* están pendientes, así que se ficha como prometido, no como disponible.

**¿Y el manga?** Las capturas del README muestran una pestaña Manga, pero el README no la describe como función y ningún plugin oficial declara tipo manga en sus `tvTypes`: queda declarado como hueco. Para leer manga, la pieza dedicada es la 24 (ShinKu).

## 🔗 Enlaces

- Repositorio: https://github.com/codegeasse1/hikari
- Releases: https://github.com/codegeasse1/hikari/releases/latest
- Repo oficial de extensiones `.hiki`: https://github.com/codegeasse1/hikari-extensions
- Repo oficial `.cs3`: https://github.com/codegeasse1/codegeasse-cloudstream-repos
- Telegram (grupo): https://t.me/CodegeasseHikari
- Telegram (canal de anuncios): https://t.me/DiscussionHikari
- Discord: https://discord.gg/h8cDgZGY9p
- Reddit: https://www.reddit.com/r/HikariApp/
- Vega providers: https://github.com/Zenda-Cross/vega-providers

😄 **Meme de la casa**

—Busqué un addon y volví con cinco ecosistemas en una sola pantalla.
—Y con la costumbre de preguntar de dónde sale cada fuente antes de darle al play.

*💓 La Bandita informa a partir de fuentes fechadas.*

Remate propio: quien nombra reproductor, ecosistema y fuente por separado ya ha empezado a decidir mejor que quien confunde la app con una autorización.

## 🗒️ Notas al pie

- (1-ene-2027) Del corte: la ficha de Hikari se releyó contra la API pública de GitHub por segunda vez el 1 de enero de 2027 (★259, 14 bifurcaciones, creada 2026-08-16, último push 2026-12-30, licencia NOASSERTION, 4 incidencias abiertas, rama `main`); el README completo se leyó en la misma pasada, incluidas sus secciones de extensiones oficiales, modos de scraper, roadmap y build.
- (1-ene-2027) De los conteos: los 205 plugins `.hiki` (154 `movie`, 47 `series,movie`, 4 `movie,tv`; familias `phisher-` 71, `cncverse-` 34) y los 34 proveedores `.cs3` son conteos propios de esa fecha sobre los `repo.json` públicos enlazados; caducan con el primer commit posterior de esos repos.
- (1-ene-2027) Pendiente declarado: esta pieza existe hoy solo en versión pública; sus variantes META y PRIVADA, y la prueba de la app en un dispositivo concreto, quedan para su pasada individual siguiente, sin darlas por hechas.

### Caso de evaluación: el addon sin manifest

Un addon de Stremio que no sirve su `manifest.json` no se puede añadir, por muy buena que sea su dirección: la URL bonita no basta, hace falta el manifiesto. La fila del cuaderno cambia de orden: primero comprobar que el addon se anuncia bien, después juzgar su catálogo.

### Lente de decisión: reproductor frente a autorización

La licencia «Other» de la aplicación y el derecho sobre lo que reproduce son dos preguntas distintas, como en el resto de la casa: formato ≠ procedencia ≠ autorización. Que el reproductor sea el mismo no hace equivalentes dos fuentes distintas.
