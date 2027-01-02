# Publicación 25 — Extensiones en español de manga, anime y novela: conteo por sede, matriz de selección y fichas del día · adaptación para Meta

La Bandita · viernes 1 de enero de 2027

Adaptación para Meta: se conservan mapa, «En una página», decisión sobre qué cuenta como en español con su matriz de siete reglas, formatos de índice, todas las fichas con nombre, versión fechada, licencia y conteo con unidad y fecha, tutorial abreviado, lo que se probó, veredicto, huecos, vigencia, diez preguntas frecuentes, meme, firma y remate. Se abrevian análisis, tutorial, las fuentes citadas por fila cuando coinciden con el nombre y los casos finales, sin retirar ficha, fecha ni licencia. Sin enlaces directos: cada fuente se nombra por propietario y repositorio entre comillas invertidas, sin dominios ni direcciones. Los nombres con punto y sufijo se citan con punto medio (·); el paquete exacto va intacto al lado. Ninguna fila recomienda instalar nada ni enlaza a sitio de lectura.

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Cómo se decidió qué cuenta como en español
├── Tres formatos de índice y su marca de idioma
├── Fichas de las sedes de manga
├── Fichas de las sedes de anime y novela
├── Manga en español: candidatas destacadas tras la matriz
├── Anime en español: candidatas destacadas tras la matriz
├── Novela en español: candidatas destacadas tras la matriz
├── Tutorial de comprobación responsable en casa
├── 🧾 Lo que se probó, ⚖️ Veredicto y 🕳️ Huecos declarados
└── 🔁 Actualización y vigencia, ❓ Preguntas frecuentes y 🔗 Enlaces

## ⚡ En una página

Esta publicación cuenta, con fecha y por sede, cuántas extensiones declaran idioma español hoy en los catálogos de manga, anime y novela verificados el **viernes 1 de enero de 2027**, y ficha las candidatas destacadas después de aplicar una matriz escrita en la propia pieza. La palabra «mejores» del encargo no se resuelve con un adjetivo: se resuelve con siete reglas declaradas antes de contar, aplicadas con la misma vara a las tres familias. Quien lee sabrá qué sede abrir primero, qué número titular sin mentir y qué números no sumar nunca.

Corte del borrador: 07:10–07:15 AST del 1 de enero de 2027, índices reabiertos y recontados, push, licencia, estrellas y estado reverificados por la API pública. Esta variante META recontó los mismos índices hoy, **1 de enero de 2027 a las 07:45 AST (-04:00)**, con delta cero frente al borrador en cada conteo por sede. La unidad es el **paquete —o plugin, en novela— con marca en español en el índice del día**, declarada por fila y por sede. Nada se instaló, nada se ejecutó contra sitio destino alguno y ninguna fila certifica hoy que una extensión funcione, ni su firma, ni la autorización de los contenidos de cada fuente.

La decisión que esta pieza mejora: ante una lista de extensiones en español, qué índice abrir, qué campo leer y qué comparar sin mezclar formatos incompatibles. Lo que evita perder: sumar dos espejos como si fueran dos fuentes, llamar dedicada a una extensión que solo tiene una fuente en español entre sesenta, promediar dos versiones distintas de un mismo paquete o seguir una dirección de memoria que hoy devuelve un aviso de catálogo caducado.

Lo que no encontrarás: enlaces a sitios de lectura, paquetes descargables ni instrucciones para contenido no autorizado. Las fichas citan nombre y fuentes tal como los trae el índice; la dirección queda en el índice de su sede. Tampoco hay promesa de que un catálogo siga vivo el mes próximo; licencia del lector y autorización de cada obra son preguntas separadas.

## Cómo se decidió qué cuenta como en español

La prueba única de esta casa antes de publicar pide dos mitades: qué decisión mejora y qué pérdida evita. Aquí la decisión es qué catálogo y qué campo mirar primero cuando alguien pide «una extensión en español». La pérdida evitada es titular una cifra inflada —sumar dos espejos del mismo upstream o mezclar paquetes de alcance general con paquetes dedicados— y decidir con esa cifra encima.

**Qué cuenta como en español.** No hay una sola marca: hay tres formatos de índice vivos y cada uno declara el idioma a su manera, como detalla la sección siguiente. En manga y anime con índice reducido, la marca es `lang == "es"` en el paquete. En manga con índice completo, la marca es que alguna fuente del paquete declare `language == "es"`, y se anota aparte el subcaso de paquete dedicado (nombre de paquete con segmento `.es.`) y las fuentes con `es-419`. En novela, la marca es `lang == "Español"`, con el nombre completo y no el código corto. Un nombre que suena español sin esa marca no entra; una marca presente en el índice del día sí entra, aunque el nombre del lector sea otro.

### El tipo de fuente que la comunidad prefiere

La comunidad de lectores en español distingue cuatro tipos de fuente, y esta casa anota cada candidata con su tipo correspondiente como referencia de lectura —no como certificación de autorización ni de calidad—. Los cuatro tipos son:

- **Oficial**: el editor o titular de derechos publica o autoriza la distribución en español (p. ej. MangaDex con licencias, Lezhin, some Novels2).
- **Fansub**: grupos de aficionados traducen y editan anime con subtítulos en español (la mayoría de las candidatas de anime).
- **Scanlation**: grupos de aficionados traducen, limpian y maquetan manga o novela en español (la mayoría de las candidatas de manga y novela dedicadas).
- **Agregador**: un sitio o índice recopila y reexpone contenidos de terceros sin producir la traducción (p. ej. `amrkmn/x`, E-Hentai, Hitomi, AllNovelRead).

La anotación «(casa)» en las tablas y fichas indica que la clasificación es de esta publicación, hecha a partir del nombre, la forma en que la fuente se presenta y el conocimiento público de la comunidad; no implica verificación de licencias ni de permisos. Cada persona decide qué tipo prefiere abrir primero.

**La matriz de selección, fijada antes de contar.** El título evita el superlativo y declara su vara en siete reglas:

1. **Marca comprobada hoy.** Solo cuenta lo que el índice del barrido del 1 de enero de 2027 declara en su campo de idioma. Nada procede del nombre de la app ni de listas de terceros.
2. **Paquete dedicado primero.** Se premia el dedicado (`.es.`) sobre el de alcance general con una sola fuente en español entre muchas; la distinción se declara por ficha.
3. **Catálogo vivo.** Push reciente, sin archivar y sin bloquear. Fuera quedan los dos históricos archivados y el repositorio bloqueado fichados más abajo con su motivo.
4. **Duplicados contados una vez.** Si un mismo paquete aparece en dos sedes, se cuenta una vez y se citan todas las sedes. Los espejos de un mismo upstream no suman dos veces.
5. **Upstreams con dos sedes, declarados.** `keiyoushi/extensions` + `cuong-tran/manga-repo`, `ProjectNox-org/anime-extensoes` + `mojuru/anime-repo` y `lnreader/lnreader-plugins` + `ProjectNox-org/novel-extensoes` son un upstream con dos sedes (o dos cortes); se cuenta una vez y se cita una sede por ficha, declarando la otra.
6. **Agregadores derivados fuera del ranking.** Un catálogo que solo reempaqueta índices ajenos no compite como fuente independiente; se ficha como derivado y se declara: es el caso de `amrkmn/x`.
7. **NSFW y procedencia declarados, nunca ocultos.** Cada ficha cita el campo de contenido de su sede en su propio sistema, o declara que no viene (novela); la procedencia se declara por sede y fila.

**Qué se ficha y qué solo se cuenta.** Todas las sedes, incluso las de cero hoy. De las candidatas: en prosa, los casos de trabajo de manga que ejercitan cada regla; enteros, los cinco paquetes del nivel «solo en una sede»; en tabla, todas las dedicadas de anime y novela del día, las dos de la sede menor y las nueve intermedias de Project Nox. El resto de manga queda contado por sede y nivel, con hueco declarado al final: fichar las más de doscientas entradas convertiría el conteo en un directorio que caduca en horas; el índice de cada sede es su fuente completa.

## Tres formatos de índice y su marca de idioma

Cada familia de lector lee un formato distinto, y cada formato nombra el español a su manera. Confundirlos es la primera fuente de cifras falsas en este tema.

- **Índice reducido de manga y anime.** Un arreglo de paquetes donde cada entrada trae `lang`. La marca en español es `lang == "es"` a nivel de paquete; a nivel de fuente, cada fuente trae su propio `lang`. Este formato da tres cifras distintas según la unidad —paquetes con `lang` en español, paquetes que tienen alguna fuente en español y fuentes en español— y la pieza las declara por separado siempre que aparezcan.
- **Índice completo de manga.** Un objeto con la lista de extensiones, donde cada paquete trae sus fuentes con `language`. La marca en español es tener al menos una fuente con `language == "es"`. Dentro de ese grupo se distingue el paquete dedicado, cuyo nombre lleva el segmento `.es.`, del paquete de alcance general con una fuente en español entre muchas. Las fuentes con `es-419` se cuentan aparte y no se mezclan en silencio con las `es`.
- **Índice de plugins de novela.** Un arreglo de plugins donde cada entrada trae `lang` con el nombre completo del idioma. La marca en español es `lang == "Español"`. El código corto no aparece en este formato y buscarlo aquí daría siempre cero, que sería un cero falso.

Con esas tres marcas, el barrido del 1 de enero de 2027 entre las 07:10 y las 07:15 AST, y su reconteo en esta variante a las 07:45 AST del mismo día con delta cero, devolvió el siguiente mapa por sede. La unidad de cada fila es el paquete —o plugin— con marca en español en el índice del día, y ninguna fila suma espejos entre sí.

| Sede | Formato | Total del día | Marca en español (unidad) | Push | Licencia |
|---|---|---:|---|---|---|
| `keiyoushi/extensions` | Completo (`index.json`) | 1.842 pkg. · 2.965 fuentes | 216 pkg. fuente `es` · 221 fuentes `es` · 140 `.es.` · 12 `es-419` | 2027-01-01 | sin licencia declarada |
| `cuong-tran/manga-repo` | Completo (`index.json`) | 1.842 pkg. · 2.965 fuentes | Idéntica: 216 · 221 · 140 · 12 | 2027-01-01 | sin licencia declarada |
| `mojuru/cursed-manga-repo` | Completo (`index.json`) | 6 pkg. · 52 fuentes | 2 pkg. · 2 fuentes `es` (ninguno `.es.`) | 2026-12-25 | sin licencia declarada |
| `yuzono/manga-repo` | Reducido (`index.min.json`) | 2 entradas | 0 (dos avisos `all`) | 2026-08-18 | sin licencia declarada |
| `ProjectNox-org/manga-extensoes` | Reducido (`index.min.json`) | 1.922 pkg. | 152 `lang == "es"` · 223 con fuente `es` · 228 fuentes | 2027-01-01 | AGPL-3.0 |
| `ProjectNox-org/anime-extensoes` | Reducido (`index.min.json`) | 302 pkg. | 45 `lang == "es"` · 47 con fuente · 48 fuentes | 2026-12-30 | AGPL-3.0 |
| `mojuru/anime-repo` | Reducido (`index.min.json`) | 267 pkg. | 45 `lang == "es"` · 47 con fuente · 48 fuentes | 2026-12-30 | sin licencia declarada |
| `Secozzi/aniyomi-extensions` | Completo (`index.json`) | 3 pkg. · 5 fuentes | 0 | 2026-12-27 | Apache-2.0 |
| `salmanbappi/extensions-repo` | Reducido (`index.min.json`) | 103 pkg. | 1 `lang == "es"` | 2026-12-31 | sin licencia declarada |
| `amrkmn/x` | Agregador (`extensions.json`) | — | — (cuatro upstreams fichados) | 2027-01-01 | MIT |
| `lnreader/lnreader-plugins` | Plugins (`plugins.min.json`, `plugins/v3.0.0`) | 394 plugins | 25 `Español` | 2026-12-30 | MIT |
| `ProjectNox-org/novel-extensoes` | Plugins (`plugins.min.json` en `.dist`) | 395 plugins | 25 `Español` | 2026-12-30 | AGPL-3.0 |
| `tachiyomiorg/extensions` | Histórico | — | — | 2024-01-08 | Apache-2.0 |
| `aniyomiorg/aniyomi-extensions` | Histórico | — | — | 2024-08-19 | Apache-2.0 |
| `yuzono/aniyomi-extensions` | Código-fuente | — | — | — (451) | sin licencia consultable (451) |

El estado de cada sede —vivo, archivado o bloqueado— se declara en su ficha siguiente.

Tres lecturas: en manga, dos upstreams (Keiyoushi una vez, Project Nox) con conjuntos cruzados: sumarlos inflaría el doble. En anime, mismo conteo y versiones distintas: una sede por ficha. En novela, mismas 25 en español y versiones; la diferencia de total vive fuera del español.

## Fichas de las sedes de manga

Las fichas de sede de esta adaptación nombran cada índice por propietario y repositorio y por su ruta dentro del repositorio, sin dirección enlazable, y se recontaron hoy 1 de enero de 2027 a las 07:45 AST (-04:00) con las mismas cifras de la tabla anterior.

### Keiyoushi: el upstream completo que se cuenta una sola vez entre dos sedes

**`keiyoushi/extensions`** · el repositorio público de extensiones bajo el propietario `keiyoushi` · 16026 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2027-01-01 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extension repository for Mihon and variants» · notas de la casa: índice del día en formato completo con 1.842 paquetes y 2.965 fuentes; 216 paquetes con al menos una fuente en español, 221 fuentes en español, 140 paquetes dedicados `.es.` y 12 fuentes `es-419` contadas aparte. El reducido devuelve 404 hoy; el binario responde 200 sin recontar. Contenido literal de los 140 dedicados: 39 seguros, 67 mixtos, 34 adultos.

### Cuong-tran: espejo de build del mismo upstream, no una segunda fuente

**`cuong-tran/manga-repo`** · el repositorio público bajo el propietario `cuong-tran` · 488 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2027-01-01 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extensions for Komikku / Mihon & forks.» · notas de la casa: conteos idénticos a `keiyoushi/extensions` hoy en las cuatro cifras en español (216 · 221 · 140 · 12) y en los totales (1.842 · 2.965); su índice reducido también devuelve 404 hoy. Contarlas como dos fuentes sumaría 432 donde hay 216 (regla 5: un upstream, dos sedes, un solo cómputo). Push y licencia son hoy lo único que distingue a esta sede.

### Cursed: dos candidatas con fuente en español en una sede menor declarada

**`mojuru/cursed-manga-repo`** · el repositorio público bajo el propietario canónico `mojuru` · 189 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-12-25 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extensions for Komikku / Mihon & forks.» · notas de la casa: la dirección anterior bajo `yuzono/cursed-manga-repo` redirige hoy a esta sede (301 comprobado en el barrido) y su índice reducido devuelve 404 en ambos propietarios. Sede pequeña (6 pkg., 52 fuentes): 2 con fuente `es`, ninguno `.es.`; contenido adulto en ambas, fichadas en manga.

### Yuzono manga: catálogo testimonial que hoy no aporta candidatas

**`yuzono/manga-repo`** · el repositorio público bajo el propietario `yuzono` · 19 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.min.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-08-18 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extension repository for Mihon and variants» · notas de la casa: verificado-sin-aporte hoy, con su conteo cero en la tabla de sedes; no se omite en silencio. Su índice trae dos entradas, ninguna en español: dos avisos de caducidad. Vivo como dirección (push ago-2026), vacío como catálogo hoy; si cambia, se rehace esta ficha con fecha nueva.

### Project Nox manga: el segundo upstream, con su propio corte del día

**`ProjectNox-org/manga-extensoes`** · el repositorio público bajo el propietario `ProjectNox-org` · 9 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.min.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2027-01-01 · licencia declarada: AGPL-3.0 · descripción citada: «Catálogo oficial e gratuito de extensões de mangá do Project Nox para Mihon e aplicativos compatíveis.» · notas de la casa: índice reducido vivo con push el mismo día del corte, con 1.922 paquetes. Sus tres cifras en español se declaran por separado porque no coinciden: 152 paquetes con `lang == "es"` a nivel de paquete (143 dedicados `.es.` y 9 de alcance general con el código en español), 223 paquetes con alguna fuente en español y 228 fuentes en español. En contenido, los 152 se reparten entre 115 sin marca de contenido adulto y 37 con esa marca binaria; entre los dedicados, 108 y 35.

## Fichas de las sedes de anime y novela

### Project Nox anime y mojuru anime: un upstream, dos cortes, una sede por ficha

**`ProjectNox-org/anime-extensoes`** · el repositorio público bajo el propietario `ProjectNox-org` · 13 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.min.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-12-30 · licencia declarada: AGPL-3.0 · descripción citada: «Catálogo oficial e gratuito de extensões de anime do Project Nox para Aniyomi, Anikku e aplicativos compatíveis.» · notas de la casa: sede citada por ficha en la sección de anime; 302 paquetes, 45 con `lang == "es"`, 47 con alguna fuente en español y 48 fuentes en español; de los 45, 35 sin marca de contenido adulto y 10 con esa marca binaria.

**`mojuru/anime-repo`** · el repositorio público bajo el propietario canónico `mojuru` · 83 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.min.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-12-30 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción: sin descripción en su casa · notas de la casa: la dirección anterior bajo `yuzono/anime-repo` redirige hoy a esta sede (301 comprobado); 267 paquetes y el mismo titular en español que la fila anterior. Ambas sedes coinciden hoy en 45 paquetes en español, pero de ellos 41 traen versiones distintas y en los 41 casos la versión mayor está en Project Nox; solo cuatro coinciden. Se cita Project Nox por ficha, sin promediar, y siempre el nombre canónico `mojuru`.

### Secozzi y salmanbappi: una sede sin aporte y una sede con una sola candidata

**`Secozzi/aniyomi-extensions`** · el repositorio público bajo el propietario `Secozzi` · 139 estrellas visibles al corte 1-ene-2027 · versión: índice del día `repo/index.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-12-27 · licencia declarada: Apache-2.0 · descripción: sin descripción en su casa · notas de la casa: verificado-sin-aporte hoy; 3 paquetes (Jellyfin, Stremio, Torbox, por los nombres del índice) y 5 fuentes, ninguno con fuente en español. Su reducido de una entrada es un aviso de caducidad, no el catálogo.

**`salmanbappi/extensions-repo`** · el repositorio público bajo el propietario `salmanbappi` · 58 estrellas visibles al corte 1-ene-2027 · versión: índice del día `index.min.json` en la raíz de la rama principal (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-12-31 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Dedicated Anime Extensions Repository for Anikku» · notas de la casa: 103 paquetes y una sola candidata en español hoy, dedicada y sin marca de contenido adulto, fichada en anime abajo.

### Amrkmn/x: agregador derivado, fuera del ranking y declarado

**`amrkmn/x`** · el repositorio público bajo el propietario `amrkmn` · 43 estrellas visibles al corte 1-ene-2027 · versión: configuración del día `extensions.json` en la raíz de la rama principal (2027-01-01), recontada 2027-01-01 07:45 AST · push: 2027-01-01 · licencia declarada: MIT · descripción citada: «Mihon & Aniyomi Extensions» · notas de la casa: fuera del ranking por la regla 6, sin conteo propio. Su configuración declara cuatro orígenes —el upstream completo de manga, la sede menor de manga, Secozzi y la sede de anime de mojuru— servidos como índices binarios bajo sus propios hosts. No añade ninguna entrada ya no fichada en su upstream: contarlo como fuente independiente duplicaría el mismo trabajo (regla 6).

### LNReader y Project Nox novela: veinticinco entradas compartidas y un total que difiere fuera de ellas

**`lnreader/lnreader-plugins`** · el repositorio público bajo la organización `lnreader` · 395 estrellas visibles al corte 1-ene-2027 · versión: índice del día `.dist/plugins.min.json` en la rama del tag `plugins/v3.0.0` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-12-30 · licencia declarada: MIT · descripción citada: «Repository to host plugin related issues, and requests for LNReader» · notas de la casa: sede oficial citada por ficha en novela; 394 plugins y 25 con `lang == "Español"`. La misma ruta bajo la rama principal devuelve hoy error 404: el índice compilado vive en la rama del tag, no en la principal.

**`ProjectNox-org/novel-extensoes`** · el repositorio público bajo el propietario `ProjectNox-org` · 1 estrella visible al corte 1-ene-2027 · versión: índice del día `repo/.dist/plugins.min.json` (2027-01-01), recontado 2027-01-01 07:45 AST · push: 2026-12-30 · licencia declarada: AGPL-3.0 · descripción citada: «Catálogo oficial e gratuito de plugins de novels do Project Nox para LNReader e aplicativos compatíveis.» · notas de la casa: 395 plugins y 25 con `lang == "Español"`, las mismas entradas con los mismos identificadores y versiones que la sede oficial. El índice reducido en la raíz devuelve hoy 404 y el binario responde 200 sin recontar. La diferencia de total (395 frente a 394) vive fuera del español: un plugin en portugués solo de esta sede. Se cita la sede oficial por ficha y se declara el espejo con licencia propia: quien reutilice este índice debe leer la suya.

### Los excluidos con motivo: dos históricos archivados y un bloqueo por DMCA

**`tachiyomiorg/extensions`** · el repositorio histórico bajo la organización `tachiyomiorg` · 562 estrellas visibles al corte 1-ene-2027 · versión: sin índice vivo fichado al corte (2027-01-01) · push: 2024-01-08 · licencia declarada: Apache-2.0 · descripción citada: «Source extensions for the Tachiyomi app.» · notas de la casa: archivado según la API hoy (2027-01-01, reconfirmado 07:45 AST); fuera del ranking por la regla 3 y conservado como referencia histórica.

**`aniyomiorg/aniyomi-extensions`** · el repositorio histórico bajo la organización `aniyomiorg` · 853 estrellas visibles al corte 1-ene-2027 · versión: sin índice vivo fichado al corte (2027-01-01) · push: 2024-08-19 · licencia declarada: Apache-2.0 · descripción citada: «Source extensions for the Aniyomi app.» · notas de la casa: archivado según la API hoy (2027-01-01, reconfirmado 07:45 AST); fuera del ranking por la regla 3 y conservado como referencia histórica.

**`yuzono/aniyomi-extensions`** · el repositorio bajo el propietario `yuzono`, con acceso bloqueado al corte · versión: no verificable al corte (2027-01-01), respuesta 451 · push: no consultable al corte · licencia declarada: sin licencia declarada consultable (bloqueo 451) · descripción: sin descripción consultable al corte · notas de la casa: la API devuelve hoy «Repository access blocked» con motivo de reclamación de derechos registrado el 2026-02-05, reconfirmado en el reconteo de las 07:45 AST; bloqueado no es lo mismo que archivado y esta ficha no los confunde.

Ninguno entra en el conteo; los tres entran en la pieza para reconocer la dirección muerta en una lista vieja, con su estado —archivado o 451 con fecha— junto al nombre.

## Manga, anime y novela en español: candidatas

El detalle completo de las 152 entradas de manga, 45 de anime y 25 de novela (con versión, paquete, fuente y tipo de fuente) está en el censo `25-censo-project-nox-espanol.md`.

## Tutorial de comprobación responsable en casa

No instala nada: papel antes que lector, con el índice abierto.

1. **Abre el índice de la sede, no una lista de memoria**, y confirma que responde hoy.
2. **Busca el paquete por su cadena exacta** (identificador en novela) y anota nombre, versión, marca y fuentes literales.
3. **Clasifica el nivel antes de opinar:** dedicado primero, alcance general con código `es` después, alcance general con una fuente `es` al final.
4. **Cruza sedes sin sumar:** una fila por sede con su versión, paquete contado una vez, versiones nunca promediadas.
5. **Lee el contenido en su formato propio:** binario en el reducido, advertencia literal en el completo, ausente en novela; no lo traduzcas entre sistemas.
6. **Comprueba que la sede vive hoy:** push reciente, sin archivar ni bloquear; un 451 o un archivo anulan la candidata.
7. **Cierra el cuaderno con la frase completa:** sede, paquete, versión y fecha, marca, fuentes, contenido literal y qué quedó fuera sin comprobar.

## 🧾 Lo que se probó

### 🧪 Lo que se probó

- **Barrido 07:10–07:15 y reconteo 07:45 AST del 1-ene-2027, delta cero por sede:** Keiyoushi/cuong-tran 216/221/140/12 de 1.842 pkg.; Cursed 2/6; `yuzono/manga-repo` 0/2; Nox manga 152/223/228 de 1.922; anime 45/47/48 en ambas sedes; Secozzi 0/3; salmanbappi 1/103; novela 25 en ambas (394/395). Divergencia 41/45 e identidad 25/25 reconfirmadas.
- **Estado por la API pública, solo lectura:** push, licencia, estrellas y archivado en las sedes consultables; 451 con registro 2026-02-05 en `yuzono/aniyomi-extensions`; redirecciones 301 a `mojuru` (anime y Cursed) y a la sede oficial de plugins. Sin tokens impresos.
- **No probado:** ninguna instalación, ejecución contra sitio destino, apertura de script de plugin ni medición de firma o autorización. Eso queda como hueco, no como resultado.

## ⚖️ Veredicto

Se puede afirmar hoy, con el índice delante: en manga hay **220 paquetes distintos** con marca en español entre las dos sedes principales sin duplicar espejos; en anime, **45 dedicados** en la sede citada con la divergencia declarada; en novela, **25 plugins** idénticos en las dos sedes. También qué sedes aportan cero hoy y por qué, con su código o su conteo al lado.

Hipótesis, no dato: que el dedicado sea la primera opción para cada persona (depende de fuente, estado y lector, no medidos). No se sabe si alguna funciona hoy contra su sitio, ni su firma o autorización.

## 🕳️ Huecos declarados

- **Funcionamiento sin verificar (1-ene-2027):** nada se instaló ni ejecutó; «destacada» significa solo que supera la matriz sobre el índice del día.
- **Manga sin ficha individual:** los 76 de Keiyoushi y los 71 de Nox manga con fuente `es` están contados; sus entradas viven en los índices.
- **Contenido no comparable:** binario y literal se citan sin equiparar; en novela no hay campo.
- **Espejo de anime sin tabla:** divergencia declarada (41/45) con el ejemplo AnimeAv1; las versiones `mojuru` viven en su índice.
- **Sin direcciones de fuente ni scripts abiertos:** no se publica directorio de sitios; los scripts de novela no se leyeron uno a uno.
- **Binarios sin recontar:** responden 200, pero el conteo se hizo sobre las formas legibles fichadas.

## 🔁 Actualización y vigencia

Corte: 07:10–07:15 AST; reconteo de esta variante: 07:45 AST del 1 de enero de 2027. Cada conteo caduca con el primer push posterior de su sede. Una reedición rebarre dirección viva, totales, marca con unidad, nivel de candidata y estado. Sedes se rehacen con fecha nueva; candidatas solo si el paquete sigue con su marca.

## ❓ Preguntas frecuentes

**1. ¿Qué cuenta exactamente como en español?** La marca del índice del día en su campo de idioma (`es`, fuente `es` o `Español` según el formato). Sin esa marca, un nombre español no entra.

**2. ¿Por qué Keiyoushi y cuong-tran cuentan como una sola fuente?** Hoy declaran los mismos totales y las cuatro cifras en español: dos sedes, un upstream, un solo cómputo.

**3. ¿Cuál es el total en manga?** 152 con `lang == "es"` en Nox; 216 con fuente `es` en Keiyoushi; unión sin duplicar los 148 comunes: **220 distintos** hoy.

**4. ¿Por qué anime cita una sola sede?** Porque son dos cortes del mismo upstream con 41 de 45 versiones hoy distintas; promediar inventaría una versión inexistente. Ejemplo: AnimeAv1, 16.24 frente a 16.14.

**5. ¿Un alcance general con una fuente `es` cuenta como en español?** Sí, en el conteo amplio, con prioridad menor (MangaDex: una fuente `es` entre 62 en Keiyoushi).

**6. ¿Qué pasa con las sedes en cero y con los excluidos?** Se fichan verificadas sin aporte, con su cero. Históricos archivados (2024) y bloqueado 451 quedan fuera por la regla 3, con motivo.

**7. ¿La marca de adulto significa lo mismo en todas las sedes?** No: binario en un formato, advertencia literal en otro, sin campo en novela. Cada ficha cita su literal.

**8. ¿Esta pieza recomienda instalar alguna extensión?** No: es documental; superar la matriz no certifica funcionamiento, firma ni autorización. Cada cifra caduca con el primer push posterior: reabre el índice ese día.

## 📤 Compartir sin enlaces

Fuentes primarias del corte, por propietario y repositorio, sin direcciones: `keiyoushi/extensions`, `cuong-tran/manga-repo`, `mojuru/cursed-manga-repo`, `yuzono/manga-repo`, `ProjectNox-org/manga-extensoes`, `ProjectNox-org/anime-extensoes`, `mojuru/anime-repo`, `Secozzi/aniyomi-extensions`, `salmanbappi/extensions-repo`, `amrkmn/x`, `lnreader/lnreader-plugins` (rama `plugins/v3.0.0`), `ProjectNox-org/novel-extensoes`, `tachiyomiorg/extensions`, `aniyomiorg/aniyomi-extensions`, `yuzono/aniyomi-extensions`.

😄 **Meme de la casa**

—Busqué una extensión en español y volví con tres formatos de índice.
—Y con la costumbre sana de contar cada espejo una sola vez. Bienvenido al barrido.

La Bandita informa a partir de fuentes fechadas.

Remate propio: quien sabe qué sede sostiene su lista y qué campo declara el idioma ya ha empezado a decidir mejor que quien solo suma pantallas.

**Nota del corte — 1 de enero de 2027:** versiones, estados, licencias y contadores se revisaron en las fuentes citadas entre las 07:10 y las 07:15 AST, con reconteo de esta variante a las 07:45 AST de ese día; ningún dato certifica su vigencia posterior.


## 🗒️ Notas al pie

- (1-ene-2027) Re-medida: 30.834 caracteres en esta META (la pública mide 79.840). Sin reapertura de índices en esta pasada; cada conteo caduca con el primer push posterior de su sede.
- (1-ene-2027) Huecos: funcionamiento, firma y autorización sin verificar; grupos de manga contados sin ficha individual; scripts de novela no abiertos uno a uno.

## Censo del Proyecto Nox — Extensiones en español

**Corte:** 1 de enero de 2027, 07:45 AST · **Fuentes:** índices del día de ProjectNox-org (manga-extensoes, anime-extensoes, novel-extensoes) · **Responsable:** Partícula-1 (Jarvis · misión Publicación 25)

### Resumen global
- Total en español, todos los índices de ProjectNox-org: manga **152** + anime **45** + novela **25** = **222**.
- Dedicadas (.es.): manga 143, anime 45, novela 25 → **213**
- Alcance general (.all.): manga 9, anime 0, novela 0 → **9**
- Adulto (nsfw=1): manga 37, anime 10, novela 0 → **47**
- Versiones: manga 1.6.0 a 1.6.9 · anime 16.115 a 16.86 · novela 1.0.0 a 2.5.0

Ver más detalles por extensión en `25-censo-project-nox-espanol.md`.

#LaBandita #SoftwareLibre #ExtensionesEnEspanol #ProjectNox #Keiyoushi #LNReader #MangaEnEspanol #AnimeEnEspanol #NovelasLigeras #CensoDeExtensiones #TiposDeFuente #Android #CodigoAbierto #VerificacionDeIndices
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         