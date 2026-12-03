# Project Nox · contexto verificado y plan de trabajo

Leído del código y de la API el 2026-12-03. **Cada cifra lleva de dónde sale.** Lo que no he
comprobado va marcado como no comprobado.

> Nota de entorno: `/opt` se borró entre sesiones (vuelve a ser de `root`). Los clones de esta sesión
> están en `/home/user/trabajo/`, que **sí** persiste. Los clones anteriores (`/opt/trabajo/kt`) ya no
> existen; hay que reclonar cuando haga falta.

---

## 1. La organización, según su propia web

`https://projectnox-org.github.io/` — portal institucional, 14 proyectos, actualizado el 2026-12-03 a
las 09:14 UTC. Fundada por **Awerkori**. Licencias: **13 de 14 repositorios con AGPL-3.0**, y el
**Project Nox App en Apache-2.0** (por herencia del ciclo actual).

| Pieza | Repo | Licencia |
|---|---|---|
| App Android unificada (manga + anime + novel) | `project-nox-app` | Apache-2.0 |
| Plataforma web (SvelteKit) | `project-nox-manga` | AGPL-3.0 |
| **Tracker público de solicitudes** | `project-nox-tracker` | AGPL-3.0 |
| Catálogos de extensión: manga, anime, novel | `manga-extensoes`, `anime-extensoes`, `novel-extensoes` | AGPL-3.0 |
| Fuentes: manga, anime, novel | `manga-fonte-extensoes`, `anime-fonte-extensoes`, `novel-fonte-extensoes` | AGPL-3.0 |
| Ingesta de capítulos | `project-nox-importer` | AGPL-3.0 |
| **Skill para agentes de IA que crean extensiones** | `nox-extension-developer` | AGPL-3.0 |
| **Central de solicitudes** | `project-nox-requests` | AGPL-3.0 |

**Las novelas no son Kotlin**: `novel-fonte-extensoes` está en **TypeScript**, para LNReader. Es un
cuarto ecosistema, no una variante del de manga.

---

## 2. Donde está de verdad la demanda: `project-nox-requests`

Esto es lo que faltaba la sesión anterior, cuando dije que «no hay lista de deseos». **Sí la hay, y no
está en los issues de la app.** Los 10 «issues» abiertos de `project-nox-app` son todos PRs de
Dependabot; la demanda real vive aquí.

**82 solicitudes**, 80 cerradas y 2 abiertas. Por tipo:

| Tipo | Total | Cerradas | Abiertas |
|---|---|---|---|
| Problema en una extensión | 45 | 44 | 1 |
| Extensión nueva | 28 | 27 | 1 |
| Cambio de dominio | 6 | 6 | 0 |
| Fuente desaparecida | 1 | 1 | 0 |
| Sugerencia | 2 | 2 | 0 |

**Qué se rompe más**, contado **solo sobre el título** (los cuerpos usan plantilla y contaminan el
recuento — la primera pasada daba 45/45 «reproducción/vídeo», que era un artefacto del desplegable de
la plantilla):

| Categoría | Casos |
|---|---|
| Bloqueo por IP / Cloudflare | 8 |
| Login / contraseña en la extensión | 3 |
| «No carga» / error genérico | 5 |
| Otro (dominio, capítulos desordenados, etc.) | 29 |

Las dos únicas **sugerencias de producto** son la misma cosa dos veces: *«no tener que entrar al WebView
y loguearse cada vez»* (#151 Hanami Heaven, #144 Blackout Comics). Es decir: **la persistencia de sesión
en extensiones es la petición de producto más repetida del proyecto**, y no es un bug de una web.

---

## 3. El estado real de las extensiones (medido, no estimado)

| Repositorio | Extensión es | `src/<idioma>/` |
|---|---|---|
| `manga-fonte-extensoes` | 14.994 ficheros, 86 multiséñor en `lib-multisrc` | **1.792** carpetas |
| `anime-fonte-extensoes` | HEAD `671663a` | **274** carpetas |

Hay más extensiones de manga que de anime, y las de manga ya son un fork mantenido al día
(HEAD `bc40b603 Sync upstream`). El trabajo de «clonar extensiones de anime y manga» está, por tanto,
**muy avanzado**: lo que falta es lo que la web llama el desarrollo completo, no el arranque.

### Lo que no encaja: Kisara

`https://github.com/ifritraen/kisara` **no es una extensión**. Es un lector de manga completo.

| Hecho | Dato |
|---|---|
| Qué es | Fork de **Komikku** → Mihon + TachiyomiSY, Android, minSdk 26 |
| Tamaño | 4.095 ficheros, 97 MB, HEAD `d121a8d` |
| Módulos | 16 (`app`, `source-api`, `i18n-kmk`, `i18n-sy`, `telemetry`, `macrobenchmark`…) |
| `applicationId` | `com.raen.kisara` (+ `.beta`, `.alpha`, `.dev`, `.rt`, `.foss`) |
| `namespace` | `eu.kanade.tachiyomi`, **conservado a propósito** para la ABI de extensiones |
| Licencia | **Apache-2.0** |
| Su propia guía | `AGENTS.md` de 53 líneas con reglas obligatorias para agentes |

**Y no está en la organización Nox**: he buscado «kisara» en los 14.994 ficheros de
`manga-fonte-extensoes` y en las 274 extensiones de anime, y **no aparece**. Es de otro autor
(`ifritraen`).

**Consecuencia para el encargo:** «clonar la extensión Kisara» no se puede hacer tal cual. Hay dos
lecturas y **no voy a elegir por ti**:

- **(A)** Si lo que se quiere es la *funcionalidad* de Kisara (lector de manga con sugerencias, Wireguard,
  transiciones, y su análisis de roturas de R8), entonces es trabajo de **app**, no de extensión, y
  choca con la decisión de proyecto Nox de conservar `eu.kanade.tachiyomi`: habría que decidir qué se
  trae y qué no.
- **(B)** Si lo que se quiere es una *fuente* llamada Kisara, necesito la URL del sitio: no existe en
  ninguno de los dos repos de fuentes.

**Lo que sí es oro, y es de Kisara:** su `docs/r8_extension_breakage_analysis.md` documenta con causa
raíz por qué las extensiones se rompen en builds con R8 activado — QuickJS por JNI, `JavaScriptEngine`
no preservado, `com.squareup.zstd` purgado, y las reglas de anime/novel que faltaban. Si Project Nox
compila release con R8, **ese documento es una lista de comprobación directa** para su
`proguard-rules.pro`.

---

## 4. Licencias: el punto que hay que resolver antes de mezclar código

| Código | Licencia | Qué implica si se copia a `project-nox-app` |
|---|---|---|
| App Nox | **Apache-2.0** | — |
| Manga/anime fuentes, importer, skill | **AGPL-3.0** | Copiar código AGPL dentro de la app Apache arrastra la obligación AGPL sobre ese código y su distribución |
| Kisara, Mihon, Komikku | **Apache-2.0** | Compatible con la app, conservando avisos |

**Esto no es un detalle burocrático**: la propia web presume de «13 de 14 con AGPL» y a la vez de que la
app es Apache-2.0. Mezclar los dos mundos sin criterio es exactamente el tipo de decisión que luego no
se puede deshacer. **Antes de portar nada de las fuentes a la app hay que decidir el sentido de la
licencia con el admin**, y por escrito.

---

## 5. Lo que Project Nox ya tiene y no hay que reinventar

- **Skill de extensioes para agentes**: `nox-extension-developer` (62 ficheros, Python + flake.nix),
  con un flujo obligatorio `PEDIDO -> INVESTIGACIÓN -> IMPLEMENTACIÓN -> TESTES -> CORRECCIONES ->
  COMPILACIÓN -> ENTREGA` y una regla que nos va a venir muy bien: **nunca entregar plantillas ni
  recomendaciones como trabajo terminado**, y clasificar honestamente lo no verificado
  (`FAIL`, `INCONCLUSIVE`, `BLOCKED`, `NOT_RUN`). Es la misma disciplina que traemos.
  Incluye compilación de APK en sandbox con Bubblewrap, `K2JVMCompiler -> d8 -> aapt2 -> apksigner`.
- **Tracker público** de solicitudes, alimentado por las plantillas de `project-nox-requests`.
- **Catálogos** con instalación de un toque para Mihon, Aniyomi y LNReader.

---

## 6. Plan propuesto, en orden de valor y de riesgo

| # | Trabajo | Por qué primero | Riesgo |
|---|---|---|---|
| **1** | **Persistencia de sesión en extensiones** (las 2 sugerencias, #151 y #144, más los 3 de login) | Es la demanda de producto más repetida y **no es un bug de una web**: es una capacidad que falta | Medio: toca `WebView`/cookies y hay que decidir dónde se guardan |
| **2** | **Bloqueos por IP/Cloudflare** (8 casos) | El mayor bloque de fallos repetidos | Alto: puede requerir cambios de arquitectura de red |
| **3** | **Aplicar la lista de R8 de Kisara** a la app | Si compilan con R8, es una fuente de roturas ya diagnosticada | Bajo: solo `proguard-rules.pro` + verificación |
| **4** | **Decidir qué es «Kisara»** para Nox (opción A o B) | Sin esto, el encargo de clonarla no tiene forma | Bloqueado por tu respuesta |
| **5** | **Puente Kototoro ↔ ShinKu** (issue #61 de ShinKu) | Une dos proyectos ya leídos y no depende de Nox | Bajo |
| **6** | **Motor de vídeo**: Kisara trae un plan de modernización por fases comparando contra AniZen y Tadami; Nox tiene mpv + Anime4K | Es donde la GPU ya trabaja y donde el rendimiento se nota | Medio |

## 7. Lo que necesito para seguir sin adivinar

1. **Kisara: opción A o B**, y si es B, la URL del sitio.
2. **Quién es el admin** de Project Nox en GitHub y **con qué cuenta tenemos permiso de escritura**
   (Awerkori figura como fundador; ¿es Felipe?).
3. **Licencia**: ¿se puede portar código AGPL de las fuentes a la app Apache, o se mantienen separados?
4. **Y la pregunta de fondo**: de las seis filas del plan, ¿empezamos por la 1 o hay una necesidad
   concreta de tu amigo que no esté en esta lista?
