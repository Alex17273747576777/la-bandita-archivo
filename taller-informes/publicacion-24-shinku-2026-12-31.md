# Informe de publicación 24 · ShinKu, TachiyomiSY y Komikku: cadena de lectura

**Fecha:** 31 de diciembre de 2026 (fecha local de ejecución, AST)
**Repositorio:** `la-bandita-archivo` · rama `main` · base `27402f07a2248ddd66ae1230952a1d0250d97aab`
**Lector previsto:** quien ya leyó la ficha breve de ShinKu en la Publicación 17 y la genealogía general de la Publicación 22, y quiere decidir con la rama de lectura completa delante, sin confundir un fork en grafo con una derivación declarada ni una portada con una prueba.
**Prueba única:** la pieza ayuda a decidir mejor —qué lector de manga probar, con qué canal y qué límites— y evita la pérdida más frecuente del ecosistema: seguir una dirección muerta, instalar una copia homónima o migrar un respaldo entre eslabones sin comprobar el formato.

## Feynman · plantilla completa

### En palabras simples

Piensa en una familia de aplicaciones para leer páginas en el teléfono. En la raíz hubo un lector llamado Tachiyomi, cuya dirección hoy ya no abre ninguna puerta. Su sucesor Mihon mantuvo la casa: biblioteca ordenada, lector configurable y una llave en forma de archivo de respaldo para mudarse sin perder la colección. De esa casa salió un hijo trabajador, TachiyomiSY, que añadió herramientas de gestión —fusionar ediciones de una misma obra, mover series entre fuentes, filtrar por seguimiento— y publicó su trabajo con más calma en la puerta principal y más deprisa en un taller de desarrollo. De SY cuelgan dos inquilinos con nombres propios: Komikku, que toma las novedades de la casa con regularidad y publica cada pocas semanas, y ShinKu, que redecoró la casa entera, añadió un buscador que conversa en lenguaje natural y un traductor de bocadillos, y abre estrenos casi a diario. Alrededor de Komikku y de SY pululan además copias que cambiaron de rótulo —Hyoukan, Garasu, Chai— y algunas direcciones que ya no resuelven. Elegir bien no es elegir «el nombre más famoso», sino saber en qué piso vives, quién mantiene tu piso, qué licencia lo cubre y si tu copia de llaves —tu respaldo— abre la puerta del piso nuevo.

### Ejemplo

Una persona lee manga con TachiyomiSY y quiere probar ShinKu porque leyó que sus respaldos son compatibles. Primero no borra nada: guarda una copia pequeña de su biblioteca, anota que viene de la estable 1.13.2 de SY, y comprueba en la página de ShinKu que la versión que va a instalar es la estable 2.8.16 del 31 de diciembre de 2026 y no la preview abierta el mismo día. Restaura la copia pequeña en ShinKu, comprueba que las categorías y el progreso llegaron, y solo entonces mueve el resto. De paso descubre que la dirección del viejo Tachiyomi ya no existe y que la que traía apuntada para Komikku tampoco: la vigente resolvió con otro propietario. La lección de su casa: el parentesco no restaura nada por sí solo; la copia probada en pequeño, sí.

### Lo que aún no sé / preguntas

- ¿Cómo se comportan ShinKu 2.8.16, Komikku v1.14.3 y los demás parientes en teléfonos y Android reales? No se compiló ni se instaló nada en esta tarea; queda como prueba acotada pendiente para quien tenga un equipo identificado.
- ¿Qué suelo de Android declara exactamente la release estable de ShinKu que se instale en cada caso? El README consultado al corte no publica la cifra, a diferencia del tronco y de la rama SY/Komikku.
- ¿ShinKu conserva su propio lector del respaldo antiguo tras la retirada anunciada por Mihon para versiones posteriores a la v0.21.3, o quedará atrás al seguir al tronco? Su manual declara compatibilidad plena al corte; ninguna fuente consultada dirime la tensión sin una restauración presenciada.
- ¿Por qué no resuelven las tres direcciones en 404 (origen Tachiyomi, variante citada para Komikku y crédito antiguo a Neko)? La consulta prueba que no resolvían el 31 de diciembre de 2026, no la causa.
- ¿Qué parte de la actividad de un solo día en los renombrados pequeños de Komikku (entregas el propio 31 de diciembre) se sostendrá durante 2027?

**Siguiente verificación:** reabrir las fichas antes de cualquier recomendación nueva; hacer, si se desea afirmar funcionamiento, una prueba pequeña y reversible en dispositivo identificado con el registro mínimo de la variante privada (fecha, dirección, release, canal, modelo, Android, tarea, permisos, resultado literal, repetición y dato fuera de la prueba).

### Verificado así

- **Identidad y base de trabajo:** `git log --oneline -3`, `git status --short` y `git rev-parse HEAD` devolvieron HEAD `27402f07a2248ddd66ae1230952a1d0250d97aab`; `git ls-remote github HEAD` y `git ls-remote gitlab HEAD` devolvieron ese mismo hash en ambos remotos. `ls publicaciones/24-*` confirmó que no existía pieza 24 previa.
- **Lecturas completas:** `00-MOLDE-MEJORADO.md`, la Publicación 17 en lo relativo a ShinKu (ficha breve: ★64, 2.8.12 del 21-dic — ampliada, no reproducida), la Publicación 22 en su tronco Mihon y su rama SY/Komikku, la Publicación 23 en sus tres variantes como modelo de forma y de auditoría de forks, y la regla Feynman universal del 2026-12-31.
- **Barrido en vivo:** el primer intento por la API pública de GitHub devolvió 403 por límite de cuotas para la dirección de salida en todos los repositorios consultados, así que los datos se cerraron con fuentes equivalentes y el límite quedó declarado en la pieza: páginas públicas de cada repositorio (distintivo de bifurcación visible, contador de estrellas en el código de la página, estado de archivo público), flujos atom de releases y de confirmaciones de ShinKu, TachiyomiSY, TachiyomiSYPreview, Komikku, komikku-preview, Mihon, mihon-preview y de cada renombrado fichado, lectura cruda de README y LICENSE de ShinKu, Mihon, TachiyomiSY, Komikku, TachiyomiAZ y los renombrados con ficha, y comprobación HTTP de las direcciones citadas (200 en los repositorios fichados; 404 en `tachiyomiorg/tachiyomi`, `KomikkuApp/komikku` y `nekomanga/Neko`).
- **Evidencia de parentesco:** distintivo de bifurcación visible en las páginas de TachiyomiSY (desde `az4521/TachiyomiAZ`) y de TachiyomiAZ (desde `NerdNumber9/TachiyomiEH`); declaraciones literales de base en las portadas de ShinKu (base SY sobre Mihon, el antiguo Tachiyomi), Komikku (basado en TachiyomiSY y Mihon/Tachiyomi), MihonSY (basado en TachiyomiSY, en chino), komi-kun (vendoring personal de Komikku) e Yomihon (toma las funciones de Mihon); páginas de bifurcaciones con 6 copias en ShinKu, 274 en TachiyomiSY y 397 en Komikku en las cabeceras consultadas, de las que solo se ficharon las entregas distinguibles.
- **Conteos:** mapa de la guía con 12 entradas exactas (contadas antes de cerrar, la última combinada como en las piezas 22 y 23); FAQ con 10 preguntas; 20 fichas con ★ en línea única con URL, versión fechada (AAAA-MM-DD) y licencia en la misma línea en la variante pública.

### Ciclo de aprendizaje aplicado

1. **Leer:** molde, piezas 17, 22 y 23, y regla Feynman, completos antes de escribir.
2. **Anotar:** registro fechado de cada proyecto con dirección, estado, versión, licencia y evidencia de parentesco, separando grafo, declaración e inferencia antes de redactar el diagrama.
3. **Reinterpretar:** la cadena de forks como una casa con inquilinos que cambian de licencia, de canal y de rótulo al mudarse; la ruta muerta como un hecho de calendario, no como un insulto al origen.
4. **Analizar:** contradicciones detectadas —la dirección del origen no resuelve aunque los créditos de ShinKu la enlacen; la dirección citada para Komikku tampoco resuelve frente a la vigente en minúsculas; el manual de ShinKu declara compatibilidad plena del respaldo antiguo que el tronco anunció retirar— y tratadas como hallazgos, no como detalles a disimular.
5. **Verificar:** cada cifra procede de la consulta del 31-dic-2026 (página pública, atom o crudo), con el límite de la API declarado donde cortó la vía habitual.
6. **Universalizar:** ver la regla de abajo, con condiciones y límites.
7. **Explicar con Feynman:** plantilla completa al frente de este informe.
8. **Archivar:** un solo commit local con los cuatro ficheros de esta pieza, sin push, según la orden.

### Regla universal aprendida

**«Una dirección que no abre se declara con fecha, no se copia por fe.»** Condiciones: vale en cualquier inventario de proyectos, paquetes o fuentes; exige comprobar cada ruta el mismo día en que se cita y registrar el resultado (resuelve, redirige, archivado o 404) junto a la ficha que depende de ella. Deja de valer cuando exista una evidencia directa de la causa del cierre aportada por el propio proyecto, caso en el cual se declara el hueco y se reescribe la ficha con fecha.

## Qué se expandió respecto a las piezas 17 y 22 (sin duplicar)

- **Respecto a la 17** (ficha breve de ShinKu junto a AniZen y Project Nox): la Publicación 24 no reproduce su texto. Añade la cadena completa de ascendencia (Tachiyomi en 404 → Mihon → TachiyomiAZ → TachiyomiSY → ShinKu), la lectura de las notas de la estable 2.8.16 y de la preview 2.8.17-preview.1 del propio día del corte con su cadencia de fin de diciembre enumerada, las dos copias en grafo de ShinKu con actividad distinguible, la ausencia de suelo de Android publicado en su README consultado, la tensión entre su frase de migración `.tachibk` y el aviso de retirada del tronco, la lectura de privacidad de sus funciones conectadas y el veredicto condicionado en cuatro condiciones con comparación documental frente a Komikku, TachiyomiSY y Mihon. AniZen y Project Nox no se reevalúan.
- **Respecto a la 22** (genealogía general de lectores): no se recopia su mapa de familias ni sus fichas de tronco, J2K, Kotatsu o novelas. Se toma de ella el antecedente ya verificado —Mihon como tronco sucesor, TachiyomiSY bifurcado desde TachiyomiAZ, Komikku declarado sobre SY y Mihon— y se reverifica en vivo para la rama de ShinKu, añadiendo lo que la 22 no cubría: las rutas muertas del origen y de la variante citada de Komikku con su 404 fechado, la excepción de licencia iOS de TachiyomiAZ, los renombrados de SY (Chai, discord-RPC, Faxyomi) y de Komikku (Hyoukan, Garasu, komi-kun, Yomira, Nessu) con entregas de diciembre, el pulso de fin de año de MihonSY e Yomihon, y el anuncio de retirada de formatos del tronco aplicado a la migración hacia ShinKu.
- **Modelo Hikaru (vía pieza 23):** se adopta su gesto de presentación —declarar base, licencia y créditos en la cabecera de cada ficha— sin copiar su contenido: el diagrama, las fichas y los textos de esta pieza son de redacción propia a partir de las fuentes citadas, y la flecha Tachiyomi→Mihon se etiqueta como sucesión documentada en portadas porque su origen ya no resuelve en el grafo.

## Tabla de auditoría por proyecto (corte 31-dic-2026)

| Nombre citado | Ruta verificada / resultado | Estado | Versión con fecha | Licencia | Parentesco y su evidencia |
|---|---|---|---|---|---|
| ShinKu | `Harrys-HQ/ShinKu` — 200 | Activo, sin archivar; push 2026-12-31 | Estable 2.8.16 y pre-release 2.8.17-preview.1 (2026-12-31) | Apache-2.0 | Declarado en README sobre base SY y Mihon (antiguo Tachiyomi); sin distintivo de grafo visible en página — declaración, no grafo |
| Fork Alex17273747576777 | `Alex17273747576777/ShinKu` — 200 | Activo en grafo; push 2026-12-09 | Sin releases; commit «Release ShinKu 2.8.8» (2026-12-09) | Apache-2.0 | Fork en grafo: distintivo desde ShinKu |
| Fork wyyqdg | `wyyqdg/ShinKu` — 200 | Activo en grafo; push 2026-12-29 | «ShinKu 2.8.15» edición en chino (2026-12-29) | Apache-2.0 | Fork en grafo: distintivo desde ShinKu; línea de localización propia |
| Tachiyomi (original) | `tachiyomiorg/tachiyomi` — **404** | Ruta muerta al corte; organización `tachiyomiorg` — 200 sin ese repo en página | No verificable en esa ruta | No verificable en esa ruta | Sucesión documentada en portadas (Mihon, el antiguo Tachiyomi); sin grafo comprobable hoy |
| Ruta KomikkuApp | `KomikkuApp/komikku` — **404** | Ruta muerta al corte | — | — | Sin redirección visible a la vigente `komikku-app/komikku` |
| Mihon | `mihonapp/mihon` — 200 | Activo, sin archivar; push 2026-12-31 | v0.21.3 (2026-10-25) | Apache-2.0 | Tronco sucesor; ShinKu y Komikku lo acreditan. Anuncio oficial: fin de `.tachibk` tras v0.21.3 y de extensiones antiguas en la siguiente |
| Mihon Preview | `mihonapp/mihon-preview` — 200 | Activo; push 2026-12-25 | Nightly r8344 y TachiyomiX 1.7 build 2 (2026-12-23) | Apache-2.0 | Canal de desarrollo enlazado desde la portada de Mihon |
| TachiyomiAZ | `az4521/TachiyomiAZ` — 200 | Activo, sin archivar; push 2026-12-31 | «THE sheetrock UPDATE» (2026-12-19) | Apache-2.0 con excepción iOS GPL-3.0 declarada en su LICENSE | Fork en grafo de `NerdNumber9/TachiyomiEH`; padre en grafo de TachiyomiSY |
| TachiyomiSY | `jobobby04/TachiyomiSY` — 200 | Activo, sin archivar; push 2026-12-19 | Estable 1.13.2 (2026-07-13); preview-209 (2026-11-13) | Apache-2.0 | Fork en grafo: distintivo desde TachiyomiAZ + declaración en portada |
| TachiyomiSY Preview | `jobobby04/TachiyomiSYPreview` — 200 | Activo; push 2026-10-23 | Dev Build 616 (2026-11-13) | Sin ficha de licencia separada consultada; canal del proyecto SY | Repositorio de compilaciones enlazado desde la portada de SY |
| Komikku | `komikku-app/komikku` — 200 | Activo, sin archivar; push 2026-12-28 | v1.14.3 (2026-12-28) | Apache-2.0 | Declarado en README sobre TachiyomiSY y Mihon/Tachiyomi; sin distintivo de grafo visible — declaración |
| Komikku Preview | `komikku-app/komikku-preview` — 200 | Activo; push 2026-12-28 | Preview r10894 (2026-12-28) | Apache-2.0 (proyecto principal) | Canal preview enlazado desde la portada de Komikku |
| Hyoukan | `PineappleTwilight/hyoukan` — 200 | Activo, sin archivar; push 2026-12-31 | v2.1.3 (2026-12-24) | Apache-2.0 | Fork en grafo de Komikku; antes Houri (declarado en portada) |
| Garasu | `avikshith2609/Garasu` — 200 | Activo, sin archivar; push 2026-12-31 | r192 (2026-12-31) | Apache-2.0 | Fork en grafo de Komikku; rama propia `garasu` |
| komi-kun | `komi-kun/komi-kun` — 200 | Activo, sin archivar; push 2026-12-31 | Nightly r10739 (2026-12-31) | Distribución GPL-3.0-or-later; heredados Apache-2.0 según su LICENSE | Fork en grafo de Komikku; vendoring personal declarado en portada |
| Yomira | `MathisVerstrepen/Yomira` — 200 | Activo, sin archivar; push 2026-12-31 | v0.6.0 (2026-12-31) | Apache-2.0 | Fork en grafo de Komikku; cliente para Suwayomi adaptado de Komikku (declarado) |
| Nessu | `churchesyt/Nessu` — 200 | Activo, sin archivar; push 2026-12-31 | r10962 (2026-12-31) | Apache-2.0 | Fork en grafo de Komikku |
| Chai | `Smol-Ame/Chai` — 200 | Activo en grafo; push 2026-12-03 | Sin releases visibles | Apache-2.0 | Fork en grafo de TachiyomiSY + «based off TachiyomiSY» en portada |
| Discord-RPC | `jeryjs/TachiyomiSY-with-discord-RPC` — 200 | Activo en grafo; push 2026-12-27 | Dev Build 47 (2026-11-15) | Apache-2.0 | Fork en grafo de TachiyomiSY |
| Faxyomi | `Fiaxpico/Faxyomi` — 200 | Sin actividad distinguible desde 2026-08-29 | Version 9 (2026-08-29) | Apache-2.0 | Fork en grafo de TachiyomiSY; motivo personal declarado en su descripción |
| MihonSY | `ruzhe85/MihonSY` — 200 | Activo, sin archivar; push 2026-12-31 | 1.5.0 (2026-12-31) | Apache-2.0 | Declarado en README (chino) sobre TachiyomiSY; sin distintivo de grafo visible |
| Yomihon | `yomihon/yomihon` — 200 | Activo, sin archivar; push 2026-12-21 | v0.5.0 (2026-12-26) | Apache-2.0 | Declarado sobre Mihon en portada («takes the features of Mihon») |
| Neko (vigente) | `nekomangaorg/Neko` — 200 | Activo (ficha completa en pieza 22) | 3.9.1 (2026-12-31, atom) | Apache-2.0 | Crédito antiguo en ShinKu apunta a `nekomanga/Neko` — **404**; sin redirección afirmada entre propietarios |
| Rama J2K detenida | `cuong-tran/tachiyomiJ2K` — 200 | No archivado pero detenido; último commit 2024-08-15 | Sin releases visibles | Apache-2.0 (pieza 22) | Antecedente J2K citado por SY/Komikku; caso de «no archivado ≠ mantenido» |
| Shinyomi | `achmadss/Shinyomi` — 200 | Detenido distinguible; último commit 2025-07-19 | 1.0.0 (2025-05-27) | Apache-2.0 | Fork en grafo de TachiyomiSY; sin ficha completa por antigüedad del pulso |

**Forks verificados con nombre propio:** en ShinKu, `Alex17273747576777/ShinKu` y `wyyqdg/ShinKu` (grafo, directos); en TachiyomiSY, `Smol-Ame/Chai`, `jeryjs/TachiyomiSY-with-discord-RPC` y `Fiaxpico/Faxyomi` (grafo, directos) con `achmadss/Shinyomi` detenido sin ficha; en Komikku, `PineappleTwilight/hyoukan`, `avikshith2609/Garasu`, `komi-kun/komi-kun`, `MathisVerstrepen/Yomira` y `churchesyt/Nessu` (grafo, directos), más los primos declarados `ruzhe85/MihonSY` (sobre SY) e `yomihon/yomihon` (sobre Mihon). **No localizados como proyectos con mantenimiento distinguible:** el resto de las 6 bifurcaciones de ShinKu en cabecera (4 sin actividad distinguible en lo consultado), los cientos de forks de TachiyomiSY (274 en cabecera) y de Komikku (397 en cabecera) más allá de la primera página fichada, y cualquier heredero de las rutas en 404. Los tres únicos 404 de rutas citadas en la comprobación final son las direcciones muertas declaradas.

## Conteos y salidas literales del validador

```
$ wc -m publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura.md publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura-PRIVADA.md publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura-META.md
79758 publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura.md
83810 publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura-PRIVADA.md
47290 publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura-META.md

$ python3 validar_publicacion.py publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura.md archivo --minimo 50000 --maximo 84000
24-shinku-tachiyomisy-komikku-cadena-lectura.md: 79758 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 validar_publicacion.py publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura-PRIVADA.md archivo --minimo 50000 --maximo 84000
24-shinku-tachiyomisy-komikku-cadena-lectura-PRIVADA.md: 83810 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 validar_publicacion.py publicaciones/24-shinku-tachiyomisy-komikku-cadena-lectura-META.md archivo --minimo 0 --maximo 48000
24-shinku-tachiyomisy-komikku-cadena-lectura-META.md: 47290 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
```

Mapa: 12 entradas contadas antes de cerrar (En una página; ShinKu hoy; cadena de lectura; antecedentes; novedades; reconocimiento; cómo elegir; tutorial; lo que se probó; veredicto; huecos; actualización+FAQ+enlaces combinados). FAQ: 10 preguntas. Cada ficha ★N lleva en su misma línea URL, versión con fecha AAAA-MM-DD y licencia. Enlaces del cuerpo y de la sección coinciden en la pública (comprobación C11 del validador en verde); en META no hay URLs ni glifo ★, y se validó además contra C22 por contener «Compartir sin enlaces».

Derivación de variantes, declarada: la PRIVADA es la pública ya validada más el «Cuaderno privado de lectura» y la línea de edición privada (83.810, dentro de rango). La META se derivó por programa desde la pública validada: URLs sustituidas por propietario y nombre, ★ sustituido por «estrellas visibles», sección Enlaces sustituida por «Compartir sin enlaces» con recorte declarado en su párrafo de adaptación, y párrafos abreviados por frases conservando fichas completas con fecha y licencia; iterada hasta quedar bajo el tope seguro de 48.000 (47.290). La pública se recortó por párrafos antes de derivar (93.380 iniciales → VERDE en 79.758) para que la privada cupiera en el máximo de la casa sin perder fichas.

## Barrido de erratas

Barrido propio sobre las tres variantes antes del commit: búsqueda de variantes de nombre (solo aparecen las grafías correctas ShinKu, TachiyomiSY, Komikku, Tachiyomi, Mihon, AniZen y Project Nox, además de propietarios correctos como `komikku-app` y `mihonapp`); búsqueda de palabras duplicadas consecutivas (0 hallazgos); y formas sospechosas detectadas en redacción y corregidas sobre la pública antes de derivar: «hundreds» → «cientos» en Huecos, y retirado un glifo ★ suelto en un párrafo de detenidos que habría roto la regla de fichas. En la META se corrigió además un doble espacio tras «notas de la casa:» introducido por la transformación. Sin superlativos prohibidos ni promesas de vigilancia (C9/C10 en verde en las tres).

## Huecos declarados (resumen)

Sin builds ni pruebas en dispositivo; límite de la API de GitHub (403) en el primer barrido, cerrado con páginas públicas, atom y crudo; suelo de Android de ShinKu no localizado en el README consultado; causa de los tres 404 sin cerrar (solo probado que no resolvían el día del corte); resto de forks en grafo contados sin ficha individual; privacidad efectiva de las funciones conectadas de ShinKu sin medir; compatibilidad cruzada de respaldos y extensiones sin probar, incluida la tensión entre la frase de migración de ShinKu y la retirada anunciada por Mihon. La pieza pública los declara en su sección de Huecos con la misma lista.

## Propuesta de siguientes bloques

1. **Bloque de seguimiento de la rama (cuando cambie un hecho fechado):** la final 2.8.17 de ShinKu tras su preview de fin de año, una nueva estable de TachiyomiSY tras la de julio de 2026, o la versión de Mihon que retire el respaldo antiguo; cada uno merece nota fechada en su pieza o anexo, no reescritura silenciosa.
2. **Bloque de primos declarados recientes:** si MihonSY o Yomihon consolidan comunidad y cadencia fuera de diciembre, su ficha breve de esta pieza puede crecer a sección propia dentro de una revisión de la familia SY, sin duplicar la genealogía de la 22.
3. **Bloque de renombrados de Komikku:** Hyoukan es el único con contador y nombre propios distinguibles hoy; los demás se reevalúan solo si sostienen publicación durante 2027 o declaran canal estable, en vez de perseguir entregas de un solo día.
4. **Bloque de rutas:** repetir la comprobación HTTP de las tres direcciones en 404 en el próximo barrido general y registrar el resultado con fecha, sea cual sea.

## Entrega

Un commit local con los cuatro ficheros de esta pieza (pública, privada, META e informe), sin push. Piezas 01–23 intactas: `git show --name-only` y `git diff --check` se comprueban antes de reportar, junto con la reejecución literal de `wc -m` y del validador por las tres variantes ya transcritas arriba. Estado de la pieza: **VERDE** en las tres variantes al corte del 31 de diciembre de 2026.

**Pregunta siguiente ya formulada:** ¿declarará ShinKu en la nota de su final 2.8.17 si conserva el lector del respaldo antiguo tras la retirada anunciada por Mihon, o se descubrirá solo al intentar restaurar un `.tachibk`? Hasta que conste en una nota oficial o en una restauración presenciada, esa compatibilidad se trata como pregunta abierta, no como supuesto.
