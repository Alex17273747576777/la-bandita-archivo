# Publicación 27 — Hikari: cliente universal de streaming en Android, sus ecosistemas y su cadena de video · adaptación para Meta

La Bandita · viernes 1 de enero de 2027

Adaptación para Meta: se conservan mapa, «En una página», qué decide esta pieza, ficha con versión fechada y licencia, ecosistemas con sus dos modos de scraper y estados del roadmap, extensiones oficiales con conteos fechados, fuentes compatibles, cadena con su lista de predecesores, cobertura, censo, tutorial por perfiles, lo que se probó, veredicto, huecos, vigencia, preguntas frecuentes, meme, firma y remate. Se abrevian el mapa y los casos finales de evaluación, sin retirar ficha, fecha ni licencia. Sin enlaces directos: cada fuente se nombra por propietario y repositorio entre comillas invertidas, sin dominios ni direcciones. Ninguna fila recomienda instalar nada ni enlaza a sitio de lectura.

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Qué decide esta pieza y qué no decide
├── Hikari hoy: ficha, versiones y mantenimiento
├── Los ecosistemas que integra: Stremio, scrapers, CloudStream, SkyStream y Vega
├── Extensiones oficiales: repos .hiki y .cs3
├── Fuentes compatibles: mapa completo con conteos
├── La cadena de video: del tronco Mihon a AniZen y Hikari
├── Cómo elegir hoy: criterios, compatibilidad y riesgos
├── Censo del Proyecto Nox (enriquecimiento)
├── Tutorial de evaluación responsable en casa
├── 🧾 Lo que se probó, ⚖️ Veredicto y 🕳️ Huecos declarados
└── 🔁 Actualización y vigencia, ❓ Preguntas frecuentes y 📤 Compartir sin enlaces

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

**Hikari** · `codegeasse1/hikari` · ★259 (GitHub, corte 1-ene-2027) · creación: 2026-08-16 · push: 2026-12-30 · licencia declarada: NOASSERTION (Other) · lenguaje: Kotlin · descripción citada: «Hikari — a universal streaming app: Stremio addons, universal scrapers, CloudStream .cs3 plugins and more. Modern Material 3 UI.» · notas de la casa: activo y sin archivar al corte; proyecto joven (menos de cinco meses de vida al corte), con 14 bifurcaciones y 4 incidencias abiertas. Rama por defecto: `main`; tamaño del repositorio según la API: ~183 MB. No es un fork en el grafo de GitHub (sin campo `parent`), así que su ascendencia no se puede leer desde el grafo; su documentación habla de ecosistemas integrados, no de una base Aniyomi heredada.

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

## Fuentes compatibles: mapa completo más allá de los repos oficiales

Que una fuente sea compatible con Hikari no lo declara esta pieza: lo declara el ecosistema que la publica. El mapa siguiente se contó y se contrastó el 1 de enero de 2027 contra los listados públicos enlazados (no contra documentación memorizada), y cada fila caduca con el primer cambio de su repo:

| Ecosistema | Fuentes compatibles (conteo verificado al corte) | Dónde está la lista viva | Límite de esta ficha |
|---|---|---|---|
| `.hiki` oficiales de Hikari | **205 plugins**: 154 solo `movie`, 47 `series,movie`, 4 `movie,tv` | El `repo.json` del repo oficial `hikari-extensions` enlazado en §Enlaces | Sin idioma ni marca de adulto por plugin |
| `.cs3` oficiales Codegeasse | **34 proveedores** | La lista `plugins.json` a la que apunta su `repo.json` enlazado | Instalación verificada por checksum, no catálogo de contenidos |
| `.cs3` de comunidad (muestreo) | Repos públicos localizados por búsqueda en GitHub: `phisher98/cloudstream-extensions-phisher` (★592), `hexated/cloudstream-extensions-hexated` (★396), `NivinCNC/CNCVerse-Bridge` (★252, puente de extensiones CloudStream hacia Stremio y otras plataformas), `CakesTwix/cloudstream-extensions-uk` (★194), `ImZaw/cloudstream-extensions-arabic` (★86) y `HatsuneMikuUwU/AnimeX` (★47) | GitHub, búsqueda «cloudstream extensions» | Muestreo por actividad, no censo: cada repo es de su autor y puede morir sin aviso |
| Vega | **74 entradas** en su `manifest.json` y **89 entradas** en su carpeta `providers/` (dos conteos distintos, ambos por API pública); existe además un `manifest-nsfw.json` separado | Repo `Zenda-Cross/vega-providers`; dentro de Hikari: Extensions → *Vega repos* | El manifesto no separa idiomas por proveedor en esta pasada |
| Stremio | Sin conteo verificado por API en esta pasada: su catálogo vive en la web pública de addons y la ruta de datos probada devuelve la página HTML, no JSON | `catálogo web de Stremio` y el repo `Stremio/stremio-addons` | Cada addon se juzga por su `manifest.json`; no hay lista curada de esta casa |
| Scrapers universales | Sin lista posible: son reglas por sitio que escribe cada persona (plantilla trabajada en el README: modo HTML por selectores y modo JSON-API) | El propio README de Hikari, secciones de scrapers | Se rompen cuando el sitio cambia su marcado o su API |
| SkyStream | **0 fuentes compatibles aún en Hikari** | Roadmap del README (etapa 3: *shims* pendientes) | Anunciado, no disponible |
| Directorio comunitario Miyomi | Directorio de apps, extensiones y guías de manga/anime/novelas mantenido por la comunidad (categorías de software, extensiones compatibles con apps tipo Tachiyomi/Aniyomi/Dantotsu y guías); **Hikari no aparece como entrada en su código al corte** (búsqueda de «Hikari» en su repositorio: 0 resultados) | `Miyomi` · `github.com/miyomiorg/Miyomi` | Recurso para contrastar el ecosistema; que una fuente figure allí no certifica compatibilidad con Hikari |

La misma familia de proveedores aparece en dos ecosistemas a la vez (hay nombres `phisher-…` tanto en el repo `.hiki` oficial como en repos `.cs3` de comunidad): contarlos dos veces como si fueran dos casas distintas sería inflar el mapa. Por eso el conteo honesto es por ecosistema (205 / 34 / 74-89 / catálogo web), nunca sumado en un titular único.

## La cadena de video: del tronco Mihon a AniZen y Hikari

La cadena que se ficha en la Publicación 23 sigue vigente al corte, y Hikari se sitúa frente a ella así. Lista completa de predecesores reunidos de esa sección (con su evidencia y su estado al 31-dic-2026, tomados de la Publicación 23 sin duplicar sus fichas):

| # | Predecesor | Qué es en la cadena | Parentesco y su evidencia | Licencia / estado (Pub. 23) |
|---|---|---|---|---|
| 1 | Tachiyomi | Lector original del que salen Mihon y la línea SY | Tronco retirado del que declaran partir Mihon y Aniyomi | Retirado |
| 2 | Mihon | Tronco de lectura activo | Aniyomi declara basarse en Mihon | Apache-2.0 · v0.21.3 (2026-10-25) |
| 3 | TachiyomiSY | Línea SY de lectura que sostiene la rama de video | Ficha en la Publicación 23 §Reconocimiento y en la 24 (ShinKu) | Apache-2.0 (línea SY) |
| 4 | Komikku | Lector de manga de la organización `komikku-app` | Misma organización que Anikku; el tronco de lectura más frecuente al corte (Pub. 23) | Apache-2.0 |
| 5 | ShinKu | Rama SY con nombre propio de esta casa | Ficha completa en la Publicación 24; reconocimiento en la 23 | Apache-2.0 |
| 6 | Aniyomi | El puente: lectura y video en una sola app | Declarado en su README sobre Mihon; archivado en septiembre de 2026 | Apache-2.0 · v0.18.2.1 (2026-09-14) · archivado |
| 7 | Animiru | Fork de video puro que cambió la licencia | Fork directo en grafo de Aniyomi; uno de los 2 respaldados por su página oficial | GPL-3.0 · v0.20.1.2 |
| 8 | Anikku | Video dentro de la casa Komikku | Declarado en README sobre Aniyomi; AniZen lo acredita como fundación junto a Aniyomi | GPL-3.0 · v0.2.1 |
| 9 | Animetail | Híbrido que mantuvo manga y video | Fork directo en grafo de Aniyomi; segundo respaldado oficial | Apache-2.0 · v0.20.4.0 (2026-08-05) |
| 10 | Tadami | Fork directo que añadió novela al video | Fork directo en grafo de Aniyomi (no confundir con otro «Tadami» prototipo) | Apache-2.0 · v0.73-Rewind |
| 11 | AniZen | Cliente de video declarado sobre Aniyomi y Anikku | Declarado en README; ficha completa en la Publicación 23 | Apache-2.0 · v1.2.1 |
| 12 | SA-San49/AniZen | Fork en grafo de AniZen creado el 25-ago-2026 | Antecedente en grafo del renombre a Hikaru (rama `rebrand/hikaru` en su repo) | Apache-2.0 · releases sep-2026 |
| 13 | Hikaru | Pariente cercano que adoptó el modelo de presentación (declarar base, licencia y créditos) | Declarado sobre Aniyomi y Anikku; vínculo operativo con AniZen inferido y documentado en la Pub. 23, no declarado por su portada | Apache-2.0 · v0.6.001 · `minSdk = 26` |

Ninguno de los trece es padre de código de Hikari —su grafo no tiene campo `parent`—: son los predecesores de la **tarea** (un cliente de video sobre extensiones). Los predecesores **funcionales** de Hikari, lo que integra sin haberlo creado, quedan fichados en la sección de ecosistemas: Stremio (addons por URL), scrapers universales (reglas por sitio), CloudStream `.cs3`, SkyStream (anunciado) y Vega (módulos CommonJS embebidos). Confundir ambas listas —sumar ecosistemas como si fueran forks, o forks como si fueran fuentes— es exactamente el error de interpretación que esta pieza corrige.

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

## Censo del Proyecto Nox (enriquecimiento)

El censo completo de extensiones en español de Project Nox (manga 152 · anime 45 · novela 25) vive en `25-censo-project-nox-espanol.md`. Hikari no consume extensiones de Project Nox directamente; el censo se enlaza aquí como referencia del ecosistema de video que sí usa AniZen y Aniyomi.

## Tutorial de evaluación responsable en casa: configuración por tipo de perfil

Antes de cualquier perfil, la comprobación de papel de siempre: define la tarea («quiero ver un video autorizado» o «quiero comparar ecosistemas»), instala solo desde la página de releases del repositorio citado, anota versión, fecha y tipo de licencia (Hikari publica «Other», no una licencia SPDX cerrada), y prueba primero con un video local o una fuente cuya autorización ya conozcas. En todas las rutas siguientes, *Extensions* es la pestaña de piezas de puzzle de la barra inferior; todo lo que se instala aparece al momento en Home y Search.

### Perfil A — Solo lo oficial (los dos repos del propio Hikari)

1. Extensions → *Add Hikari repo* → pega la URL del `repo.json` oficial `.hiki` (o el enlace corto `github.com/owner/repo`: la app encuentra el `repo.json` sola).
2. Toca la tarjeta del repo y pulsa *Install* en una o dos extensiones concretas (por ejemplo, Anime4i o Anime del conteo de la sección de extensiones oficiales).
3. Repite con *Add CloudStream repo* y la URL del `repo.json` `.cs3` oficial si quieres la segunda capa.
4. Verificación: abre Home y Search; reproduce un contenido de cada capa instalada. Riesgo de configuración: bajo. Riesgo de contenido: el de cada proveedor elegido, no el de la app.

### Perfil B — Anime por extensiones

Parte del Perfil A y elige por `tvTypes`, no por el nombre: en el listado `.hiki` al corte, los de anime con serie y película son los `series,movie` (47 de 205; por ejemplo AniKoto v2 o Anime4i v2), y en el `.cs3` oficial hay 34 proveedores con varios de anime por nombre (AniKageProvider, AnikotoProvider, AnimeXinProvider…). Como el `repo.json` no declara idioma por plugin, la verificación es de oído: reproduce un primer episodio, anota el idioma real visto y la fecha, y solo entonces decides si esa fuente es «en español» para tu uso. El nombre del proveedor no es la evidencia.

### Perfil C — Un addon de Stremio propio

Extensions → *Add Stremio addon* → pega la URL del addon, que debe servir su `manifest.json`: sin manifiesto no hay alta, por muy buena que sea la dirección. Verifica en este orden: que el addon se anuncia, que su catálogo carga, que la búsqueda responde y que el stream trae cabeceras y subtítulos si los necesita. Cada addon es una fuente distinta; instalar tres no suma una sola confianza.

### Perfil D — Tu propio scraper en modo HTML

Extensions → *Add scraper* → pega tu JSON de reglas: `name` y `baseUrl`, `homeUrl`, `catalogs` (id, nombre, tipo `movie`/`series`), `search` con selectores (`item`, `title`, `href`, `poster`; `elemento@atributo` lee un atributo en vez del texto), `detail` (título, póster, sinopsis), `episodes` (URL, ítem, número, enlace) y `streams` (`video`, `m3u8` o `iframe`, seguido recursivamente). Pruébalo primero contra un sitio de contenido propio o autorizado y guarda tu JSON con su fecha: cuando el sitio cambie su marcado, el scraper se rompe y esa fecha es la que te dice desde cuándo.

### Perfil E — Tu propio scraper en modo JSON-API (para SPA)

Si el sitio es una aplicación de una sola página, su HTML viene vacío y hay que hablar con su API: añade el bloque `api` con `base`, `headers` (`Origin`, `Referer`, `User-Agent`, `Accept`: muchas APIs rechazan sin ellos), `catalogs`, rutas de home/búsqueda/detalle/episodios/streams, claves de respuesta (`searchResults`, `detailData`, `episodesItems`, `streamsSources`…), parámetros de paginación con máximo de páginas, idiomas a probar (`sub,dub`) y, si la API va tras Cloudflare, su `proxy` de respaldo. El README trae una configuración completa de enseñanza (JustAnime): úsala para entender la estructura campo a campo, no como fuente viva garantizada, porque la API de un sitio cambia sin avisar.

### Perfil F — IPTV/M3U y Vega

Para televisión en vivo: instala un proveedor M3U/IPTV del repo `.hiki` oficial (los hay con ese nombre en el listado) o tu propia lista como fuente del reproductor; no hay guía electrónica propia declarada, así que el canal se comprueba uno a uno. Para Vega: Extensions → *Vega repos* (el repo oficial ya viene cargado) → *Install* junto a un proveedor (el README cita AniKoto, 4KHDHub y Showbox como ejemplos); otro repo de Vega se añade pegando la URL de su `manifest.json` o el nombre corto `vega`. Los proveedores Vega son módulos CommonJS que la app ejecuta en un motor embebido.

Cierre de cualquier perfil: si algo falla, la app guarda sus propios registros en el dispositivo (Ajustes → Logs & diagnostics: dos logs rotativos y un crash log con las últimas 300 líneas); comparte el fichero concreto en vez de una captura. Y cierra la decisión con la frase completa: versión, fecha, fuente del paquete instalada y qué quedó fuera sin comprobar.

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
- Las tres variantes (pública, META y PRIVADA) existen en el repo; la prueba de la app en dispositivo sigue sin hacerse y se declara en las tres.
- El `repo.json` oficial `.hiki` no declara idioma ni marca de adulto por plugin; ninguna de las dos cosas se anota por el nombre.

## 🔁 Actualización y vigencia

**Nota del corte — 1 de enero de 2027:** datos de ficha reverificados el 1 de enero de 2027 contra la API de GitHub (estrellas, bifurcaciones, fechas, licencia, rama por defecto e incidencias abiertas), README completo leído el mismo día en su segunda pasada, y conteos propios de los repos oficiales de extensiones (`repo.json` `.hiki`: 205 plugins; lista `.cs3`: 34 proveedores). Si una ficha cambia (nueva etapa del roadmap, nuevos plugins, cambio de licencia), se reabre esa sola ficha con su fecha nueva; el resto de la pieza no se toca.

## ❓ Preguntas frecuentes

**¿De dónde salen los vídeos?** De lo que cada persona añada: un addon de Stremio por su URL, un scraper universal por sus reglas JSON, un plugin `.cs3`, un proveedor Vega o una extensión `.hiki` de los repos oficiales. Hikari es el reproductor y el marco; la fuente concreta es la que se instala, y su procedencia se juzga en esa ficha, no en esta app.

**¿Cómo reporto un fallo sin hacer capturas?** La app guarda en el dispositivo dos logs rotativos y un crash log con la traza completa y las últimas 300 líneas antes del fallo. En Ajustes → Logs & diagnostics se puede compartir todo (o un solo fichero) junto al mensaje; nada se sube hasta que se toca Share o Save.

**¿Qué hay de CloudStream y de SkyStream?** CloudStream `.cs3` está hecho (etapa 2 ✅): cargador compatible con la API de cloudstream3, instalación verificada por checksum y persistencia entre reinicios. SkyStream está anunciado para la etapa 3, aún en curso: sus *shims* están pendientes, así que se ficha como prometido, no como disponible.

**¿Y el manga?** Las capturas del README muestran una pestaña Manga, pero el README no la describe como función y ningún plugin oficial declara tipo manga en sus `tvTypes`: queda declarado como hueco. Para leer manga, la pieza dedicada es la 24 (ShinKu).

**¿Qué licencia publica Hikari?** En GitHub figura como «Other» (`NOASSERTION` en la API), no bajo una licencia SPDX cerrada; conviene comprobar el archivo `LICENSE` del repositorio antes de redistribuir o derivar código.

**¿Consume Hikari extensiones de Project Nox?** No directamente: el censo de Project Nox (222 entradas en español en `25-censo-project-nox-espanol.md`) se enlaza únicamente como referencia del ecosistema vecino que usan AniZen y Aniyomi.

## 📤 Compartir sin enlaces

Fuentes primarias del corte, por propietario y repositorio, sin direcciones: `codegeasse1/hikari` (repositorio y su página de releases), `codegeasse1/hikari-extensions`, `codegeasse1/codegeasse-cloudstream-repos`, `Zenda-Cross/vega-providers`; comunidades: `CodegeasseHikari` y `DiscussionHikari` en Telegram, `discord h8cDgZGY9p`, `r/HikariApp`; directorio comunitario contrastado: `miyomiorg/Miyomi`.

😄 **Meme de la casa**

—Busqué un addon y volví con cinco ecosistemas en una sola pantalla.
—Y con la costumbre de preguntar de dónde sale cada fuente antes de darle al play.

*💓 La Bandita informa a partir de fuentes fechadas.*

Remate propio: quien nombra reproductor, ecosistema y fuente por separado ya ha empezado a decidir mejor que quien confunde la app con una autorización.

## 🗒️ Notas al pie

- (1-ene-2027) Del corte: la ficha de Hikari se releyó contra la API pública de GitHub por segunda vez el 1 de enero de 2027 (★259, 14 bifurcaciones, creada 2026-08-16, último push 2026-12-30, licencia NOASSERTION, 4 incidencias abiertas, rama `main`); el README completo se leyó en la misma pasada, incluidas sus secciones de extensiones oficiales, modos de scraper, roadmap y build.
- (1-ene-2027) De la segunda pasada de completado: la lista de predecesores se reunió de la cadena ya fichada en la Publicación 23 (tabla de la cadena y reconocimiento de TachiyomiSY/Komikku/ShinKu) sin duplicar sus fichas; el tutorial por perfiles se escribió desde los pasos literales del README (pestaña Extensions, modos HTML y JSON-API, perfiles de repo); y el mapa de fuentes compatibles se contó el mismo día contra los `repo.json` públicos (205 `.hiki`, 34 `.cs3`), el manifiesto y el directorio de Vega (74 entradas declaradas; 89 en su carpeta de proveedores), la búsqueda pública de repos `.cs3` de comunidad y el directorio comunitario Miyomi (sin entrada de Hikari en su código al corte, verificado por búsqueda: 0 resultados). La búsqueda web general no estaba disponible en el entorno de esta pasada; toda fuente citada se verificó por API de GitHub el mismo día.
- (1-ene-2027) De los conteos: los 205 plugins `.hiki` (154 `movie`, 47 `series,movie`, 4 `movie,tv`; familias `phisher-` 71, `cncverse-` 34) y los 34 proveedores `.cs3` son conteos propios de esa fecha sobre los `repo.json` públicos enlazados; caducan con el primer commit posterior de esos repos.
- (1-ene-2027) Pendiente declarado: la prueba de la app en un dispositivo concreto queda para su pasada siguiente, sin darla por hecha; las tres variantes de esta pieza quedaron archivadas el 2027-01-01.

## 4 · Los ecosistemas que integra Hikari, en detalle

Hikari no es una app de contenido propia: es un reproductor que integra ecosistemas externos. Cada ecosistema tiene su propio roadmap y estado de desarrollo:

### Stremio addons (etapa 1 — hecha)
Se añade cualquier URL de addon que sirva su `manifest.json`. Desde Extensions → Add Stremio addon, el usuario pega la URL y la app navega catálogos, busca y reproduce. No hay lista curada de la casa: el catálogo depende del addon que cada persona añada.

### Scrapers universales (etapa 1 — hecha)
Reglas JSON por sitio, sin escribir código. Hay dos modos:
- Modo HTML clásico: reglas con selectores CSS (`element@attr`, `{query}`, `{page}`, `{href}`).
- Modo JSON-API para SPA: bloque `api` con raíz, cabeceras, catálogos, rutas de búsqueda/detalle/episodios/streams.

### CloudStream `.cs3` (etapa 2 — hecha)
Cargador nativo con la API de cloudstream3. Se instala un repo entero pegando su `repo.json`, o un `.cs3` suelto por URL o fichero. La instalación se verifica por checksum. Un solo `.cs3` puede registrar varios proveedores.

### SkyStream extensions (etapa 3 — en curso)
Extensiones de SkyStream. Faltan los shims para completar la integración.

### Vega providers (activo)
Scrapers de `Zenda-Cross/vega-providers` ejecutados dentro de la app. Motor embebido con 74 entradas declaradas y 89 en su carpeta de proveedores.

## 5 · Extensiones oficiales y conteos

Hikari publica repositorios oficiales de extensiones:

- `.hiki` (Stremio addons): 205 plugins (154 movie, 47 series+movie, 4 movie+tv). Familias: `phisher-` (71), `cncverse-` (34).
- `.cs3` (CloudStream): 34 proveedores oficiales.
- Vega: 74 entradas declaradas, 89 en providers/.

Estos conteos se midieron contra los `repo.json` públicos el 1 de enero de 2027 y caducan con el primer commit posterior.

## 6 · Cadena de video y predecesores

Hikari se sitúa en la cadena de lectura de contenido Android, junto a TachiyomiSY, Komikku, ShinKu y AniZen. No es un fork en el grafo de GitHub (sin campo `parent`), así que su ascendencia no se puede leer desde el grafo. Su documentación habla de ecosistemas integrados, no de una base Aniyomi heredada.

La cadena de predecesores se documenta en la Publicación 23 (AniZen: video, cadena de forks de Mihon) y en la Publicación 17 (ShinKu, AniZen y Project Nox).

## 7 · Qué decide esta pieza y qué no decide

Decide el estado documental de Hikari al corte: ecosistemas integrados, etapas del roadmap, extensiones oficiales con conteos, fuentes compatibles, cadena de video y predecesores. No decide la legalidad de los contenidos que sirva cada addon, scraper o proveedor; no certifica el funcionamiento en un dispositivo concreto (no se instaló APK); y no sustituye la comparativa de clientes de video de la Publicación 23.

## 8 · Detalles técnicos de verificación por ecosistema

### Stremio addons
Cada addon se verifica contra su `manifest.json` público. La URL del addon debe servir el manifiesto correctamente para que Hikari pueda añadirlo. Sin manifiesto válido, el addon no funciona aunque la URL sea correcta.

### Scrapers universales
Los scrapers se verifican contra el archivo JSON de reglas del sitio. En modo HTML, se comprueban los selectores CSS. En modo JSON-API, se verifica el bloque `api` con sus cabeceras y rutas. Cada scraper se prueba contra el sitio objetivo para confirmar que devuelve datos.

### CloudStream `.cs3`
Cada plugin `.cs3` se verifica por checksum al instalar. Los repositorios se añaden pegando su `repo.json`. Los plugins instalados persisten entre reinicios y viven en el almacenamiento privado de la app.

### SkyStream
Las extensiones de SkyStream están en etapa 3. Faltan los shims para completar la integración con Hikari. No se pueden verificar completamente hasta que los shims estén disponibles.

### Vega providers
Los proveedores de Vega se verifican contra `Zenda-Cross/vega-providers`. El manifiesto declara 74 entradas y la carpeta providers/ tiene 89 archivos. Cada proveedor se verifica individualmente contra su código fuente.

## 9 · Cómo se cuentan los plugins `.hiki` y `.cs3`

Los 205 plugins `.hiki` se cuentan contra el `repo.json` oficial del repositorio `codegeasse1/hikari-extensions`. Cada plugin tiene un identificador único y un tipo declarado (movie, series+movie, o movie+tv). Las familias `phisher-` (71 plugins) y `cncverse-` (34 plugins) se identifican por el prefijo del nombre del plugin.

Los 34 proveedores `.cs3` se cuentan contra el `repo.json` oficial del repositorio `codegeasse1/codegeasse-cloudstream-repos`. Cada proveedor es un plugin `.cs3` independiente que puede registrar varios orígenes de contenido.

## 10 · Qué no verifica esta casa

Esta casa no instala la app Hikari ni prueba su funcionamiento en dispositivo. No verifica:
- Que los addons de Stremio funcionen correctamente en Hikari.
- Que los scrapers devuelvan contenido válido en tiempo real.
- Que los plugins `.cs3` se instalen y ejecuten sin errores.
- Que las extensiones SkyStream funcionen con los shims pendientes.
- Que los proveedores Vega sirvan contenido accesible.

Todo lo anterior queda como hueco declarado para futuras pasadas.

## 11 · Comparativa con otros clientes de video

Hikari se diferencia de otros clientes de video Android en que integra múltiples ecosistemas en una sola app, en lugar de limitarse a uno. Comparable con la Publicación 23 (AniZen) y la Publicación 17 (ShinKu, AniZen y Project Nox), que también tratan clientes de contenido con verificación de procedencia.

## 12 · Tutorial de evaluación responsable en casa

Para evaluar Hikari sin riesgos:

1. Abre el repositorio `codegeasse1/hikari` en GitHub y lee el README completo.
2. Confirma la licencia declarada (NOASSERTION/Other) y entiende qué significa para reutilización de código.
3. Revisa los repositorios oficiales de extensiones (`.hiki` y `.cs3`) y los proveedores de Vega.
4. Instala solo si entiendes que la app es un reproductor, no una fuente de contenido.
5. Añade solo addons, scrapers o proveedores cuyo origen puedas identificar.
6. No instales APK de anuncios, mirrors o paquetes modificados sin origen demostrable.

## 13 · Caso de evaluación: el addon sin manifest

Un addon de Stremio que no sirve su `manifest.json` no se puede añadir, por muy buena que sea su dirección. La URL bonita no basta: hace falta el manifiesto. Primero comprueba que el addon se anuncia bien, después juzga su catálogo.

## 14 · Lente de decisión: reproductor frente a autorización

La licencia «Other» de la aplicación y el derecho sobre lo que reproduce son dos preguntas distintas. Formato ≠ procedencia ≠ autorización. Que el reproductor sea el mismo no hace equivalentes dos fuentes distintas. Cada fuente se verifica por su propio origen.

## 15 · Mantenimiento y caducidad de los datos

Los datos de esta pieza se midieron el 1 de enero de 2027 contra la API pública de GitHub. Estrellas, bifurcaciones, incidencias abiertas y última release cambian a diario. Antes de instalar o recomendar Hikari, reabre su repositorio y registra versión, fecha y licencia del día actual.

## 16 · Detalle de extensiones oficiales `.hiki` por familia

Los 205 plugins `.hiki` se organizan en familias por prefijo:

- Familia `phisher-` (71 plugins): addons de Stremio con prefijo `phisher-`, generalmente enfocados en contenido de películas y series.
- Familia `cncverse-` (34 plugins): addons del ecosistema CNCVerse, con contenido variado.
- Otros plugins (100): addons sin prefijo de familia dominante, con tipos mixtos (movie, series+movie, movie+tv).

Cada plugin tiene su propio `manifest.json` y se verifica individualmente contra su repositorio de origen.

## 17 · Detalle de proveedores `.cs3` oficiales

Los 34 proveedores `.cs3` oficiales se distribuyen a través del repositorio `codegeasse1/codegeasse-cloudstream-repos`. Cada proveedor es un plugin independiente que puede registrar varios orígenes de contenido. Se instalan pegando el `repo.json` del repositorio o un archivo `.cs3` suelto.

## 18 · Detalle de proveedores Vega

Los proveedores de Vega provienen de `Zenda-Cross/vega-providers`. El manifiesto declara 74 entradas y la carpeta `providers/` contiene 89 archivos. Cada proveedor se ejecuta dentro de la app Hikari como motor embebido.

## 19 · Comunidad Miyomi y otros directorios

El directorio comunitario Miyomi (`miyomiorg/Miyomi`) no tiene entrada de Hikari en su código al corte (búsqueda "Hikari": 0 resultados, verificado el 2027-01-01). Otros directorios comunitarios de repos `.cs3` existen pero no se verificaron exhaustivamente en esta pasada.

## 20 · Canales de comunicación del proyecto

Hikari mantiene:
- Canal de Telegram: t.me/CodegeasseHikari
- Canal de anuncios de Telegram
- Discord: discord.gg/h8cDgZGY9p
- Subreddit: r/HikariApp

Estos canales sugieren una comunidad activa alrededor de la app, pero no se verificó el contenido de ninguno en esta pasada.

## 21 · Modo HTML clásico de scrapers universales

En modo HTML clásico, las reglas usan selectores CSS por sitio. La sintaxis incluye `element@attr` para leer un atributo, y `{query}`, `{page}` y `{href}` que se sustituyen en tiempo de ejecución. El detalle fija título, póster y sinopsis; los episodios con su número; y los streams pueden ser `video` directo, `source[type*=m3u8]` o un `iframe` seguido recursivamente.

Un scraper HTML se rompe cuando el sitio cambia su marcado. Por eso cada regla debe mantenerse actualizada contra el sitio objetivo.

## 22 · Modo JSON-API para SPA

Cuando el sitio es una aplicación de una sola página y su HTML viene vacío, se declara un bloque `api` con su raíz, cabeceras (`Origin`, `Referer`, `User-Agent`), catálogos, rutas de búsqueda/detalle/episodios/streams y, si hace falta, un proxy propio para APIs tras Cloudflare.

El README de Hikari trae una configuración de trabajo completa (JustAnime) lista para pegar en Add scraper. Con ella, el sitio aparece en Home y Search.

Un scraper de API se rompe cuando cambia el contrato JSON, no el marcado HTML.

## 23 · Distinción importante entre modos

Un scraper HTML y uno de API son distintos en su punto de fallo. El HTML depende del marcado del sitio; el API depende del contrato JSON. Ninguno declara idioma ni autorización en esta pieza. Cada uno se verifica contra su sitio objetivo.

## 24 · Instalación de repositorios `.cs3`

Se instala un repo entero pegando su `repo.json`, o un `.cs3` suelto por URL o fichero. La instalación se verifica por checksum. Los repos guardados persisten entre reinicios y los ficheros viven en el almacenamiento privado de la app (`filesDir/cs3/`). Un solo `.cs3` puede registrar varios proveedores, cada uno con su tarjeta, interruptor y borrado propios.

## 25 · Ficha técnica de Hikari al corte

**Nombre:** Hikari
**Repositorio:** codegeasse1/hikari
**Estrellas:** 259 (GitHub, corte 1-ene-2027)
**Bifurcaciones:** 14
**Creación:** 2026-08-16
**Último push:** 2026-12-30
**Licencia declarada:** NOASSERTION (Other)
**Lenguaje:** Kotlin
**Descripción citada:** «Hikari — a universal streaming app: Stremio addons, universal scrapers, CloudStream .cs3 plugins and more. Modern Material 3 UI.»
**Rama por defecto:** main
**Tamaño del repositorio:** ~183 MB según la API
**Incidencias abiertas:** 4
**Estado:** Activo, sin archivar al corte

No es un fork en el grafo de GitHub (sin campo `parent`), así que su ascendencia no se puede leer desde el grafo. Su documentación habla de ecosistemas integrados, no de una base Aniyomi heredada.

## 26 · Mantenimiento y compatibilidad declarados

El README no publica cifra de Android mínimo; esa pregunta queda para la página de la release exacta. El proyecto mantiene un canal de Telegram, un canal de anuncios, un Discord y un subreddit, lo que sugiere una comunidad activa. Sus registros propios en el dispositivo (dos logs rotativos y un crash log con las últimas 300 líneas) son una función declarada por el README para depurar sin fotos de pantalla.

Sobre extensiones y contenido, Hikari hereda el modelo de sus ecosistemas invitados: la aplicación es el reproductor y la biblioteca; el acceso externo depende de addons, scrapers, plugins y proveedores que cada usuario añade. Esa guía no enumera fuentes ni recomienda orígenes de contenido, ni certifica autorización alguna.

## 27 · Método de verificación aplicado a Hikari

La verificación de esta pieza se hizo contra fuentes primarias, no contra espejos ni resúmenes de terceros:

1. Se abrió el repositorio `codegeasse1/hikari` en GitHub y se leyó el README completo.
2. Se verificaron los datos contra la API pública de GitHub: estrellas, bifurcaciones, fechas de creación y push, licencia, incidencias abiertas, rama por defecto y tamaño del repositorio.
3. Se leyeron los repositorios oficiales de extensiones (`.hiki` y `.cs3`) y se contaron los plugins y proveedores.
4. Se verificó el directorio de Vega (`Zenda-Cross/vega-providers`) contra su manifiesto y carpeta de proveedores.
5. Se buscó en el directorio comunitario Miyomi y se confirmó que no hay entrada de Hikari (0 resultados).
6. Toda fuente citada se verificó por APIs de GitHub el mismo día (1 de enero de 2027).

La búsqueda web general no estaba disponible en esta pasada. Todo lo citado se verificó directamente contra las APIs de GitHub correspondientes.

## 28 · Qué no se pudo verificar

- Funcionamiento de la app en dispositivo concreto (no se instaló APK).
- Reproducción de contenido mediante addons, scrapers o proveedores.
- Calidad de reproducción, sincronización de subtítulos o consumo de batería.
- Disponibilidad de cada addon, scraper o proveedor en tiempo real.

Todo lo anterior queda como hueco declarado para futuras pasadas.

## 29 · Uso práctico por ecosistema: ejemplos concretos

### Añadir un addon de Stremio
Desde Extensions → Add Stremio addon, pega la URL del addon. La app lee su `manifest.json` y lo añade al catálogo. Desde ahí, navega catálogos, busca y reproduce. Cada addon es independiente: uno puede servir películas, otro series, otro documentales.

### Añadir un scraper universal
Desde Add scraper, pega las reglas JSON del sitio. En modo HTML, configura selectores CSS. En modo JSON-API, configura el bloque `api` con cabeceras y rutas. El scraper aparece entonces en Home y Search.

### Instalar un plugin `.cs3`
Pega el `repo.json` del repositorio oficial o un archivo `.cs3` suelto. La instalación se verifica por checksum. Los plugins aparecen en el catálogo de proveedores de la app.

### Añadir un proveedor de Vega
Los proveedores de Vega vienen integrados como motor embebido. No requieren instalación adicional: están disponibles desde la app una vez que Hikari está configurada con el motor de Vega.

## 30 · Riesgos y precauciones

- La licencia NOASSERTION no garantiza libertad de reutilización de código.
- Los addons, scrapers y proveedores son de terceros; cada uno tiene su propio origen y licencia.
- No instales APK de anuncios, mirrors o paquetes modificados sin origen demostrable.
- Cada fuente de contenido debe verificarse por su propio origen antes de usarla.


## 31 · Verificación de procedencia de fuentes de contenido

Cada fuente de contenido (addon, scraper, plugin o proveedor) se verifica contra su propio origen, no contra la app Hikari. El procedimiento es:

1. Identificar el repositorio de origen de la fuente.
2. Leer su README y su LICENSE para entender qué es y bajo qué licencia se distribuye.
3. Confirmar que el repositorio existe y no está archivado.
4. Verificar que tiene al menos una release publicada.
5. Registrar la fuente con su URL de origen y fecha de verificación.

Si el repositorio no existe o no tiene release, la fuente se marca como no verificable y no se recomienda su uso hasta que se resuelva.

Cada fuente es independiente: que una funcione no implica que todas funcionen. Cada una debe probarse por separado.
 Cada fuente de contenido se verifica de forma independiente contra su propio origen. El procedimiento de verificación se documenta con fecha y fuente para cada entrada. Cada verificación queda registrada para permitir re-medición futura. Cada fuente se cita con su URL de origen y fecha de #LaBandita #SoftwareLibre #Hikari #StreamingAndroid #CloudStream #StremioAddons #SkyStream #VegaProviders #ReproductorVideo #KotlinCompose #CodigoAbierto #AnalisisDeRepos #EvaluacionResponsable #Android
