# Paso 12 · Fase A — Alcance y fuentes verificadas · 2027-01-01

**Qué es esto.** El acta de alcance y verificación de fuentes de la tarea «Mejores extensiones en
español» (Paso 12), reconstruida el **2027-01-01, 07:04–07:08 AST (-04:00)**. Cierra solo la
Fase A: la pieza pública («Fase B») **no** se escribe aquí y queda para una fase posterior, tras
aceptación de Jarvis.

**Qué no es.** No es una recomendación de instalación ni un ranking. Ninguna fila de la tabla §2
certifica que una extensión funcione hoy contra su sitio destino, ni su firma, ni la licitud de
los contenidos que lee. Solo acredita qué índices existen hoy, qué devuelven y cuántas entradas
declaran idioma español según su propio campo `lang`/`language`.

**Base.** Repositorio `la-bandita-archivo`, rama `main`, HEAD
`a73efc751e9fc53502ae11bab64032f34d70bc2e` (limpio al abrir; `github` y `gitlab` en ese mismo
`HEAD` por `git ls-remote`). Verificación de fuentes con `gh api` (solo lectura) y descargas
`raw.githubusercontent.com` de los índices JSON del día; scripts y resúmenes crudos de los sondeos
quedan en `$TMPDIR/paso12-probe/` (`summary.json`, `summary2.json`, `summary3.json`,
`summary4.json`), fuera del repo y no commiteados. Sin tokens impresos en ningún fichero.

## Plantilla Feynman mini

**En palabras simples.** Cada app lectora es una tele sin antena: el catálogo A es el listín
impreso con las antenas (extensiones) y el idioma que cada antena declara. «En español» no es
que la app se llame de una forma u otra: es que el listín, en la fila de esa extensión, pone
`es` (manga/anime, código corto) o `Español` (novela, nombre completo) en su campo de idioma.
Si el listín no trae esa marca, la extensión no entra, aunque su nombre suene español.

**Ejemplo.** Hoy, `ProjectNox-org/manga-extensoes` trae 1.922 paquetes y 152 con `lang: "es"`;
en cambio su índice de anime trae 302 paquetes y 45 con `lang: "es"`. Los dos números salen de
contar el campo del índice del día, no de opinar sobre nombres de apps.

**Lo que aún no sé.** (a) Si cada extensión es «buena» (eso exige la matriz de la Fase B, §3, no
solo el idioma); (b) si funciona hoy contra su sitio (no se instaló nada); (c) el APK exacto de
cada candidata (la Fase B debe ficharlo paquete a paquete).

**Verificado así.** Cada catálogo A se abrió en su URL de índice real (§2): primero el README de
la rama publicada para localizar el índice, después el índice mismo (HTTP, total y conteo por
`lang`). Lo que respondió 404, 301 o 451 se anota con su código exacto; nada se rellenó por
analogía.

## 1 · Alcance exacto reconstruido (con citas)

### 1.1 Tema y semilla

- La única orden escrita del Paso 12 en el repo es la propuesta 1 del catálogo Nox:
  `taller-informes/catalogo-nox-repositorios-extensiones-2026-12-31.md:175` — «Cruce con
  «mejores extensiones en español» (tarea aparte, no adelantada aquí)»: ese catálogo aporta los
  repositorios candidatos y «la valoración por idioma/fuente deberá hacerse extensión a extensión
  contra cada catálogo A (índices `index.min.json`/`index.pb`) y nunca desde el nombre de la app».
- El mismo catálogo declara en `:5` que aquello «no es una recomendación de instalación ni una
  valoración de qué extensión en español conviene: eso queda para otra tarea». Esta Fase A es esa
  tarea en su mitad documental (alcance + fuentes); la valoración queda en la Fase B (§3).
- Perímetro del catálogo semilla (`:25-27`): tipos A (catálogo compilado), B (código-fuente),
  C (stubs), D (inspector) y E (herramienta); apps tratadas en la casa: Project Nox completa,
  Mihon y sucesores (Komikku, TachiyomiSY, ShinKu), Aniyomi/Anikku/AniZen y LNReader. Ecosistemas
  incompatibles (Kotatsu, Mangayomi, Shosetsu, Tsundoku/NovelSourcery, CloudStream) quedan fuera
  del perímetro principal.

### 1.2 Qué cuenta como «extensión en español» (definido hoy, contra cada índice)

No hay una definición única en el repo: hay **tres formatos de índice vivos**, cada uno con su
marca de idioma. La Fase B debe contar con la marca de cada formato y **declarar la unidad**
(paquete/APK o fuente individual), porque no coinciden:

| Formato de índice | Dónde vive hoy | Marca «en español» | Qué NO cuenta |
|---|---|---|---|
| `index.min.json` (manga/anime APK) | Project Nox, mojuru/anime, salmanbappi, yuzono/manga | `lang == "es"` en el paquete; a nivel fuente, `sources[].lang == "es"` | `all`, `other`, `none`, `pt-BR` |
| `index.json` (Keiyoushi y derivados) | keiyoushi, cuong-tran, cursed, Secozzi (`extensionList.extensions[].sources[].language`) | alguna fuente con `language == "es"`; se anota aparte el subcaso `packageName` con `.es.` y las fuentes `es-419` | `all` a secas, `es-419` mezclado sin declarar |
| `plugins.min.json` (novela LNReader) | LNReader oficial y Project Nox novela | `lang == "Español"` (nombre completo, no código) | `English` y demás endónimos |

Consecuencia práctica ya medida hoy: un mismo catálogo da tres cifras distintas según la unidad —
p. ej. Project Nox manga: paquetes `lang=="es"` = **152**, paquetes con alguna fuente `es` =
**223**, fuentes `es` = **228** (§2). La Fase B fijará su unidad antes de titular cantidad alguna;
prohibido titular un número sin decir la unidad y el catálogo.

### 1.3 Catálogos A concretos a cruzar (rutas/URLs de índice)

Los candidatos salen de las tablas del catálogo semilla (`:71-137`). De ellos, los tipo A con
índice descargable hoy son los de la tabla §2. Los tipos B–E (código-fuente, stubs, inspectores,
skills) **no** son índices de instalación: la Fase B solo los cita, si acaso, como procedencia del
catálogo compilado, nunca como fuente de conteo.

### 1.4 Molde que exigirá la Fase B (leído solo para fijarlo)

`00-MOLDE-MEJORADO.md`:

- Prueba única antes de publicar (`:6-11`): qué decisión mejora y qué pérdida evita; sin eso no
  se publica.
- Presupuestos (`:15-20`): lista = publicación entera, medida con `wc -m` al añadirse cada parte.
- Cabecera con NN de dos dígitos y fecha de corte en palabras (`:24-32`); mapa de 5–12 secciones
  fiel al contenido (`:34-42`); «En una página» con qué es / qué se verifica / qué se aprende /
  qué NO (`:44-46`).
- Fichas en orden exacto —Nombre · URL completa · ★N · versión (fecha) · push (fecha) · licencia
  en texto exacto · descripción citada del repo o «sin descripción en su casa» · notas— y «una
  ficha sin versión, fecha, push y licencia no es una ficha» (`:48-52`).
- FAQ 6–12 con respuestas honestas (`:54-55`); enlaces coincidiendo con el cuerpo (`:57-59`);
  cierre con meme original + firma textual fija + remate propio (`:61-64`); notas al pie fechadas
  o ausencia declarada (`:66-68`).
- Reglas duras (`:70-78`): tres invariantes, toda cifra de archivo/comando con fecha, cero
  superlativos absolutos, cero URLs por analogía, el hueco se declara con motivo y fecha.
- Checklist de entrega y estado VERDE/VENTANA/ROJO (`:80-93`); secciones nuevas obligatorias
  🧪 Lo que se probó · ⚖️ Veredicto · 🕳️ Huecos declarados · 🔁 Actualización y vigencia (`:131-145`).

### 1.5 Numeración: la pieza nueva es la **25**

- La serie vigente en `publicaciones/` (67 ficheros) cubre los números 01–13, 15 y 17–24, con la
  **16** reducida a su variante pública y la **14 ausente** de esa carpeta. Así lo fija la
  auditoría META por pieza: `taller-informes/AUDITORIA-META-POR-PIEZA-2027-01-01.md:4` («las 38
  variantes META vigentes e importadas … `publicaciones/*-META.md` (01-13, 15, 17-24)…»).
- La 14 no está libre: existe importada y con variante doble en `guia-bandita/publicaciones/`
  (`14-la-brujula-tranquila-*` y `14-lista-literaria-*`, 6 ficheros). Resucitar el 14 en la serie
  vigente colisionaría con esa copia.
- Por tanto, el siguiente número sin colisión es el **25**, con la forma del molde
  (`Publicación 25 — …` en cabecera, dos dígitos). La 16 de `publicaciones/` queda como excepción
  ya existente (solo pública), no como patrón.

## 2 · Tabla de fuentes candidatas verificadas una a una (2027-01-01, 07:04–07:08 AST)

«Push» = `pushed_at` de la API de GitHub tal cual (UTC, `Z`). «Total / es» = conteo del índice
descargado en esa ventana, con la unidad declarada en cada fila. Nada procede del nombre de la
app.

| # | Repo (tipo) | Índice comprobado hoy | HTTP | Push (API) / estado | Total | En español (unidad declarada) | Estado real |
|---|---|---|---|---|---|---|---|
| 1 | keiyoushi/extensions (A manga) | `…/keiyoushi/extensions/repo/index.json` (`extensionList.extensions`); `index.min.json` no existe (404); `index.pb` responde 200 | 200 (json/pb), 404 (min) | 2027-01-01T06:39:59Z, no archivado, sin licencia en raíz (API: ninguna) | 1.842 paquetes · 2.965 fuentes | 216 paquetes con ≥1 fuente `es` · 221 fuentes `es` · 140 paquetes `.es.` · 12 fuentes `es-419` | **VERIFICADO** (sin `.min.json`: solo `.json`/`.pb`) |
| 2 | cuong-tran/manga-repo (A manga) | `…/cuong-tran/manga-repo/repo/index.json`; `index.min.json` 404 | 200 (json/pb), 404 (min) | 2027-01-01T09:16:11Z, no archivado | 1.842 paquetes · 2.965 fuentes | Idénticos a keiyoushi hoy: 216 / 221 / 140 / 12 | **VERIFICADO** (conteos idénticos hoy a la fila 1; espejo de build, no dos fuentes independientes a efectos de ranking) |
| 3 | mojuru/cursed-manga-repo (A manga «cursed») | `…/mojuru/cursed-manga-repo/repo/index.json`; `index.min.json` 404 en org `mojuru` **y** en `yuzono` | 200 (json/pb), 404 (min) | 2026-12-25T10:24:16Z, no archivado | 6 paquetes · 52 fuentes | 2 paquetes con fuente `es` (E-Hentai, Hitomi) · 2 fuentes `es` | **VERIFICADO-REDIRIGIDO**: `yuzono/cursed-manga-repo` → 301 → `mojuru/cursed-manga-repo` |
| 4 | yuzono/manga-repo (A manga) | `…/yuzono/manga-repo/repo/index.min.json` | 200 | 2026-08-18T19:12:32Z, no archivado | 2 entradas | 0 (ambas `all`: «Outdated App», «Update to Mihon 0.20.1+») | **VERIFICADO** como catálogo testimonial/caducado: no aporta candidatas hoy |
| 5 | ProjectNox-org/manga-extensoes (A manga) | `…/ProjectNox-org/manga-extensoes/repo/index.min.json` | 200 | 2027-01-01T06:59:35Z, AGPL-3.0 | 1.922 paquetes | 152 paquetes `lang=="es"` · 223 paquetes con fuente `es` · 228 fuentes `es` | **VERIFICADO** |
| 6 | ProjectNox-org/anime-extensoes (A anime) | `…/ProjectNox-org/anime-extensoes/repo/index.min.json` | 200 | 2026-12-30T13:24:56Z, AGPL-3.0 | 302 paquetes | 45 paquetes `lang=="es"` · 47 con fuente `es` · 48 fuentes `es` | **VERIFICADO** |
| 7 | mojuru/anime-repo (A anime) | `…/mojuru/anime-repo/repo/index.min.json` | 200 en URLs `mojuru` **y** `yuzono` (misma respuesta, 267/45) | 2026-12-30T13:23:08Z | 267 paquetes | 45 paquetes `lang=="es"` | **VERIFICADO-REDIRIGIDO**: `yuzono/anime-repo` → 301 → `mojuru/anime-repo` (canónico: mojuru). Ojo: las versiones `es` difieren hoy de la fila 6 (p. ej. AnimeAv1 16.14 aquí, 16.24 en Project Nox): mismo conteo, distinto corte; la Fase B cita un catálogo concreto, no los mezcla |
| 8 | Secozzi/aniyomi-extensions (A anime) | `…/Secozzi/aniyomi-extensions/repo/index.json`; `index.min.json` = 1 stub («Outdated App, switch to Animiru 0.20+») | 200 | 2026-12-27T15:27:24Z, no archivado | 3 paquetes (Jellyfin, Stremio, Torbox) | 0 | **VERIFICADO** (sin candidatas `es` hoy; su `.min.json` de 1 entrada no es el catálogo) |
| 9 | salmanbappi/extensions-repo (A anime, AniZen) | `…/salmanbappi/extensions-repo/main/index.min.json` | 200 | 2026-12-31T22:02:22Z | 103 paquetes | 1 paquete `lang=="es"` (Aniyomi: ReAnime, v16.4) | **VERIFICADO** |
| 10 | amrkmn/x (agregador) | `extensions.json` de `main`: 4 upstreams (`keiyoushi`, `yuzono/cursed`, `secozzi`, `yuzono/anime`), servidos como `.pb` en hosts `x.*` | 200 (repo y config) | 2027-01-01T08:26:14Z, MIT | — | — (sin conteo propio) | **VERIFICADO como agregador derivado**: no se cuenta como fuente independiente; suma upstreams ya fichados (filas 1, 3, 7/8). La Fase B lo excluye del ranking o lo declara derivado con deduplicación |
| 11 | lnreader/lnreader-plugins (B en `master`; A compilado en rama `plugins/v3.0.0`) | `…/lnreader/lnreader-plugins/plugins/v3.0.0/.dist/plugins.min.json` (patrón del README:57); `.dist` en `master`/`main`/`dist` = 404 | 200 (rama `plugins/v3.0.0`) | 2026-12-30T18:07:01Z, MIT | 394 plugins | 25 con `lang=="Español"` | **VERIFICADO** (el índice compilado vive en la rama de tag, no en `master`) |
| 12 | ProjectNox-org/novel-extensoes (A novela) | `…/ProjectNox-org/novel-extensoes/repo/.dist/plugins.min.json`; `index.min.json` en raíz = 404; `index.pb` (Protobuf v1) = 200 | 200 (dist/pb), 404 (min raíz) | 2026-12-30T18:21:18Z, AGPL-3.0 | 395 plugins | 25 con `lang=="Español"` | **VERIFICADO** (sincronizado desde LNReader según su README, con +1 total frente a la fila 11 hoy: 395 vs 394) |
| 13 | tachiyomiorg/extensions (A histórico) | API del repo | 200 web | `archived: true`, push 2024-01-08T22:40:20Z | — | — | **ARCHIVADO** (referencia histórica; no usar en la Fase B) |
| 14 | aniyomiorg/aniyomi-extensions (histórico) | API del repo | 200 web | `archived: true`, push 2024-08-19T19:46:48Z | — | — | **ARCHIVADO** (idem) |
| 15 | yuzono/aniyomi-extensions (B anime) | API + web | **451** | Bloqueo DMCA desde 2026-02-05 | — | — | **BLOQUEADO**: `gh` devuelve «Repository access blocked (HTTP 451)» y la web responde HTTP 451. No confundir con archivado |

**Lectura de la tabla.** Fuentes con candidatas `es` hoy, por unidad «paquete con marca `es`»:
manga — Project Nox (152 paquetes), Keiyoushi/cuong-tran (216 paquetes con fuente `es`, de los
cuales 140 son paquete `.es.`); anime — Project Nox y mojuru (45 paquetes cada uno, cortes
distintos), salmanbappi (1); novela — LNReader oficial y Project Nox (25 plugins cada uno).
Secozzi y yuzono/manga-repo aportan **cero** hoy y cursed aporta 2. Keiyoushi y cuong-tran
cuentan hoy idéntico (mismo upstream de build): contarlos dos veces inflaría el total sin añadir
fuentes.

**No verificados a propósito en esta fase.** Los repos tipo B/C/D/E del catálogo semilla no se
abrieron como índices (no lo son): sus fichas de origen siguen en
`catalogo-nox-repositorios-extensiones-2026-12-31.md` y la Fase B los reabre solo si cita su
procedencia. Ningún catálogo A quedó «sin verificar» por error de red en esta ventana.

## 3 · Plan de la Fase B (sin escribir la pieza todavía)

**Objeto.** Publicación **25** según el molde (§1.4), sobre extensiones con marca `es`/`Español`
en los catálogos A verificados en §2. Título descriptivo, sin superlativos absolutos: el «mejor»
del encargo se resuelve con una matriz declarada (abajo), no con un adjetivo.

**Estructura exigida (molde).** Cabecera NN=25 con corte en palabras · 🗺️ Mapa (5–12) ·
⚡ En una página (qué es / qué se verifica / qué se aprende / qué NO) · fichas · FAQ 6–12 ·
🔗 Enlaces coincidiendo con el cuerpo · 🧪 Lo que se probó · ⚖️ Veredicto (3 líneas) ·
🕳️ Huecos declarados · 🔁 Actualización y vigencia · cierre (meme + firma textual + remate) ·
notas al pie fechadas o ausencia declarada.

**Fichas (doble nivel, sin mezclar).** (a) Ficha de cada catálogo sede usado: URL completa del
índice fichado · push · licencia en texto exacto (API o «sin licencia en raíz») · total y conteo
`es` con unidad y fecha. (b) Ficha de cada extensión candidata destacada: nombre **citado del
índice** · paquete (`pkg`/`packageName`) · versión del índice · `lang` literal (`es` o `Español`)
· sitio/fuente según el índice · notas (actividad del catálogo, NSFW declarado si el índice lo
trae, duplicidad entre catálogos). Una candidata sin versión+fecha de índice no entra.

**Matriz «mejores» a fijar al abrir la Fase B (propuesta, no aplicada aquí).** (1) Marca `es`
comprobada en el índice del día del barrido; (2) paquete `.es.` preferente frente a paquete `all`
con una fuente `es` entre muchas (declarar cuál se premia y por qué); (3) catálogo vivo (push
reciente, no archivado ni bloqueado: fuera filas 13–15); (4) duplicados entre catálogos contados
una vez, citando todos los sedes; (5) keiyoushi/cuong-tran y LNReader/Project Nox tratados como
**un** upstream con dos sedes cuando el conteo coincida, declarándolo; (6) amrkmn/x fuera del
ranking por derivado (fila 10); (7) NSFW y procedencia declarados por ficha, nunca ocultos.

**Variantes a crear.** Patrón de la serie vigente: **3 ficheros** por pieza —
`publicaciones/25-<slug>.md` (pública), `25-<slug>-META.md` y `25-<slug>-PRIVADA.md`
(la 16 es la excepción histórica con solo pública; no se repite). El *slug* lo fija Jarvis al
aceptar la Fase B; esta acta no lo bautiza.

**Criterios de cierre de la Fase B.** (i) Medición: `wc -m` de la publicación entera dentro del
tope de plataforma y el rango de la casa del molde (`00-MOLDE-MEJORADO.md:15-20`), medida al
añadir cada parte; (ii) META: **≤48000 caracteres** y validador oficial del repo vecino en verde
— `../entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py <META> archivo --minimo 0 --maximo 48000`
(solo lectura de ese validador; criterio «bien» en
`taller-informes/AUDITORIA-META-POR-PIEZA-2027-01-01.md:19` y cierre 38/38 en `:87`) — con nota de
adaptación que declare por nombre toda sección omitida y fuentes por nombre sin dominios;
(iii) pública/PRIVADA con `tools/manual_gate.py` en VERDE (o VENTANA/ROJO declarados, nunca
silenciados); (iv) barrido de URLs el mismo día de escritura (HTTP + índice recontado), con el
estado archivado/bloqueado rechecked; (v) cero prohibiciones del molde (`:76`).

## 4 · Incidencias y decisión sobre docs vivos

- **`index.min.json` no universal.** El encargo hablaba de «índices `index.min.json`/`index.pb`»,
  pero hoy keiyoushi, cuong-tran y cursed publican `index.json` (envoltorio `extensionList`) +
  `index.pb`, y sí devuelven 404 en `.min.json`. Keiyoushi además declara en su README la URL
  `.pb` como vía de alta. La Fase B cita el índice real de cada sede (§2), no el supuesto.
- **Catálogos testimoniales.** Secozzi (3 paquetes, 0 `es`; su `.min.json` es un stub de aviso) y
  yuzono/manga-repo (2 avisos, push 2026-08-18) siguen vivos como repo pero hoy no aportan
  candidatas. Se fichan como verificados-sin-aporte, no se omiten en silencio.
- **Redirecciones vivas.** `yuzono/anime-repo` → mojuru y `yuzono/cursed-manga-repo` → mojuru
  (301 comprobados hoy); `LNReader/lnreader-extensions` → `lnreader/lnreader-plugins` (301 hoy).
  Citar siempre el nombre canónico de la derecha; los enlaces viejos siguen resolviendo.
- **Divergencia entre sedes espejo.** Project Nox anime y mojuru/anime dan hoy el mismo conteo
  `es` (45) con versiones distintas por paquete: son cortes distintos de un mismo upstream. La
  Fase B no debe promediarlos.
- **Entorno de esta corrida.** Sin incidencias de cuota ni de red (los dos intentos anteriores del
  Paso 12 murieron por cuota y por un fallo local `127.0.0.1:1240`, sin tocar el repo; consta en
  el encargo de Jarvis y esta fase no los repite). `gh` estaba autenticado (cuenta del dueño);
  ningún token se imprimió en el repo ni en esta acta. El validador vecino solo se comprobó que
  existe (lectura), no se ejecutó sobre ninguna pieza porque la Fase A no crea piezas.
- **Docs vivos: sin cambio en esta fase.** `README.md:9` (addendum de cierres del 2027-01-01) y
  el bloque `[3.1.1]` de `CHANGELOG.md` no afirman nada que esta fase cambie: la pieza 25 aún no
  existe y ningún conteo de §2 contradice sus cifras. Por eso el commit de cierre contiene
  **solo esta acta**; la línea fechada en docs vivos corresponderá a la Fase B si Jarvis la acepta.

---

*Acta de taller (no publicación del molde). Cortesía metodológica: ninguna fila recomienda
instalar. Antes de instalar cualquier extensión, verifica el repositorio exacto, su licencia y
su índice del día.*
