# Publicación 25 — Archivo privado · Extensiones en español de manga, anime y novela: conteo por sede, matriz de selección y fichas del día

La Bandita · viernes 1 de enero de 2027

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

Esta publicación cuenta, con fecha y por sede, cuántas extensiones declaran idioma español hoy en los catálogos de manga, anime y novela que esta casa verificó el **viernes 1 de enero de 2027**, y ficha las candidatas que quedan destacadas después de aplicar una matriz escrita en la propia pieza. La palabra «mejores» del encargo no se resuelve aquí con un adjetivo: se resuelve con siete reglas declaradas antes de contar, aplicadas con la misma vara a las tres familias. Quien lee esta guía sabrá qué sede abrir primero para cada familia, qué número puede titular sin mentir y qué números no deben sumarse nunca, aunque aparezcan en dos pantallas distintas.

El corte es documental y del día: entre las 07:47 y las 07:48 AST (-04:00) del 1 de enero de 2027 se reabrieron los índices reales de cada sede, se recontó la marca de idioma de cada índice y se reverificó en la API pública de GitHub el push, la licencia, las estrellas y el estado archivado o bloqueado de cada repositorio. La unidad de conteo es el **paquete —o plugin, en novela— con marca en español en el índice del día**, declarada por fila y por sede. Nada se instaló, nada se ejecutó contra sitio destino alguno y ninguna fila certifica hoy que una extensión funcione, ni su firma, ni la autorización de los contenidos que cada fuente lee.

La decisión que esta pieza mejora es sencilla de enunciar: ante una lista de extensiones en español, qué índice abres, qué campo lees y qué comparas sin mezclar formatos incompatibles. Lo que evita perder es la pérdida más común del ecosistema: sumar dos espejos como si fueran dos fuentes, llamar dedicada a una extensión que solo tiene una fuente en español entre sesenta, promediar dos versiones distintas de un mismo paquete o seguir una dirección de memoria que hoy devuelve un aviso de catálogo caducado. Cada apartado enseña a repetir ese gesto con el índice abierto delante.

Lo que no encontrarás en esta publicación: enlaces a sitios de lectura, paquetes descargables, instrucciones para acceder a contenido no autorizado ni promesas de que un catálogo seguirá vivo el mes próximo. Las fichas de candidata citan el nombre y las fuentes por su nombre, tal como los trae el índice; la dirección de cada fuente queda en el índice de su sede, enlazado en la sección de enlaces, porque convertir esta guía en directorio de sitios sería otro objeto distinto del que se anunció. La licencia del programa lector y la autorización de cada obra siguen siendo preguntas separadas, y ninguna respuesta de esta pieza las sustituye.

## Cómo se decidió qué cuenta como en español

La prueba única de esta casa antes de publicar pide dos mitades: qué decisión mejora y qué pérdida evita. Aquí la decisión es qué catálogo y qué campo mirar primero cuando alguien pide «una extensión en español». La pérdida evitada es titular una cifra inflada —por ejemplo, sumar dos espejos del mismo upstream o mezclar paquetes `all` con paquetes dedicados— y decidir con esa cifra encima. Todo lo que sigue existe para que esas dos mitades se puedan comprobar en la pieza, no solo afirmarlas.

**Qué cuenta como en español.** No hay una sola marca: hay tres formatos de índice vivos y cada uno declara el idioma a su manera, como se detalla en la sección siguiente. En manga y anime con índice reducido, la marca es `lang == "es"` en el paquete. En manga con índice completo, la marca es que alguna fuente del paquete declare `language == "es"`, y se anota aparte el subcaso de paquete dedicado (nombre de paquete con segmento `.es.`) y las fuentes con `es-419`. En novela, la marca es `lang == "Español"`, con el nombre completo y no el código corto. Un nombre que suena español sin esa marca no entra; una marca presente en el índice del día sí entra, aunque el nombre de la aplicación lectora sea otro.

**El tipo de fuente que la comunidad prefiere.** Más allá de la marca de idioma, cada ficha de candidata anota entre paréntesis, tras el nombre citado de la fuente, el tipo que la comunidad de lectores reconoce en ella: **(oficial)** cuando el sitio es la publicación original del contenido, **(fansub)** cuando la traducción al español procede de aficionados en vídeo o subtítulos, **(scanlation)** cuando procede de grupos de traducción de manga y cómic en imagen, y **(agregador)** cuando la fuente solo reúne contenido ajeno con traducción propia o ajena. La anotación es de esta casa, sobre el nombre que trae el índice: el índice declara el idioma, no la autorización ni la calidad de la traducción, y ninguna ficha certifica que la fuente distribuya contenido autorizado. Quien quiera distinguir origen de autorización debe leer la nota de procedencia de cada ficha y no dar por buena la etiqueta de tipo por sí sola.

**La matriz de selección, fijada antes de contar.** El título de la pieza evita el superlativo y declara su vara en siete reglas:

1. **Marca comprobada hoy.** Solo cuenta lo que el índice del barrido del 1 de enero de 2027 declara en su campo de idioma. Nada procede del nombre de la app ni de listas de terceros.
2. **Paquete dedicado primero.** Se premia el paquete dedicado en español —`lang == "es"` con paquete `.es.`, o paquete `.es.` con fuente `es`— sobre el paquete `all` que solo tiene una fuente en español entre muchas. La distinción se declara por ficha y por tabla, con la misma vara en las tres familias.
3. **Catálogo vivo.** Push reciente, sin archivar y sin bloquear. Fuera quedan los dos históricos archivados y el repositorio bloqueado por DMCA que se fichan más abajo con su motivo.
4. **Duplicados contados una vez.** Si un mismo paquete aparece en dos sedes, se cuenta una vez y se citan todas las sedes. Los espejos de un mismo upstream no suman dos veces.
5. **Upstreams con dos sedes, declarados.** Keiyoushi y cuong-tran se cuentan como un solo upstream con dos sedes; Project Nox anime y mojuru se tratan como cortes distintos de un mismo upstream y se cita una sede por ficha; LNReader y Project Nox novela se tratan igual, con una sede citada por ficha.
6. **Agregadores derivados fuera del ranking.** Un catálogo que solo reempaqueta índices ajenos no compite como fuente independiente; se ficha como derivado y se declara.
7. **NSFW y procedencia declarados, nunca ocultos.** Cada ficha de candidata dice el campo de contenido del índice de su sede —binario en unos formatos, advertencia en otros— o declara que ese campo no viene en la entrada consultada. La procedencia se declara por sede en cada fila.

**Qué se ficha y qué solo se cuenta.** Las sedes se fichan todas, incluidas las que hoy aportan cero candidatas. De las candidatas, la pieza ficha en prosa los casos de trabajo que ejercitan cada regla de la matriz en manga, ficha completo el nivel de «solo en una sede» —cinco paquetes en total— y publica en tabla la totalidad de las candidatas dedicadas de anime y de novela del día. El resto de candidatas de manga queda contado por sede y por nivel en las tablas, con su hueco declarado al final: esta publicación no ficha una a una las más de doscientas entradas distintas con marca en español, porque hacerlo convertiría el conteo del día en un directorio que caduca en horas y taparía el gesto que importa, que es saber leer el índice. El índice de cada sede, enlazado al final, es la fuente completa y viva de ese resto.

## Tres formatos de índice y su marca de idioma

Cada familia de lector lee un formato distinto, y cada formato nombra el español a su manera. Confundirlos es la primera fuente de cifras falsas en este tema, así que esta sección fija el mapa antes de dar número alguno.

- **Índice reducido de manga y anime.** Un arreglo de paquetes donde cada entrada trae `lang`. La marca en español es `lang == "es"` a nivel de paquete; a nivel de fuente, cada fuente trae su propio `lang`. Este formato da tres cifras distintas según la unidad —paquetes con `lang` en español, paquetes que tienen alguna fuente en español y fuentes en español— y la pieza las declara por separado siempre que aparezcan.
- **Índice completo de manga.** Un objeto con la lista de extensiones, donde cada paquete trae sus fuentes con `language`. La marca en español es tener al menos una fuente con `language == "es"`. Dentro de ese grupo se distingue el paquete dedicado, cuyo nombre lleva el segmento `.es.`, del paquete `all` con una fuente en español entre muchas. Las fuentes con `es-419` se cuentan aparte y no se mezclan en silencio con las `es`.
- **Índice de plugins de novela.** Un arreglo de plugins donde cada entrada trae `lang` con el nombre completo del idioma. La marca en español es `lang == "Español"`. El código corto `es` no aparece en este formato y buscarlo aquí daría siempre cero, que sería un cero falso.

Con esas tres marcas, el barrido del 1 de enero de 2027 entre las 07:47 y las 07:48 AST devolvió el siguiente mapa por sede. La unidad de cada fila es el paquete —o plugin— con marca en español en el índice del día, y ninguna fila de esta tabla suma espejos entre sí.

| Sede | Formato del índice | Total del día | Marca en español (unidad declarada) | Push (API) | Licencia | Estado al corte |
|---|---|---:|---|---|---|---|
| `keiyoushi/extensions` | Índice completo (`index.json`) | 1.842 paquetes · 2.965 fuentes | 216 paquetes con ≥1 fuente `es` · 221 fuentes `es` · 140 paquetes `.es.` · 12 fuentes `es-419` | 2027-01-01 | sin licencia declarada | Vivo; mismo upstream que la fila siguiente |
| `cuong-tran/manga-repo` | Índice completo (`index.json`) | 1.842 paquetes · 2.965 fuentes | Idéntica a la fila anterior: 216 · 221 · 140 · 12 | 2027-01-01 | sin licencia declarada | Vivo; espejo de build de `keiyoushi/extensions`, no segunda fuente |
| `mojuru/cursed-manga-repo` | Índice completo (`index.json`) | 6 paquetes · 52 fuentes | 2 paquetes con fuente `es` · 2 fuentes `es` (ninguno es paquete `.es.`) | 2026-12-25 | sin licencia declarada | Vivo; sede menor declarada (301 desde `yuzono/cursed-manga-repo`) |
| `yuzono/manga-repo` | Índice reducido (`index.min.json`) | 2 entradas | 0 (dos avisos con `lang: "all"`) | 2026-08-18 | sin licencia declarada | Vivo como repositorio; catálogo testimonial sin aporte hoy |
| `ProjectNox-org/manga-extensoes` | Índice reducido (`index.min.json`) | 1.922 paquetes | 152 paquetes con `lang == "es"` · 223 con alguna fuente `es` · 228 fuentes `es` | 2027-01-01 | AGPL-3.0 | Vivo |
| `ProjectNox-org/anime-extensoes` | Índice reducido (`index.min.json`) | 302 paquetes | 45 paquetes con `lang == "es"` · 47 con fuente `es` · 48 fuentes `es` | 2026-12-30 | AGPL-3.0 | Vivo; corte de un upstream compartido con la fila siguiente |
| `mojuru/anime-repo` | Índice reducido (`index.min.json`) | 267 paquetes | 45 paquetes con `lang == "es"` · 47 con fuente `es` · 48 fuentes `es` | 2026-12-30 | sin licencia declarada | Vivo; corte distinto del mismo upstream (301 desde `yuzono/anime-repo`) |
| `Secozzi/aniyomi-extensions` | Índice completo (`index.json`) | 3 paquetes · 5 fuentes | 0 | 2026-12-27 | Apache-2.0 | Vivo sin aporte en español hoy; su índice reducido es un aviso de una entrada |
| `salmanbappi/extensions-repo` | Índice reducido (`index.min.json`) | 103 paquetes | 1 paquete con `lang == "es"` | 2026-12-31 | sin licencia declarada | Vivo; una sola candidata en español declarada |
| `amrkmn/x` | Agregador derivado (`extensions.json`) | — (sin conteo propio) | — (reempaqueta cuatro upstreams ya fichados) | 2027-01-01 | MIT | Fuera del ranking por derivado, declarado |
| `lnreader/lnreader-plugins` | Plugins (`plugins.min.json`, rama `plugins/v3.0.0`) | 394 plugins | 25 con `lang == "Español"` | 2026-12-30 | MIT | Vivo; sede citada por ficha en novela |
| `ProjectNox-org/novel-extensoes` | Plugins (`plugins.min.json` en `.dist`) | 395 plugins | 25 con `lang == "Español"` | 2026-12-30 | AGPL-3.0 | Vivo; espejo declarado de la fila anterior en lo español |
| `tachiyomiorg/extensions` | Histórico (sin índice vivo fichado) | — | — | 2024-01-08 | Apache-2.0 | Archivado; fuera por la regla 3 |
| `aniyomiorg/aniyomi-extensions` | Histórico (sin índice vivo fichado) | — | — | 2024-08-19 | Apache-2.0 | Archivado; fuera por la regla 3 |
| `yuzono/aniyomi-extensions` | Código-fuente (sin índice consultable) | — | — | — (bloqueo 451) | sin licencia declarada (bloqueo 451) | Bloqueado por DMCA desde 2026-02-05; fuera por la regla 3 |

Tres lecturas impone esta tabla y conviene hacerlas antes de titular cantidad alguna. Primera: en manga hay dos upstreams principales con marca en español —el upstream Keiyoushi, contado una vez con sus dos sedes, y Project Nox— y sus conjuntos se cruzan en la mayoría de paquetes dedicados, así que sumarlos inflaría el doble. Segunda: en anime, las dos sedes del mismo upstream coinciden hoy en el conteo de paquetes en español y difieren en las versiones de casi todos ellos, así que cualquier ficha debe citar una sede y declarar la divergencia sin promediar. Tercera: en novela, las dos sedes coinciden hoy en las veinticinco entradas en español con las mismas versiones, y su diferencia de total vive fuera del español. Cada sección de candidatas desarrolla la lectura que le toca.

## Fichas de las sedes de manga

### Keiyoushi: el upstream completo que se cuenta una sola vez entre dos sedes

**keiyoushi/extensions** · https://github.com/keiyoushi/extensions · ★16026 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.json` (2027-01-01) en https://raw.githubusercontent.com/keiyoushi/extensions/repo/index.json · push: 2027-01-01 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extension repository for Mihon and variants» · notas de la casa: hoy el índice reducido `repo/index.min.json` devuelve 404 y el `repo/index.pb` responde 200; el conteo se hizo sobre el JSON completo, con 216 paquetes con al menos una fuente en español de 1.842 paquetes y 2.965 fuentes.

El upstream Keiyoushi es, en volumen de marca en español, la primera sede que hay que saber leer en manga y también la más fácil de contar dos veces. Su índice completo declara 221 fuentes en español repartidas en 216 paquetes: 140 son paquetes dedicados con segmento `.es.` en el nombre del paquete —todos ellos con su fuente en español— y 76 son paquetes de alcance general que tienen alguna fuente en español entre otras. Aparte van 12 fuentes con `es-419`, que esta pieza no suma al titular en español neutro porque el propio índice las distingue. De los 140 paquetes dedicados, la advertencia de contenido que trae el índice completo se reparte en 39 con marca de contenido seguro, 67 con marca mixta y 34 con marca de contenido adulto; el campo literal se cita por candidata cuando la ficha lo trae, porque no equivale al campo binario de otros formatos.

### Cuong-tran: espejo de build del mismo upstream, no una segunda fuente

**cuong-tran/manga-repo** · https://github.com/cuong-tran/manga-repo · ★488 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.json` (2027-01-01) en https://raw.githubusercontent.com/cuong-tran/manga-repo/repo/index.json · push: 2027-01-01 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extensions for Komikku / Mihon & forks.» · notas de la casa: conteos idénticos a Keiyoushi hoy en las cuatro cifras de la tabla; su índice reducido también devuelve 404.

Contar Keiyoushi y cuong-tran como dos fuentes sumaría 432 paquetes donde hoy hay 216 construidos una sola vez. La identidad no es aproximada: coinciden el total de paquetes, el total de fuentes, los paquetes con fuente en español, las fuentes en español, los paquetes dedicados y las fuentes con la marca regional separada. Por eso la regla 5 de la matriz los trata como un upstream con dos sedes: la ficha de candidata cita ambas sedes cuando el paquete vive en ese upstream, pero el titular cuenta el paquete una vez. Quien necesite la segunda dirección —por ejemplo, porque su cliente acepta mejor esa sede— la encuentra aquí fichada con su push y su licencia del día, que es lo único que la distingue hoy de la primera.

### Cursed: dos candidatas con fuente en español en una sede menor declarada

**mojuru/cursed-manga-repo** · https://github.com/mojuru/cursed-manga-repo · ★189 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.json` (2027-01-01) en https://raw.githubusercontent.com/mojuru/cursed-manga-repo/repo/index.json · push: 2026-12-25 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extensions for Komikku / Mihon & forks.» · notas de la casa: la dirección anterior bajo `yuzono/cursed-manga-repo` redirige hoy a esta sede (301 comprobado en el barrido) y su índice reducido devuelve 404 en ambos propietarios.

Cursed es una sede pequeña —seis paquetes y cincuenta y dos fuentes— incluida en la matriz como sede menor declarada, ni inflada ni escondida. De sus seis paquetes, dos traen una fuente en español cada uno, con paquetes de alcance general y muchas fuentes por paquete: el caso contrario al paquete dedicado que premia la regla 2. Sus fichas de candidata van en la sección de manga con el campo literal de advertencia de contenido de este índice, que en ambos casos declara contenido adulto. Que una sede sea menor no la hace incorrecta; la hace menor, y así se titula.

### Yuzono manga: catálogo testimonial que hoy no aporta candidatas

**yuzono/manga-repo** · https://github.com/yuzono/manga-repo · ★19 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.min.json` (2027-01-01) en https://raw.githubusercontent.com/yuzono/manga-repo/repo/index.min.json · push: 2026-08-18 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Extension repository for Mihon and variants» · notas de la casa: verificado-sin-aporte hoy, con su conteo cero declarado en la tabla de sedes; no se omite en silencio.

Su índice del día trae dos entradas y ninguna en español: dos avisos de aplicación caducada, uno que se presenta como aplicación desactualizada y otro que pide pasar a una versión posterior del lector. El repositorio sigue vivo como dirección, con push de agosto de 2026, pero como catálogo de instalación está vacío de candidatas hoy. Ficharlo así evita dos errores a la vez: citarlo como sede en español que ya no lo es, y borrarlo del mapa como si nunca hubiera existido. Si su índice cambia, la ficha que hay que rehacer es esta, con fecha nueva.

### Project Nox manga: el segundo upstream, con su propio corte del día

**ProjectNox-org/manga-extensoes** · https://github.com/ProjectNox-org/manga-extensoes · ★9 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.min.json` (2027-01-01) en https://raw.githubusercontent.com/ProjectNox-org/manga-extensoes/repo/index.min.json · push: 2027-01-01 · licencia declarada: AGPL-3.0 · descripción citada: «Catálogo oficial e gratuito de extensões de mangá do Project Nox para Mihon e aplicativos compatíveis.» · notas de la casa: índice reducido vivo con push el mismo día del corte; sus tres cifras de español se declaran por separado en esta ficha porque no coinciden.

Project Nox publica en manga un índice reducido con 1.922 paquetes, del que 152 declaran `lang == "es"` a nivel de paquete: 143 son paquetes dedicados con segmento `.es.` y 9 son paquetes de alcance general que aun así declaran el código en español a nivel de paquete, un matiz que la sección de candidatas trata en su propio nivel. Si la unidad pasa a ser «paquete con alguna fuente en español», la cifra sube a 223 paquetes y 228 fuentes, porque setenta paquetes con otro idioma a nivel de paquete traen alguna fuente en español dentro. Las tres cifras son ciertas hoy y ninguna debe titularse sin su unidad al lado. En contenido, los 152 paquetes en español se reparten entre 115 sin marca de contenido adulto y 37 con esa marca en el campo binario de este formato; entre los dedicados, la cuenta es 108 y 35.

## Fichas de las sedes de anime y novela

### Project Nox anime y mojuru anime: un upstream, dos cortes, una sede por ficha

**ProjectNox-org/anime-extensoes** · https://github.com/ProjectNox-org/anime-extensoes · ★13 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.min.json` (2027-01-01) en https://raw.githubusercontent.com/ProjectNox-org/anime-extensoes/repo/index.min.json · push: 2026-12-30 · licencia declarada: AGPL-3.0 · descripción citada: «Catálogo oficial e gratuito de extensões de anime do Project Nox para Aniyomi, Anikku e aplicativos compatíveis.» · notas de la casa: sede citada por ficha en la sección de anime de esta pieza; la sede espejo se declara sin promediar versiones.

**mojuru/anime-repo** · https://github.com/mojuru/anime-repo · ★83 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.min.json` (2027-01-01) en https://raw.githubusercontent.com/mojuru/anime-repo/repo/index.min.json · push: 2026-12-30 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción: sin descripción en su casa · notas de la casa: la dirección anterior bajo `yuzono/anime-repo` redirige hoy a esta sede (301 comprobado) y sirve el mismo índice que la dirección antigua.

Ambas sedes dan hoy el mismo titular —302 paquetes en Project Nox y 267 en mojuru, con 45 paquetes en español en cada una— y sin embargo no son intercambiables a nivel de ficha: de los 45 paquetes en español comunes a las dos sedes, 41 traen versiones distintas hoy y en los 41 casos la versión mayor está en Project Nox; solo cuatro coinciden. Esta pieza cita Project Nox como sede única por ficha de anime y declara la divergencia con un ejemplo medido en cada sección que la necesita, porque promediar dos versiones de un mismo paquete produciría una versión que no existe en ningún índice. En contenido, los 45 paquetes en español de la sede citada se reparten entre 35 sin marca de contenido adulto y 10 con esa marca en el campo binario de este formato.

### Secozzi y salmanbappi: una sede sin aporte y una sede con una sola candidata

**Secozzi/aniyomi-extensions** · https://github.com/Secozzi/aniyomi-extensions · ★139 (GitHub, corte 1-ene-2027) · índice del día: `repo/index.json` (2027-01-01) en https://raw.githubusercontent.com/Secozzi/aniyomi-extensions/repo/index.json · push: 2026-12-27 · licencia declarada: Apache-2.0 · descripción: sin descripción en su casa · notas de la casa: verificado-sin-aporte hoy; su índice reducido de una entrada es un aviso de aplicación caducada y no el catálogo.

**salmanbappi/extensions-repo** · https://github.com/salmanbappi/extensions-repo · ★58 (GitHub, corte 1-ene-2027) · índice del día: `index.min.json` en la raíz de la rama principal (2027-01-01) en https://raw.githubusercontent.com/salmanbappi/extensions-repo/main/index.min.json · push: 2026-12-31 · licencia declarada: sin licencia declarada (la API no devuelve licencia en la raíz) · descripción citada: «Dedicated Anime Extensions Repository for Anikku» · notas de la casa: una sola candidata en español hoy, fichada en la sección de anime con su versión del día.

Secozzi trae hoy tres paquetes —Jellyfin, Stremio y Torbox, por los nombres que trae el índice— y ninguno declara fuente en español. Su índice reducido merece una frase porque engaña a quien abre la primera dirección que encuentra: una sola entrada que se presenta como aplicación desactualizada y remite a otro cliente. El catálogo real es el índice completo de tres paquetes, y con cero en español queda fichado sin aporte, por la misma regla que ficha a la sede testimonial de manga. Salmanbappi es el caso inverso en tamaño: un catálogo de anime de ciento tres paquetes con una única marca en español, dedicada y sin marca de contenido adulto, que se ficha completa más abajo en lugar de perderse en un promedio.

### Amrkmn/x: agregador derivado, fuera del ranking y declarado

**amrkmn/x** · https://github.com/amrkmn/x · ★43 (GitHub, corte 1-ene-2027) · configuración del día: `extensions.json` en la raíz de la rama principal (2027-01-01) en https://raw.githubusercontent.com/amrkmn/x/main/extensions.json · push: 2027-01-01 · licencia declarada: MIT · descripción citada: «Mihon & Aniyomi Extensions» · notas de la casa: fuera del ranking por la regla 6; sus cuatro orígenes apuntan a upstreams ya fichados en esta pieza.

Su configuración del día declara cuatro orígenes —el upstream completo de manga, la sede menor de manga, Secozzi y la sede de anime de mojuru— servidos como índices binarios bajo sus propios hosts. Es un trabajo de reempaquetado útil para quien quiere una sola dirección, pero a efectos de conteo no añade ninguna entrada que no esté ya fichada en su upstream de origen. Incluirlo en el ranking como si fuera una séptima fuente duplicaría cuatro veces el mismo trabajo de construcción y rompería la regla de duplicados contados una vez. Se ficha, se declara derivado y se deja fuera, que es exactamente lo que la regla 6 manda hacer con los agregadores.

### LNReader y Project Nox novela: veinticinco entradas en español compartidas y un total que difiere fuera de ellas

**lnreader/lnreader-plugins** · https://github.com/lnreader/lnreader-plugins · ★395 (GitHub, corte 1-ene-2027) · índice del día: `.dist/plugins.min.json` en la rama del tag `plugins/v3.0.0` (2027-01-01) en https://raw.githubusercontent.com/lnreader/lnreader-plugins/plugins/v3.0.0/.dist/plugins.min.json · push: 2026-12-30 · licencia declarada: MIT · descripción citada: «Repository to host plugin related issues, and requests for LNReader» · notas de la casa: sede oficial citada por ficha en la sección de novela; la misma ruta bajo la rama principal devuelve 404 hoy.

**ProjectNox-org/novel-extensoes** · https://github.com/ProjectNox-org/novel-extensoes · ★1 (GitHub, corte 1-ene-2027) · índice del día: `repo/.dist/plugins.min.json` (2027-01-01) en https://raw.githubusercontent.com/ProjectNox-org/novel-extensoes/repo/.dist/plugins.min.json · push: 2026-12-30 · licencia declarada: AGPL-3.0 · descripción citada: «Catálogo oficial e gratuito de plugins de novels do Project Nox para LNReader e aplicativos compatíveis.» · notas de la casa: el índice reducido en la raíz del repositorio devuelve 404 hoy y el binario responde 200; en las veinticinco entradas en español coincide hoy con la sede oficial en identificación y versión.

Las dos sedes difieren en el total —394 plugins en la oficial y 395 en Project Nox— y sin embargo en español son la misma lista: las veinticinco entradas con `lang == "Español"` coinciden en nombre, en identificador y en versión en ambas sedes. La entrada que explica el total distinto vive fuera del español: un plugin en portugués que hoy solo trae la sede de Project Nox. Esta pieza cita la sede oficial por ficha, como manda la regla de una sede por ficha, y declara el espejo con su licencia y su push propios, porque un espejo con licencia distinta no es un duplicado que se pueda borrar de la ficha: es otra publicación del mismo trabajo bajo otra licencia, y quien reutilice ese índice debe leer la suya.

### Los excluidos con motivo: dos históricos archivados y un bloqueo por DMCA

**tachiyomiorg/extensions** · https://github.com/tachiyomiorg/extensions · ★562 (GitHub, corte 1-ene-2027) · versión: sin índice vivo fichado al corte · push: 2024-01-08 · licencia declarada: Apache-2.0 · descripción citada: «Source extensions for the Tachiyomi app.» · notas de la casa: archivado según la API hoy; fuera del ranking por la regla 3 y conservado como referencia histórica.

**aniyomiorg/aniyomi-extensions** · https://github.com/aniyomiorg/aniyomi-extensions · ★853 (GitHub, corte 1-ene-2027) · versión: sin índice vivo fichado al corte · push: 2024-08-19 · licencia declarada: Apache-2.0 · descripción citada: «Source extensions for the Aniyomi app.» · notas de la casa: archivado según la API hoy; fuera del ranking por la regla 3 y conservado como referencia histórica.

**yuzono/aniyomi-extensions** · https://github.com/yuzono/aniyomi-extensions · versión: no verificable al corte (respuesta 451) · push: no consultable al corte · licencia declarada: sin licencia declarada consultable (bloqueo 451) · descripción: sin descripción consultable al corte · notas de la casa: la API devuelve hoy «Repository access blocked» con motivo de reclamación de derechos registrado el 2026-02-05; bloqueado no es lo mismo que archivado y esta ficha no los confunde.

Ninguno de los tres entra en el conteo de candidatas y los tres entran en la pieza, porque una matriz que excluye sin nombrar deja al lector sin manera de reconocer la dirección muerta cuando se la encuentre en una lista vieja. Los dos históricos conservan su valor documental —son el origen del que descienden los catálogos vivos— y su estado archivado es el dato que hay que citar junto a su nombre. El bloqueado se ficha con su código exacto de respuesta y su fecha de registro de bloqueo, sin reproducir el contenido del aviso legal más allá de ese dato.

## Manga en español: candidatas destacadas tras la matriz

El mapa de manga en español del día se lee por niveles, no por una sola cifra. En la sede de Project Nox hay 152 paquetes con `lang == "es"`: 143 dedicados y 9 de alcance general con el código en español a nivel de paquete. En el upstream Keiyoushi hay 216 paquetes con alguna fuente en español: 140 dedicados y 76 de alcance general con una fuente en español entre otras. Cruzando por cadena exacta de paquete, los dos conjuntos comparten 148 paquetes —139 de ellos dedicados en ambas sedes— y su unión suma 220 paquetes distintos, que es el titular honesto de manga si se quiere un solo número: doscientos veinte paquetes distintos con marca en español en al menos una de las dos sedes principales, contados una vez cada uno. Todo número mayor que ése obtenido sumando sedes estaría contando espejos o intersecciones dos veces.

Las fichas en prosa de esta sección son casos de trabajo elegidos para ejercitar cada regla: convergencia entre las dos sedes principales con y sin divergencia de versión, paquete que solo vive en una sede, paquete de alcance general con fuente en español y sede menor declarada. Los niveles que son completos y pequeños se fichan enteros: los cinco paquetes dedicados que viven en una sola sede principal y las dos candidatas de la sede menor. El resto queda contado por nivel en esta introducción y en el índice enlazado de cada sede.

### Cobertura de formatos de lectura y video: manga, manhwa, manhua, doujinshi, comics, novelas ligeras, novelas visuales, anime, donghua, series, películas, doramas, +18 (animado y real)

Esta pieza **cuenta paquetes en español por sede, no formatos**: el índice de cada sede declara idioma (o nombre de idioma), no el formato de la obra. La distinción de formato se anota **solo cuando el propio índice o el nombre del paquete/fuente la declara**, con la misma vara que el tipo de fuente: es una anotación de esta casa, no una certificación.

| Categoría | ¿Qué cubre en esta pieza? | Dónde se ficha | Nota metodológica |
|---|---|---|---|
| **Manga** | Obras de historieta japonesa (shonen, seinen, shojo, josei, kodomo, 4-koma, etc.) | Tabla manga (público, META, PRIVADA) | Formato genérico del catálogo; se anota **(manga)** solo cuando el nombre del paquete lo sugiere o el índice lo declara. |
| **Manhwa** | Historieta coreana (webtoon vertical, formato tradicional) | No declarado por ningún paquete en español al corte | Hueco: **ningún paquete de la pieza declara *manhwa* ni *webtoon* en su nombre ni en `language`. Quien lo busque debe revisar la lista de fuentes de cada paquete. |
| **Manhua** | Historieta china | SamuraiScan (`manhuaonline`) | Único caso con **(manhua)** explícito en el nombre del paquete. |
| **Doujinshi** | Comics de aficionados, obras derivadas, fan-works (incl. adulto) | E‑Hentai, Hitomi (sede menor Cursed) | Anotado **(doujinshi)** + contenido adulto declarado. No certifica autoría ni legalidad. |
| **Comics** | Cómics occidentales, indie, formato página | Mangas Sin Censura, Lector Hentai, orígenes MangaDex | Sin declarar salvo lo que diga el índice; **doujinshi son comics de aficionados** por definición. |
| **Novelas ligeras (LN)** | Texto fluido con ilustraciones, típicamente serializado | Tabla novelas (público, META, PRIVADA) | Índice LNReader no declara formato por plugin; se infiere del nombre del plugin. |
| **Novelas visuales (VN)** | Texto + imágenes + decisiones (ren'ai, ADV, NVL) | No hay plugins específicos declarados en español | Hueco: ningún plugin de novela declara *visual novel* en su identificador. |
| **Anime** | Animación japonesa (TV, OVA, ONA, película, especial) | Tabla anime (público, META, PRIVADA) | 45 paquetes dedicados `.es.` en Project Nox; formato implícito en `animeextension`. |
| **Donghua** | Animación china | MundoDonghua | Anotado **(fansub)** por ser animación; índice no distingue donghua vs anime. |
| **Series / Películas** | Video live-action, cine, cine general | Cine24h, CineCalidad, Cuevana, PelisPlusHD, etc. | Anotados **(agregador)** por ser video no-animado genérico. |
| **Doramas** | Drama live-action asiático (K-drama, J-drama, C-drama) | AsiaLiveAction, Doramasflix, Doramasyt, EnNovelas, Pandrama | Anotados **(agregador)**; no hay fansub dedicado en la pieza. |
| **+18 Animado** | Hentai, ecchi, animación adulta | Hentaijk, Hentaila, HentaiTk, Samato's Den, TioanimeH, VeoHentai | Anotados **(fansub)** + contenido adulto declarado. |
| **+18 Real** | Video adulto live-action | LocoPelis, MhdFlix, Latanime (parcial) | Anotados **(agregador)** + contenido adulto declarado. |

**Principios de esta casa:**
1. **Formato ≠ procedencia ≠ autorización.** La anotación de formato (ej. *manhua*) no certifica la región de la obra ni su licencia. Un paquete puede traer manhua chino traducido por un fansub español y publicarse en una sede sin licencia.
2. **Evidencia del índice.** Solo se anota lo que el índice declara (`language`, nombre de paquete, `content_type` si existe) o lo que el nombre del paquete/fuente hace explícito. La ausencia es un **hueco declarado**, no una afirmación negativa.
3. **Separación de columnas.** El formato se anota aparte del **tipo de fuente** (oficial/fansub/scanlation/agregador) y del **contenido adulto**, porque cada pregunta tiene su propia evidencia en el índice.
4. **Manhwa pendiente.** Al corte, **ningún paquete en español declara *manhwa* ni *webtoon coreano***. Quien lo busque debe inspeccionar la lista de fuentes de cada paquete o recurrir a lectores especializados (ej. Neko para MangaDex, que sí trae manhwa).

**Formato y procedencia, dos preguntas separadas.** La anotación de formato no certifica la región de la obra ni su autorización: un paquete puede traer manhua chino traducido por un fansub español y publicarse en una sede sin licencia. La pieza no mezcla las tres etiquetas en una sola columna: el formato se anota aparte del tipo de fuente y del contenido adulto, porque cada pregunta tiene su propia evidencia en el índice.

### Nivel dedicado en ambas sedes principales: convergencia con y sin divergencia

**InManga** · paquete `eu.kanade.tachiyomi.extension.es.inmanga` · versión hoy: 1.6.3 en Project Nox y 1.6.3 en el upstream Keiyoushi · marca: `lang == "es"` y fuente con `language == "es"` · fuente citada: InManga en ambas sedes **(oficial)** · notas: paquete dedicado en las dos sedes principales, contado una vez citando ambas; sin divergencia de versión hoy; contenido sin marca de adulto en Project Nox y advertencia literal de contenido seguro en Keiyoushi.

**BarManga** · paquete `eu.kanade.tachiyomi.extension.es.barmanga` · versión hoy: 1.6.74 en Project Nox y 1.6.81 en el upstream Keiyoushi · marca: `lang == "es"` y fuente con `language == "es"` · fuente citada: BarManga en ambas sedes **(oficial)** · notas: paquete dedicado en ambas sedes con divergencia de versión declarada sin promediar; contenido sin marca de adulto en Project Nox y advertencia literal mixta en Keiyoushi.

**AKAYA** · paquete `eu.kanade.tachiyomi.extension.es.akaya` · versión hoy: 1.6.7 en Project Nox y 1.6.5 en el upstream Keiyoushi · marca: `lang == "es"` y fuente con `language == "es"` · fuente citada: AKAYA en ambas sedes **(scanlation)** · notas: paquete dedicado en ambas sedes con divergencia en sentido contrario al caso anterior —aquí la versión mayor está en Project Nox—, declarada sin promediar; contenido sin marca de adulto en Project Nox y advertencia literal mixta en Keiyoushi.

**ApollComics** · paquete `eu.kanade.tachiyomi.extension.es.apollcomics` · versión hoy: 1.6.65 en Project Nox y 1.6.72 en el upstream Keiyoushi · marca: `lang == "es"` y fuente con `language == "es"` · fuente citada: ApollComics en ambas sedes **(scanlation)** · notas: paquete dedicado en ambas sedes; contenido adulto declarado por las dos sedes en su campo propio —marca binaria activada en Project Nox y advertencia literal de contenido adulto en Keiyoushi— y nunca oculto en esta ficha.

**LectorManga.lat** · paquete `eu.kanade.tachiyomi.extension.es.lectormangalat` · versión hoy: 1.6.3 en Project Nox y 1.6.2 en el upstream Keiyoushi · marca: `lang == "es"` y fuente con `language == "es"` · fuente citada: LectorManga.lat en ambas sedes **(scanlation)** · notas: paquete dedicado en ambas sedes; el nombre citado termina en un sufijo que el índice trata como parte del nombre y así se reproduce; contenido sin marca de adulto en Project Nox y advertencia literal mixta en Keiyoushi.

**DragonTranslation.org** · paquete `eu.kanade.tachiyomi.extension.es.dragontranslationorg` · versión hoy: 1.6.70 en Project Nox y 1.6.77 en el upstream Keiyoushi · marca: `lang == "es"` y fuente con `language == "es"` · fuente citada: DragonTranslation.org en ambas sedes **(scanlation)** · notas: paquete dedicado en ambas sedes; el nombre citado termina en un sufijo que el índice trata como parte del nombre y así se reproduce; contenido sin marca de adulto en Project Nox y advertencia literal mixta en Keiyoushi.

Estos seis casos muestran por qué la regla de duplicados manda citar todas las sedes sin sumarlas: cada paquete vive en dos índices con versiones que hoy coinciden en un caso y divergen en cinco, y cualquier ficha que diera una sola versión sin decir de qué sede salió estaría mintiendo por omisión. La versión que importa para decidir es la del índice de la sede que cada persona tenga dada de alta en su lector, y por eso ambas quedan escritas.

### Nivel dedicado en una sola sede principal: los cinco casos, fichados enteros

**Capibara Comic** · paquete `eu.kanade.tachiyomi.extension.es.capibaracomic` · versión hoy: 1.6.69 en el upstream Keiyoushi · marca: paquete dedicado con fuente de `language == "es"` · fuente citada: Capibara Comic **(scanlation)** · notas: único paquete dedicado del upstream Keiyoushi ausente del conjunto con `lang == "es"` de Project Nox; no se confunda con el paquete de nombre parecido que sí vive en ambas sedes, porque la cadena de paquete es otra; contenido con advertencia literal mixta en Keiyoushi.

**InfraFandub** · paquete `eu.kanade.tachiyomi.extension.es.infrafandub` · versión hoy: 1.6.66 en Project Nox · marca: `lang == "es"` · fuente citada: InfraFandub **(fansub)** · notas: paquete dedicado que hoy solo aparece en el conjunto en español de Project Nox y no en el upstream Keiyoushi; contenido sin marca de adulto en el campo binario de este índice.

**SamuraiScan** · paquete `eu.kanade.tachiyomi.extension.es.manhuaonline` · versión hoy: 1.6.79 en Project Nox · marca: `lang == "es"` · fuente citada: SamuraiScan **(scanlation)** · notas: paquete dedicado solo en Project Nox en el barrido de hoy; el nombre citado y el segmento final del paquete no coinciden entre sí y ambas formas literales quedan citadas tal como las trae el índice; contenido sin marca de adulto.

**Es.Mi2Manga** · paquete `eu.kanade.tachiyomi.extension.es.esmi2manga` · versión hoy: 1.6.63 en Project Nox · marca: `lang == "es"` · fuente citada: Es.Mi2Manga **(scanlation)** · notas: paquete dedicado solo en Project Nox en el barrido de hoy; contenido adulto declarado en el campo binario de este índice.

**Manga Romance** · paquete `eu.kanade.tachiyomi.extension.es.mangaromance` · versión hoy: 1.6.64 en Project Nox · marca: `lang == "es"` · fuente citada: Manga Romance **(scanlation)** · notas: paquete dedicado solo en Project Nox en el barrido de hoy; contenido sin marca de adulto en el campo binario de este índice.

### Nivel de alcance general con marca en español: la prioridad menor de la regla 2

La regla 2 premia el paquete dedicado sobre el paquete de alcance general con una fuente en español entre muchas, y este nivel muestra por qué la distinción importa. Un paquete de alcance general puede traer una sola fuente en español entre decenas de idiomas: su marca en español es real en el índice, pero la experiencia de lectura en español depende de esa única fuente y no de un paquete construido para ella.

**MangaDex** · paquete `eu.kanade.tachiyomi.extension.all.mangadex` · versión hoy: 1.6.7 en Project Nox y 1.6.9 en el upstream Keiyoushi · marca: paquete de alcance general; en Project Nox declara el código `all` a nivel de paquete con fuentes en español y regional mexicano dentro de su lista, y en Keiyoushi trae una fuente con `language == "es"` entre 62 fuentes · fuente citada: MangaDex en ambas sedes · notas: nivel de prioridad menor por la regla 2 aunque el nombre sea conocido; contenido sin marca de adulto en Project Nox y advertencia literal mixta en Keiyoushi; no es paquete dedicado en español en ninguna de las dos sedes.

En Project Nox quedan además nueve paquetes de alcance general que declaran `lang == "es"` a nivel de paquete, un nivel intermedio entre el dedicado `.es.` y el `all` con una fuente: el código del paquete es el español, pero el nombre del paquete declara alcance general y sus fuentes traen otros idiomas además del español. Se tabulan completos con su versión del día porque son nueve y caben; el caso cruzado con la otra sede se desarrolla tras la tabla.

| Nombre citado | Paquete | Versión hoy en Project Nox | Marca | Fuentes citadas y su idioma | Tipo de fuente | Contenido |
|---|---|---|---|---|---|---|
| AchyManga | `eu.kanade.tachiyomi.extension.all.achymanga` | 1.6.3 | `lang == "es"` | AchyManga (`es`), AchyManga (`en`) | (agregador) | Sin marca de adulto |
| D9 Comics | `eu.kanade.tachiyomi.extension.all.d9comics` | 1.6.2 | `lang == "es"` | D9 Comics (`es`), D9 Comics (`en`), D9 Comics (`pt-BR`) | (agregador) | Sin marca de adulto |
| Kaktustoon | `eu.kanade.tachiyomi.extension.all.kaktustoon` | 1.6.0 | `lang == "es"` | Kaktustoon (`es`), Kaktustoon (`pt-BR`), Kaktustoon (`tr`) | (agregador) | Sin marca de adulto |
| Lector Hentai | `eu.kanade.tachiyomi.extension.all.lectorhentai` | 1.6.4 | `lang == "es"` | Lector Hentai (`es`), Lector Hentai (`en`), Lector Hentai (`pt-BR`), Lector Hentai (`fr`), Lector Hentai (`ru`) | (fansub) | Contenido adulto declarado |
| Lezhin | `eu.kanade.tachiyomi.extension.all.lezhin` | 1.6.1 | `lang == "es"` | Lezhin (`es`), Lezhin (`fr`), Lezhin (`de`), Lezhin (`th`) | (oficial) | Sin marca de adulto |
| Mangas Sin Censura | `eu.kanade.tachiyomi.extension.all.mangasincensura` | 1.6.5 | `lang == "es"` | Mangas Sin Censura (`es`), Uncensored Manga (`en`) | (fansub) | Contenido adulto declarado |
| Miau Scan | `eu.kanade.tachiyomi.extension.all.miauscan` | 1.6.12 | `lang == "es"` | Miau Scan (`es`), Miau Scan (`pt-BR`) | (scanlation) | Sin marca de adulto |
| One Piece Fans | `eu.kanade.tachiyomi.extension.all.onepiecefans` | 1.6.3 | `lang == "es"` | One Piece Fans (`es`), One Piece Fans (`en`) | (fansub) | Sin marca de adulto |
| SwordMangas | `eu.kanade.tachiyomi.extension.all.swordmangas` | 1.6.4 | `lang == "es"` | SwordMangas (`es`), SwordMangas (`en`) | (scanlation) | Sin marca de adulto |

**AchyManga cruzado.** La primera fila de la tabla anterior vive también en el upstream Keiyoushi como paquete de alcance general con una fuente en español entre dos: versión 1.6.2 allí frente a 1.6.3 en Project Nox, con advertencia literal mixta de contenido en Keiyoushi y sin marca de adulto en Project Nox. Se cita en ambos niveles porque es el mismo paquete contado una vez con dos sedes, y su caso enseña que ni siquiera el nivel intermedio elimina la divergencia de versiones entre sedes.

Del upstream Keiyoushi quedan fuera de las fichas en prosa 76 paquetes de alcance general con alguna fuente en español y fuera de Project Nox quedan 71 paquetes con otro idioma a nivel de paquete que traen alguna fuente en español. Ambos grupos están contados por sede en la introducción de esta sección y sus entradas completas viven en los índices enlazados; ficharlos uno a uno excede el objeto de esta pieza y se declara como hueco al final, con nombre y fecha.

### Sede menor declarada: las dos candidatas de Cursed

**E-Hentai** · paquete `eu.kanade.tachiyomi.extension.all.ehentai` · versión hoy: 1.6.3 en Cursed · marca: paquete de alcance general con una fuente de `language == "es"` entre 17 fuentes · fuente citada en español: E-Hentai **(agregador adulto)** · notas: sede menor declarada; contenido adulto declarado en el campo literal de este índice; el mismo paquete existe en el índice de Project Nox con otro código de idioma a nivel de paquete y otra versión, sin marca en español allí, y no existe en el índice completo de Keiyoushi en el barrido de hoy.

**Hitomi** · paquete `eu.kanade.tachiyomi.extension.all.hitomi` · versión hoy: 1.6.45 en Cursed · marca: paquete de alcance general con una fuente de `language == "es"` entre 26 fuentes · fuente citada en español: Hitomi **(agregador adulto)** · notas: sede menor declarada; contenido adulto declarado en el campo literal de este índice; el mismo paquete existe en el índice de Project Nox con otro código a nivel de paquete y otra versión, sin marca en español allí, y no existe en el índice completo de Keiyoushi en el barrido de hoy.

Ambas candidatas entran por la marca de su sede y salen destacadas por ninguna otra regla: son paquetes de alcance general, con una sola fuente en español cada uno y con contenido adulto declarado. Ficharlas con esos tres datos juntos es exactamente lo que la regla 7 manda hacer con la sede menor: ni inflarla a titular ni esconderla por pudor.

## Anime en español: candidatas destacadas tras la matriz

En anime, la sede citada por ficha es Project Nox, por la regla de un upstream con dos cortes: su índice de hoy trae 302 paquetes, 45 de ellos dedicados con `lang == "es"`, y los 45 se tabulan completos a continuación con su versión del día. La sede mojuru trae los mismos 45 paquetes con el mismo conteo, pero 41 versiones distintas —en los 41 casos, menores que las de Project Nox hoy— y solo cuatro coincidencias exactas: BeatZ Anime, EnNovelas, Samato's Den: Videos y VeoHentai. Ninguna versión de la tabla promedia ambas sedes; quien tenga dada de alta la sede mojuru debe buscar allí su versión de hoy, que esta pieza no tabula paquete a paquete y declara como hueco menor al final.

| Nombre citado | Paquete | Versión hoy en Project Nox | Marca | Fuente citada | Tipo de fuente | Contenido |
| --- | --- | --- | --- | --- | --- | --- |
| Aniyomi: AnimeAv1 | `eu.kanade.tachiyomi.animeextension.es.animeav1` | 16.24 | `es` | AnimeAv1 | (fansub) | Sin marca de adulto |
| Aniyomi: Animejl | `eu.kanade.tachiyomi.animeextension.es.animejl` | 16.41 | `es` | Animejl | (fansub) | Contenido adulto declarado |
| Aniyomi: AnimeLatinoHD | `eu.kanade.tachiyomi.animeextension.es.animelatinohd` | 16.70 | `es` | AnimeLatinoHD | (fansub) | Sin marca de adulto |
| Aniyomi: Animenix | `eu.kanade.tachiyomi.animeextension.es.animenix` | 16.40 | `es` | Animenix | (fansub) | Sin marca de adulto |
| Aniyomi: AsiaLiveAction | `eu.kanade.tachiyomi.animeextension.es.asialiveaction` | 16.69 | `es` | AsiaLiveAction | (agregador) | Sin marca de adulto |
| Aniyomi: az-animex | `eu.kanade.tachiyomi.animeextension.es.azanimex` | 16.8 | `es` | az-animex | (fansub) | Sin marca de adulto |
| Aniyomi: BeatZ Anime | `eu.kanade.tachiyomi.animeextension.es.beatzanime` | 16.6 | `es` | BeatZ Anime | (fansub) | Sin marca de adulto |
| Aniyomi: Cine24h | `eu.kanade.tachiyomi.animeextension.es.cine24h` | 16.41 | `es` | Cine24h | (agregador) | Sin marca de adulto |
| Aniyomi: CineCalidad | `eu.kanade.tachiyomi.animeextension.es.cinecalidad` | 16.59 | `es` | CineCalidad | (agregador) | Sin marca de adulto |
| Aniyomi: Cineplus123 | `eu.kanade.tachiyomi.animeextension.es.cineplus123` | 16.36 | `es` | Cineplus123 | (agregador) | Sin marca de adulto |
| Aniyomi: Cuevana | `eu.kanade.tachiyomi.animeextension.es.cuevana` | 16.86 | `es` | Cuevana3Eu | (agregador) | Sin marca de adulto |
| Aniyomi: DeTodoPeliculas | `eu.kanade.tachiyomi.animeextension.es.detodopeliculas` | 16.38 | `es` | DeTodo Peliculas | (agregador) | Sin marca de adulto |
| Aniyomi: Doramasflix | `eu.kanade.tachiyomi.animeextension.es.doramasflix` | 16.73 | `es` | Doramasflix | (agregador) | Sin marca de adulto |
| Aniyomi: Doramasyt | `eu.kanade.tachiyomi.animeextension.es.doramasyt` | 16.56 | `es` | Doramasyt | (agregador) | Sin marca de adulto |
| Aniyomi: EnNovelas | `eu.kanade.tachiyomi.animeextension.es.ennovelas` | 16.32 | `es` | EnNovelas | (agregador) | Sin marca de adulto |
| Aniyomi: FlixLatam | `eu.kanade.tachiyomi.animeextension.es.flixlatam` | 16.47 | `es` | FlixLatam | (agregador) | Sin marca de adulto |
| Aniyomi: Gnula | `eu.kanade.tachiyomi.animeextension.es.gnula` | 16.70 | `es` | Gnula | (agregador) | Sin marca de adulto |
| Aniyomi: Hackstore | `eu.kanade.tachiyomi.animeextension.es.hackstore` | 16.60 | `es` | Hackstore | (agregador) | Sin marca de adulto |
| Aniyomi: Hentaijk | `eu.kanade.tachiyomi.animeextension.es.hentaijk` | 16.34 | `es` | Hentaijk | (fansub) | Contenido adulto declarado |
| Aniyomi: Hentaila | `eu.kanade.tachiyomi.animeextension.es.hentaila` | 16.65 | `es` | Hentaila | (fansub) | Contenido adulto declarado |
| Aniyomi: HentaiTk | `eu.kanade.tachiyomi.animeextension.es.hentaitk` | 16.42 | `es` | HentaiTk | (fansub) | Contenido adulto declarado |
| Aniyomi: Jkanime | `eu.kanade.tachiyomi.animeextension.es.jkanime` | 16.74 | `es` | Jkanime | (fansub) | Sin marca de adulto |
| Aniyomi: Katanime | `eu.kanade.tachiyomi.animeextension.es.katanime` | 16.40 | `es` | Katanime | (fansub) | Sin marca de adulto |
| Aniyomi: LACartoons | `eu.kanade.tachiyomi.animeextension.es.lacartoons` | 16.41 | `es` | LACartoons | (agregador) | Sin marca de adulto |
| Aniyomi: LaMovie | `eu.kanade.tachiyomi.animeextension.es.lamovie` | 16.48 | `es` | LaMovie | (agregador) | Sin marca de adulto |
| Aniyomi: Latanime | `eu.kanade.tachiyomi.animeextension.es.latanime` | 16.64 | `es` | Latanime | (fansub) | Contenido adulto declarado |
| Aniyomi: LegionAnime | `eu.kanade.tachiyomi.animeextension.es.legionanime` | 16.68 | `es` | LegionAnime | (fansub) | Sin marca de adulto |
| Aniyomi: LocoPelis | `eu.kanade.tachiyomi.animeextension.es.locopelis` | 16.55 | `es` | LocoPelis | (agregador) | Contenido adulto declarado |
| Aniyomi: MetroSeries | `eu.kanade.tachiyomi.animeextension.es.metroseries` | 16.49 | `es` | MetroSeries | (agregador) | Sin marca de adulto |
| Aniyomi: MhdFlix | `eu.kanade.tachiyomi.animeextension.es.mhdflix` | 16.43 | `es` | MhdFlix | (agregador) | Contenido adulto declarado |
| Aniyomi: MonosChinos | `eu.kanade.tachiyomi.animeextension.es.monoschinos` | 16.74 | `es` | MonosChinos | (fansub) | Sin marca de adulto |
| Aniyomi: MundoDonghua | `eu.kanade.tachiyomi.animeextension.es.mundodonghua` | 16.63 | `es` | MundoDonghua | (fansub) | Sin marca de adulto |
| Aniyomi: Pandrama | `eu.kanade.tachiyomi.animeextension.es.pandrama` | 16.21 | `es` | Pandrama | (agregador) | Sin marca de adulto |
| Aniyomi: PelisForte | `eu.kanade.tachiyomi.animeextension.es.pelisforte` | 16.72 | `es` | PelisForte | (agregador) | Sin marca de adulto |
| Aniyomi: PelisPlusHD | `eu.kanade.tachiyomi.animeextension.es.pelisplushd` | 16.115 | `es` | PelisPlusHD | (agregador) | Sin marca de adulto |
| Aniyomi: PelisPlusPh | `eu.kanade.tachiyomi.animeextension.es.pelisplusph` | 16.116 | `es` | PelisPlusPh | (agregador) | Sin marca de adulto |
| Aniyomi: Samato's Den: Videos | `eu.kanade.tachiyomi.animeextension.es.samatodenvideos` | 16.5 | `es` | Samato's Den: Videos | (fansub) | Contenido adulto declarado |
| Aniyomi: SeriesKao | `eu.kanade.tachiyomi.animeextension.es.serieskao` | 16.44 | `es` | SeriesKao | (agregador) | Sin marca de adulto |
| Aniyomi: SoloLatino | `eu.kanade.tachiyomi.animeextension.es.sololatino` | 16.45 | `es` | SoloLatino | (agregador) | Sin marca de adulto |
| Aniyomi: TioanimeH | `eu.kanade.tachiyomi.animeextension.es.tioanimeh` | 16.50 | `es` | TioAnime, TioHentai | (fansub) | Contenido adulto declarado |
| Aniyomi: VeoHentai | `eu.kanade.tachiyomi.animeextension.es.veohentai` | 16.3 | `es` | VeoHentai | (fansub) | Contenido adulto declarado |
| Aniyomi: VerAni.me | `eu.kanade.tachiyomi.animeextension.es.veranime` | 16.22 | `es` | VerAni.me | (fansub) | Sin marca de adulto |
| Aniyomi: VerAnimes | `eu.kanade.tachiyomi.animeextension.es.veranimes` | 16.39 | `es` | VerAnimes | (fansub) | Sin marca de adulto |
| Aniyomi: VerPelisTop | `eu.kanade.tachiyomi.animeextension.es.verpelistop` | 16.30 | `es` | VerPelisTop | (agregador) | Sin marca de adulto |
| Aniyomi: Zonaleros | `eu.kanade.tachiyomi.animeextension.es.zonaleros` | 16.38 | `es` | Zonaleros | (agregador) | Sin marca de adulto |

Tres filas de la tabla merecen frase propia porque ejercitan reglas distintas. **Aniyomi: AnimeAv1** es el ejemplo medido de la divergencia entre sedes: 16.24 en Project Nox frente a 16.14 en mojuru hoy, sin marca de adulto en ninguna de las dos; citar una sola versión sin sede sería el error que esta sección existe para evitar. **Aniyomi: Cuevana** trae la fuente citada con un nombre distinto del nombre del paquete —el paquete termina en `cuevana` y la fuente se cita como Cuevana3Eu— y ambas formas literales quedan en la tabla porque el índice no las iguala. **Aniyomi: TioanimeH** es el único paquete de la tabla con dos fuentes en español declaradas en la sede citada y trae además la marca de contenido adulto del índice.

**Aniyomi: ReAnime** · paquete `eu.kanade.tachiyomi.animeextension.es.reanime` · versión hoy: 16.4 en salmanbappi · marca: `lang == "es"` · fuente citada: ReAnime · notas: única candidata en español de su sede, paquete dedicado sin marca de adulto; se ficha en prosa porque su sede es distinta de la sede citada en la tabla y la regla de una sede por ficha manda no mezclarla en el conteo de Project Nox.

## Novela en español: candidatas destacadas tras la matriz

En novela, la sede citada por ficha es la oficial de LNReader y la marca es el nombre completo del idioma en el campo `lang`. Hoy hay 25 plugins con `lang == "Español"` de 394 en esa sede, y la sede espejo de Project Nox trae las mismas 25 entradas con los mismos identificadores y las mismas versiones: en español, las dos sedes son hoy la misma lista, y la diferencia de total —395 frente a 394— vive en un plugin en portugués que solo trae el espejo. El índice de plugins no trae campo de contenido en sus entradas, así que ninguna ficha de esta sección afirma ni niega contenido adulto: ese hueco se declara por ficha en grupo y se rehace solo si el formato lo publica.

| Nombre citado | Identificador | Versión hoy | Marca | Tipo de fuente (casa) |
| --- | --- | --- | --- | --- |
| AllNovelRead | `allnovelread` | 1.2.12 | `Español` | (scanlation) |
| AnimesHoy12 | `AnimesHoy12` | 2.5.0 | `Español` | (fansub) |
| Anslid | `anslid` | 2.5.0 | `Español` | (scanlation) |
| DevilNovels | `devilnovels` | 1.0.0 | `Español` | (scanlation) |
| Hasu Translations | `HasuTL` | 1.0.0 | `Español` | (scanlation) |
| LightNovelDaily | `lightnoveldaily` | 1.0.1 | `Español` | (agregador) |
| MiraiK Novels | `miraiknovels` | 1.0.1 | `Español` | (scanlation) |
| MTL Novel (ES) | `mtlnovel-es` | 1.1.4 | `Español` | (agregador) |
| NOVA | `nova` | 1.1.1 | `Español` | (scanlation) |
| NovelaenEspanol | `novelaenespanol` | 1.0.1 | `Español` | (scanlation) |
| NovelaLigera4Fan | `novelaligera4fan` | 1.0.1 | `Español` | (scanlation) |
| Novelas Ligera | `novelasligera` | 1.0.0 | `Español` | (scanlation) |
| Novelas MTL | `novelasmtl` | 1.0.1 | `Español` | (agregador) |
| Novelas Topcur | `novelastopcur` | 1.0.1 | `Español` | (scanlation) |
| Novels2 | `novels2` | 1.0.1 | `Español` | (scanlation) |
| Novel Translations | `noveltranslations18` | 1.0.1 | `Español` | (scanlation) |
| Novelyra | `novelyra` | 1.0.2 | `Español` | (scanlation) |
| Oasis Translations | `oasistranslations` | 1.0.0 | `Español` | (scanlation) |
| Pancho Translations | `panchotranslations` | 2.5.0 | `Español` | (scanlation) |
| ReinoWuxia | `reinowuxia` | 1.0.1 | `Español` | (scanlation) |
| SkyNovels | `skynovels` | 1.1.0 | `Español` | (scanlation) |
| TC & Sega | `TCSega` | 1.2.13 | `Español` | (scanlation) |
| Traducciones Amistosas | `traducciones` | 2.5.0 | `Español` | (scanlation) |
| TuNovelaLigera | `tunovelaligera` | 1.2.2 | `Español` | (scanlation) |
| Yuuki Tls | `yuukitls` | 1.0.0 | `Español` | (scanlation) |

**MTL Novel (ES)** · identificador `mtlnovel-es` · versión hoy: 1.1.4 en LNReader y 1.1.4 en Project Nox · marca: `lang == "Español"` · fuente citada: MTL Novel (ES) · notas: el propio nombre citado declara traducción automática en su sigla; esta ficha registra esa declaración del nombre y no certifica procedencia ni calidad de la traducción, que el índice no mide; sin campo de contenido en el formato.

**TC & Sega** · identificador `TCSega` · versión hoy: 1.2.13 en LNReader y 1.2.13 en Project Nox · marca: `lang == "Español"` · fuente citada: TC & Sega · notas: la versión 1.2.13 es la mayor de la serie 1.2.x en la tabla de hoy, junto a AllNovelRead con 1.2.12; una versión mayor en el índice no certifica funcionamiento ni calidad, solo publicación más reciente en esa serie; sin campo de contenido en el formato.

Cuatro entradas de la tabla comparten hoy la versión 2.5.0 —AnimesHoy12, Anslid, Pancho Translations y Traducciones Amistosas— y sus direcciones de script en el índice comparten también el marcador de plantilla de un mismo sistema de publicación. Se declaran como grupo porque su versión y su plantilla son un dato del índice del día, no una inferencia de esta casa: quien las evalúe debe saber que las cuatro cuelgan de la misma familia de plantilla hoy, aunque cada fila se ficha por su nombre y su identificador propios.

## Tutorial de comprobación responsable en casa

Este tutorial no instala nada. Enseña el gesto de papel que hay que hacer antes de instalar nada en un lector real, con el índice de la sede abierto y un cuaderno al lado.

1. **Abre el índice de la sede, no una lista de memoria.** Desde la ficha de sede de esta pieza, abre el índice enlazado en la sección de enlaces y confirma que responde hoy. Una dirección que devuelve aviso de caducidad no es una sede: es el caso de las dos sedes sin aporte fichado arriba.
2. **Busca el paquete por su cadena exacta.** Copia la cadena del paquete —o el identificador, en novela— desde una lista fiable al campo de búsqueda del índice. Anota nombre citado, paquete, versión de hoy, marca literal y fuentes citadas, tal como aparecen, sin traducir códigos de un formato a otro.
3. **Clasifica el nivel antes de opinar.** Paquete dedicado en español primero; paquete de alcance general con el código en español a nivel de paquete después; paquete de alcance general con una sola fuente en español al final. La clasificación se escribe en el cuaderno junto al paquete, porque dos personas pueden discrepar de la prioridad y esa discrepancia se resuelve hablando de niveles, no de gustos.
4. **Cruza sedes sin sumar.** Si la misma cadena aparece en dos sedes, anota una fila por sede con su versión de hoy y cuenta el paquete una sola vez. Nunca promedies versiones: la versión que existe es la de cada índice, y la divergencia entre sedes es un dato, no un error de lectura.
5. **Lee el campo de contenido en su formato propio.** En índice reducido es un valor binario; en índice completo es una advertencia literal con tres valores posibles; en plugins de novela no existe. Anota el literal de la sede que uses y no lo traduzcas al sistema de otra sede.
6. **Comprueba que la sede vive hoy.** Push reciente, sin archivar y sin bloquear, con fecha de la comprobación. Si la sede dio 451 o aparece archivada, la candidata no se recomienda hoy aunque su marca en español sea perfecta en un índice viejo.
7. **Cierra el cuaderno con la frase completa.** Sede, dirección exacta comprobada, paquete, versión y fecha, marca literal, fuentes citadas, campo de contenido literal y qué quedó fuera sin comprobar. Una recomendación sin ese sobre es una opinión disfrazada de dato.

## 🧾 Lo que se probó

### 🧪 Lo que se probó

- **Barrido de índices el mismo día de escritura, 1 de enero de 2027, 07:47–07:48 AST (-04:00).** Cada índice de la tabla de sedes se abrió en su dirección real y se recontó su marca de español con la unidad declarada por formato: respuestas 200 en los once índices contados; 404 hoy en los índices reducidos de Keiyoushi y cuong-tran, en el de Cursed bajo ambos propietarios, en la raíz de Project Nox novela y en la ruta equivocada de LNReader bajo su rama principal; 200 hoy en los binarios alternativos comprobados sin recontar.
- **Reconteo frente a la fase de alcance de esta misma mañana.** Las cifras titulares por sede coinciden hoy con las medidas entre las 07:04 y las 07:08 AST en la fase previa de esta casa: delta cero en paquetes en español por sede, en fuentes en español, en dedicados y en totales. La divergencia de versiones entre sedes de anime —41 de 45 paquetes— y la identidad completa de las 25 de novela se midieron en este barrido, no se heredaron.
- **Estado de cada repositorio por la API pública, solo lectura.** Push, licencia, estrellas, descripción y estado archivado de las catorce sedes consultables hoy; respuesta 451 con motivo de reclamación de derechos en la decimoquinta, fechada por el propio registro de bloqueo el 2026-02-05. Ningún token se imprimió en esta pieza ni en los archivos de trabajo.
- **Redirecciones vivas comprobadas hoy.** Las direcciones antiguas de anime y de Cursed redirigen a sus sedes actuales en mojuru (301), y la dirección antigua del repositorio de plugins de novela redirige a la sede oficial actual (301). Las fichas citan siempre el nombre canónico de destino.
- **Lo que no se probó.** No se instaló lector ni extensión alguna, no se abrió sitio destino, no se ejecutó script de plugin y no se midió funcionamiento, firma ni autorización de contenidos. Todo eso queda declarado como hueco y no como resultado.

## ⚖️ Veredicto

Se puede afirmar hoy, con el índice del día delante: en manga hay 220 paquetes distintos con marca en español entre las dos sedes principales contados sin duplicar espejos; en anime hay 45 paquetes dedicados en la sede citada, con la divergencia de versiones declarada; en novela hay 25 plugins en español idénticos en las dos sedes. Se puede afirmar también qué sedes no aportan hoy candidatas y por qué, con su código de respuesta o su conteo cero al lado.

Queda como hipótesis de trabajo —no como dato— que el paquete dedicado en español sea la mejor primera opción de lectura para cada persona: la matriz lo premia como criterio declarado, pero la experiencia real depende de la fuente concreta, de su estado hoy y del lector que la use, que esta pieza no midió.

No se sabe si alguna extensión funciona hoy contra su sitio destino, ni si su firma es la esperada, ni si el contenido que lee está autorizado. Quien decida instalar algo desde un índice hará bien en repetir el tutorial de esta pieza con su sede y su paquete exactos, ese día, antes de dar el paso.

## 🕳️ Huecos declarados

- **Funcionamiento sin verificar al corte (1-ene-2027).** Ninguna candidata se instaló ni se ejecutó; «destacada» significa únicamente que supera la matriz escrita sobre el índice del día, nada más.
- **Manga sin ficha individual en dos grupos contados.** Los 76 paquetes de alcance general con fuente en español del upstream Keiyoushi y los 71 paquetes con otro idioma a nivel de paquete que traen alguna fuente en español en Project Nox no reciben ficha en prosa en esta pieza; sus conteos por sede son del barrido de hoy y sus entradas completas viven en los índices enlazados.
- **Campo de contenido no comparable entre formatos.** El valor binario del índice reducido y la advertencia literal del índice completo se citan en su propio sistema; esta pieza no los equipara. En novela el formato no trae campo de contenido y ninguna ficha de esa sección lo afirma ni lo niega.
- **Versiones de la sede espejo de anime sin tabla propia.** Se declara el conteo de divergencias (41 de 45, con la versión mayor hoy en Project Nox en los 41 casos) y el ejemplo medido de AnimeAv1; la lista completa de versiones de mojuru vive en su índice enlazado.
- **Direcciones de fuente no reproducidas.** Por la regla de esta casa de no publicar directorio de sitios de lectura, las fichas citan nombres de fuente y las direcciones quedan en el campo correspondiente de cada índice enlazado.
- **Scripts de novela no abiertos uno a uno.** La sección de novela se apoya en el índice de plugins del día; el contenido de cada script enlazado desde ese índice no se leyó en este barrido.
- **Índices binarios sin recontar hoy.** Los formatos binarios alternativos citados responden 200 en la comprobación de hoy, pero el conteo de esta pieza se hizo sobre las formas legibles enlazadas y no sobre ellos.

## 🔁 Actualización y vigencia

Este corte se midió el viernes 1 de enero de 2027, entre las 07:47 y las 07:48 AST (-04:00), y cada conteo caduca con el primer push posterior de su sede: los índices de manga y el agregador derivado ya traían push del mismo día del corte, así que sus cifras son las primeras que una reedición tendría que rebarrer. Lo que se vuelve a medir en una reedición es exactamente lo de esta semana: la dirección viva de cada índice, el total de paquetes, la marca en español con su unidad, el nivel de cada candidata destacada y el estado archivado o bloqueado de cada repositorio. Las fichas de sede se rehacen con fecha nueva en cada barrido; las de candidata solo se conservan si su paquete sigue en el índice de su sede con la misma marca.

## ❓ Preguntas frecuentes

**1. ¿Qué significa exactamente que una extensión cuente como en español en esta pieza?** Significa que el índice de su sede, abierto hoy, trae la marca de español en su campo de idioma: el código corto en los índices de manga y anime, al menos una fuente con ese idioma en el índice completo de manga, o el nombre completo del idioma en los plugins de novela. Un nombre que suena español sin esa marca en el índice del día no entra en ningún conteo de esta publicación.

**2. ¿Por qué Keiyoushi y cuong-tran cuentan como una sola fuente si son dos direcciones distintas?** Porque hoy sus índices declaran los mismos totales y las mismas cuatro cifras en español, entrada por entrada en los conteos que esta pieza titula. Son dos sedes de un mismo trabajo de construcción, así que las fichas citan ambas direcciones y el titular cuenta cada paquete una sola vez, como manda la regla de duplicados de la matriz.

**3. ¿Cuál es entonces el número total de extensiones en español para manga?** Depende de la sede y de la unidad, y por eso esta pieza no da un total sin esas dos palabras al lado. En Project Nox son 152 paquetes con el código en español a nivel de paquete, y en el upstream Keiyoushi son 216 paquetes con alguna fuente en español. La unión de ambos conjuntos, sin duplicar los 148 paquetes comunes, da 220 paquetes distintos con marca en español en al menos una de las dos sedes principales hoy.

**4. ¿Por qué las fichas de anime citan las versiones de una sola sede y no las de las dos?** Porque las dos sedes de anime son cortes distintos de un mismo upstream y hoy difieren en la versión de 41 de los 45 paquetes en español. Promediar ambas versiones produciría un número que no existe en ningún índice, así que cada ficha cita la sede de Project Nox y declara la divergencia, con el ejemplo medido de AnimeAv1: 16.24 en la sede citada frente a 16.14 en la sede espejo.

**5. ¿Un paquete de alcance general con una sola fuente en español entre decenas cuenta como extensión en español?** Cuenta en el conteo amplio de su sede, porque la marca está en el índice del día, pero queda en el nivel de menor prioridad de la matriz. El caso trabajado en esta pieza es MangaDex, un paquete de alcance general con una fuente en español entre 62 en el upstream Keiyoushi: marca real en el conteo, prioridad menor que cualquier paquete dedicado en español.

**6. ¿Qué pasa con las sedes que hoy traen cero candidatas en español?** Se fichan como verificadas sin aporte, con su índice y su conteo cero al lado, en lugar de omitirse en silencio. Hoy son la sede de Secozzi en anime, con tres paquetes y ninguna marca en español, y el catálogo testimonial de manga de Yuzono, con dos avisos de caducidad. Si una de las dos vuelve a traer candidatas, su ficha es la que hay que rehacer con fecha nueva.

**7. ¿Por qué quedan fuera del ranking los catálogos históricos y el repositorio bloqueado?** Por la regla de catálogo vivo de la matriz, aplicada con su motivo escrito en cada ficha. Los dos históricos aparecen archivados en la API de hoy con pushes de 2024, y el repositorio de anime de Yuzono responde hoy con el código de bloqueo por reclamación de derechos registrado el 2026-02-05. Archivado y bloqueado son estados distintos y esta pieza los nombra por separado.

**8. ¿La marca de contenido adulto significa lo mismo en todas las sedes?** No, y por eso cada ficha cita el campo literal de su propia sede sin traducirlo al sistema de otra. Un formato usa un valor binario de sí o no, otro usa una advertencia literal con tres valores posibles, y el formato de novela no trae campo de contenido en sus entradas. Cuando una candidata vive en dos sedes, esta pieza escribe los dos literales tal como los trae cada índice.

**9. ¿Esta pieza recomienda instalar alguna de estas extensiones?** No. La pieza es documental: contó marcas en índices y fichó sedes y candidatas con la matriz escrita, sin instalar lector ni extensión alguna y sin abrir sitio destino. Que una candidata supere la matriz hoy no certifica que funcione contra su sitio, ni su firma, ni la autorización de lo que lee, y el tutorial de la casa enseña a repetir la comprobación de papel antes de cualquier instalación real.

**10. ¿Cómo sabe quien lee si un número de esta publicación sigue vigente?** Por la fecha del barrido escrita en la cabecera y en la sección de vigencia: cada conteo caduca con el primer push posterior de su sede. Antes de fiarse de una cifra para decidir, hay que reabrir el índice de esa sede ese día y repetir el conteo con la misma unidad, que es el gesto que el tutorial de esta pieza deja entrenado.

## 🔗 Enlaces

- Repositorio de keiyoushi/extensions: https://github.com/keiyoushi/extensions
- Índice del día de keiyoushi/extensions: https://raw.githubusercontent.com/keiyoushi/extensions/repo/index.json
- Repositorio de cuong-tran/manga-repo: https://github.com/cuong-tran/manga-repo
- Índice del día de cuong-tran/manga-repo: https://raw.githubusercontent.com/cuong-tran/manga-repo/repo/index.json
- Repositorio de mojuru/cursed-manga-repo: https://github.com/mojuru/cursed-manga-repo
- Índice del día de mojuru/cursed-manga-repo: https://raw.githubusercontent.com/mojuru/cursed-manga-repo/repo/index.json
- Repositorio de yuzono/manga-repo: https://github.com/yuzono/manga-repo
- Índice del día de yuzono/manga-repo: https://raw.githubusercontent.com/yuzono/manga-repo/repo/index.min.json
- Repositorio de ProjectNox-org/manga-extensoes: https://github.com/ProjectNox-org/manga-extensoes
- Índice del día de ProjectNox-org/manga-extensoes: https://raw.githubusercontent.com/ProjectNox-org/manga-extensoes/repo/index.min.json
- Repositorio de ProjectNox-org/anime-extensoes: https://github.com/ProjectNox-org/anime-extensoes
- Índice del día de ProjectNox-org/anime-extensoes: https://raw.githubusercontent.com/ProjectNox-org/anime-extensoes/repo/index.min.json
- Repositorio de mojuru/anime-repo: https://github.com/mojuru/anime-repo
- Índice del día de mojuru/anime-repo: https://raw.githubusercontent.com/mojuru/anime-repo/repo/index.min.json
- Repositorio de Secozzi/aniyomi-extensions: https://github.com/Secozzi/aniyomi-extensions
- Índice del día de Secozzi/aniyomi-extensions: https://raw.githubusercontent.com/Secozzi/aniyomi-extensions/repo/index.json
- Repositorio de salmanbappi/extensions-repo: https://github.com/salmanbappi/extensions-repo
- Índice del día de salmanbappi/extensions-repo: https://raw.githubusercontent.com/salmanbappi/extensions-repo/main/index.min.json
- Repositorio de amrkmn/x: https://github.com/amrkmn/x
- Configuración del día de amrkmn/x: https://raw.githubusercontent.com/amrkmn/x/main/extensions.json
- Repositorio de lnreader/lnreader-plugins: https://github.com/lnreader/lnreader-plugins
- Índice del día de lnreader/lnreader-plugins: https://raw.githubusercontent.com/lnreader/lnreader-plugins/plugins/v3.0.0/.dist/plugins.min.json
- Repositorio de ProjectNox-org/novel-extensoes: https://github.com/ProjectNox-org/novel-extensoes
- Índice del día de ProjectNox-org/novel-extensoes: https://raw.githubusercontent.com/ProjectNox-org/novel-extensoes/repo/.dist/plugins.min.json
- Repositorio histórico de tachiyomiorg/extensions: https://github.com/tachiyomiorg/extensions
- Repositorio histórico de aniyomiorg/aniyomi-extensions: https://github.com/aniyomiorg/aniyomi-extensions
- Repositorio bloqueado de yuzono/aniyomi-extensions: https://github.com/yuzono/aniyomi-extensions

😄 **Meme de la casa**

—Busqué una extensión en español y volví con tres formatos de índice.
—Y con la costumbre sana de contar cada espejo una sola vez. Bienvenido al barrido.

*💓 La Bandita informa a partir de fuentes fechadas.*

Remate propio: quien sabe qué sede sostiene su lista y qué campo declara el idioma ya ha empezado a decidir mejor que quien solo suma pantallas.

**Nota del corte — 1 de enero de 2027:** versiones, estados, licencias y contadores se revisaron en las fuentes enlazadas entre las 07:47 y las 07:48 AST de ese día; ningún dato certifica su vigencia posterior.

## 🗒️ Notas al pie

- (1-ene-2027) Verificación final: barrido de índices, recontaje por formato y estado de repositorios por la API pública, todo el mismo día de escritura y en la ventana horaria declarada en la sección de lo que se probó.
- (1-ene-2027) Del corte: los conteos titulares coinciden con la medición de alcance de esta misma mañana por delta cero en todas las cifras por sede; la divergencia de versiones entre sedes de anime y la identidad de novela son mediciones de este barrido.
- (1-ene-2027) Pendiente declarado: el funcionamiento de cada candidata contra su sitio destino queda sin verificar al corte y se rehace solo con prueba en dispositivo, fuera del alcance de esta pieza documental.

### Caso de evaluación: contar sin duplicar el espejo

Si tu caso es titular una cifra de manga, escribe primero la sede y la unidad, y solo después el número. Ante dos pantallas con el mismo paquete, la fila del cuaderno lleva una sola cuenta con las dos sedes citadas y, si las versiones difieren, las dos literales sin promediar.

### Caso de evaluación: paquete dedicado frente a alcance general

Ante dos candidatas con marca en español, pregunta primero si el paquete es dedicado o de alcance general y cuántas fuentes en español trae en total. La respuesta cambia la prioridad de lectura aunque ambas filas digan la misma palabra en el campo de idioma, porque una habla de un paquete construido para ese idioma y la otra de una fuente dentro de un paquete pensado para muchos.

### Caso de evaluación: campo de contenido en dos sistemas

No conviertas el valor binario de un formato en la advertencia literal de otro formato al comparar dos sedes. Anota cada literal en su fila, con el nombre de la sede al lado, y deja que la diferencia de sistemas quede visible en el cuaderno en lugar de aplanarla en una sola etiqueta inventada.

### Caso de evaluación: sede sin aporte que se cree sede en español

Ante una dirección vieja que hoy devuelve dos avisos de caducidad, no la cites como catálogo en español ni la borres del mapa. Fíchala como verificada sin aporte con la fecha del barrido, de modo que quien la encuentre mañana sepa que su vacío es un dato medido y no un olvido de quien la miró.

### Caso de evaluación: tabla de anime con sede única citada

Usa la tabla de anime como lista de paquetes dedicados de hoy en la sede citada, con su versión de ese día. Si tu lector tiene dada de alta la sede espejo, la versión que te importa es la de esa sede hoy, y la diferencia entre ambas es el recordatorio práctico de que un titular sin sede al lado no sirve para decidir.

### Lente de decisión: marca de idioma frente a nombre sonoro

Un nombre que suena español no mueve ningún conteo de esta casa: mueve el campo de idioma del índice del día, leído en el formato propio de cada sede. Cuando una lista de terceros discrepe con el índice, la discusión útil no es sobre el nombre, sino sobre qué campo se leyó, en qué sede y en qué fecha.

### Lente de decisión: índice vivo frente a dirección histórica

Una dirección archivada o bloqueada puede ser un origen legítimo de la historia de un catálogo y, al mismo tiempo, una mala respuesta para decidir hoy. Nombra ambas cosas por separado —el origen con su fecha y el estado de hoy con su código— y la recomendación del momento saldrá sola del contraste.

## Apéndice privado de trazabilidad · 1-ene-2027

### Alcance de esta copia privada

Esta copia mantiene íntegra la sustancia de la edición pública de la pieza 25. Solo cambian el título, que añade la mención «Archivo privado», la ventana del barrido —de las 07:10 a las 07:15 AST del borrador público a las 07:47 a las 07:48 AST de hoy, por el recontaje practicado el mismo día de escritura—, dos listas de fuentes completadas en la tabla de paquetes de alcance general con el código en español a nivel de paquete, y este apéndice. El recontaje de hoy repasó los índices reales de las sedes citadas (keiyoushi/extensions, cuong-tran/manga-repo, mojuru/cursed-manga-repo, yuzono/manga-repo, ProjectNox-org/manga-extensoes, ProjectNox-org/anime-extensoes, mojuru/anime-repo, Secozzi/aniyomi-extensions, salmanbappi/extensions-repo, lnreader/lnreader-plugins en su rama plugins/v3.0.0 y ProjectNox-org/novel-extensoes), el estado de cada repositorio por la API pública y las redirecciones vigentes hacia mojuru. Ningún conteo titular cambió frente al borrador público: todas las cifras por sede coinciden con delta cero, con la unidad declarada en cada fila. Si en el futuro una ficha cambia, la corrección debe anotarse con fecha y aplicarse el mismo día a las variantes correspondientes, sin reescribir el pasado en silencio.

### Registro de hechos, inferencias y límites

«Hecho» es lo observado y citado en las fichas al corte recontado el 1 de enero de 2027; «inferencia» es la lectura práctica para decidir entre sedes y niveles; «hueco» es lo que no se probó ni se ejecutó. Ninguna fila constituye recomendación de instalación ni certificación de funcionamiento, firma o autorización de contenidos.

| Grupo | Hecho observado hoy | Inferencia limitada | Hueco que permanece |
|---|---|---|---|
| Manga, upstream con dos sedes | 216 paquetes con alguna fuente en español y 140 paquetes dedicados en cada sede, con los mismos totales de 1.842 paquetes y 2.965 fuentes | Contar ambas sedes sumaría dos veces el mismo trabajo de construcción | Funcionamiento sin verificar; los paquetes no dedicados quedan contados por nivel y fichados en el índice de su sede |
| Manga, Project Nox y sede menor | 152 paquetes con lang en español en Project Nox; unión con el upstream anterior de 220 paquetes distintos; Cursed aporta 2 candidatas de alcance general | El titular de manga es la unión sin duplicar, no la suma de sedes | Contenido adulto citado en el campo propio de cada formato, sin equivalencia entre formatos |
| Anime | 45 paquetes dedicados en Project Nox y 45 en mojuru, con 41 versiones distintas y la mayor hoy en Project Nox en esos 41 casos; salmanbappi aporta 1 y Secozzi 0 | Cada ficha cita una sede y declara la divergencia sin promediar versiones | La lista completa de versiones de la sede espejo vive en su índice enlazado |
| Novela | 25 plugins con lang en español, idénticos en identificador y versión en LNReader y Project Nox; totales de 394 y 395 por un plugin en portugués solo en la segunda sede | En español ambas sedes dan hoy la misma lista y se cita una por ficha | El formato de plugins no trae campo de contenido en sus entradas |
| Derivado y excluidos | amrkmn/x reempaqueta cuatro upstreams ya fichados; dos históricos figuran archivados con push de 2024 y un repositorio de anime responde 451 por reclamación de derechos | El derivado queda fuera del ranking y los excluidos se nombran con su motivo | Los índices binarios alternativos responden 200 sin recontaje en esta pieza |

### Secuencia reproducible para una futura re-verificación

1. Abrir el índice real de cada sede en la sección de enlaces y recontar su marca de idioma con la unidad de su formato, anotando fecha y hora del barrido.
2. Consultar la API pública de cada repositorio para push, licencia, estrellas, descripción y estado archivado o bloqueado, y comprobar las redirecciones vigentes antes de citar un nombre canónico.
3. Cruzar paquetes entre sedes por cadena exacta o por identificador, contar cada duplicado una sola vez y citar todas sus sedes con sus versiones literales.
4. Declarar por ficha el campo de contenido en su formato propio y la procedencia por sede, sin traducir sistemas entre índices.
5. Registrar fecha, motivo y cambio en las variantes correspondientes el mismo día en que se corrija un dato.

### Observación de no instalación y corrección visible de esta edición

No se instaló lector ni extensión alguna, no se abrió sitio destino alguno y no se ejecutó script de plugin. La corrección visible respecto al borrador público quedó aplicada en la tabla de nueve paquetes de alcance general con el código en español a nivel de paquete: la fila de Lector Hentai completa hoy sus fuentes en francés y ruso además de las tres ya citadas, y la fila de Lezhin completa hoy su fuente en tailandés además de las tres ya citadas. Versiones, conteos, pushes, licencias y estrellas quedan sin cambio frente a ese borrador, según el recontaje de hoy. El borrador público conserva su propio corte de las 07:10 a las 07:15 AST; esta copia privada declara el suyo, de las 07:47 a las 07:48 AST, en cada ficha y sección afectadas.

