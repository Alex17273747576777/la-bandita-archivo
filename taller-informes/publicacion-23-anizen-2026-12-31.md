# Informe de publicación 23 · AniZen: cliente de video, cadena de forks y tronco Mihon

**Fecha:** 31 de diciembre de 2026 (fecha local de ejecución, AST; la hora UTC ya había entrado en el 1 de enero de 2027)
**Repositorio:** `la-bandita-archivo` · rama `main` · base `ff405c9b6cefeeab21680b8066beac903052b901`
**Lector previsto:** quien ya leyó la ficha breve de AniZen en la Publicación 17 y quiere decidir con la genealogía completa delante, sin confundir un fork en grafo con una derivación declarada ni una portada con una prueba.
**Prueba única:** la pieza ayuda a decidir mejor —qué cliente de video probar, con qué canal y qué límites— y evita la pérdida más frecuente del ecosistema: instalar una copia homónima, archivar en secreto un padre muerto o migrar un respaldo entre eslabones sin comprobar el formato.

## Feynman · plantilla completa

### En palabras simples

Piensa en una familia de aplicaciones emparentadas. En la raíz hay un lector de páginas de manga llamado Mihon. Un hijo suyo, Aniyomi, le añadió una sala de video al lado de la sala de lectura, y en septiembre de 2026 ese hijo se jubiló y dejó su casa en modo archivo. De su casa salieron varios inquilinos: unos se quedaron solo con la sala de video (Animiru, Anikku), otro conservó las dos salas (Animetail), otro añadió una tercera para novelas (Tadami), y uno más nuevo, AniZen, rehecho por una sola persona sobre los cimientos de Aniyomi y de Anikku, se quedó también solo con el video pero con un reproductor muy adornado. De AniZen salió además una copia que cambió de nombre y se llama Hikaru. Elegir bien no es elegir «el nombre más famoso», sino saber en qué sala vives, quién mantiene tu piso, qué licencia lo cubre y si tu copia de llaves —tu respaldo— abre la puerta del piso nuevo.

### Ejemplo

Una persona quiere ver en el teléfono unos episodios que tiene en archivos propios. Lee que su aplicación favorita de las listas viejas, Aniyomi, está archivada desde septiembre de 2026, así que no la instala. Mira la cadena: AniZen es hijo declarado de Aniyomi y Anikku, publica cada semana y su paquete convive con Anikku; Hikaru es casi el mismo piso con otro rótulo. Descarga la versión estable de AniZen desde su página oficial, anota `v1.2.1 (2026-12-26)` y prueba con un solo archivo pequeño antes de mover su biblioteca. Si luego quiere leer manga a la vez que ve video, la misma tabla le señala a Animetail o Tadami sin que tenga que adivinarlo por las capturas. La lección de su casa: el nombre de la puerta no dice quién es el casero; la ficha con fecha, sí.

### Lo que aún no sé / preguntas

- ¿Cómo se comportan AniZen v1.2.1, Hikaru v0.6.001 y los demás parientes en teléfonos y Android reales? No se compiló ni se instaló nada en esta tarea; queda como prueba acotada pendiente para quien tenga un equipo identificado.
- ¿Hikaru declarará algún día su vínculo con AniZen, o el proyecto lo desmentirá? Hoy su portada declara base en Aniyomi y Anikku; la flecha AniZen→Hikaru queda marcada como inferencia documentada (fork previo de SA-San49, rama de renombrado, 93/107 líneas de README comunes).
- ¿Qué es exactamente la dirección `mihon/mihon`? Resuelve a un repositorio AGPL-3.0 sin releases ni README y sin push desde el 2025-04-01; su propósito no consta en los archivos consultados. No se le atribuye relación con el tronco.
- ¿Cuál es el contador de estrellas de `N3trune/Ngen`, fork de AniZen con release del 2026-12-30? El límite de la API de GitHub (60 consultas/hora por IP compartida) se agotó en mitad del barrido; el dato quedó declarado como hueco en vez de inventarse.
- ¿Cuándo retirarán los forks de video la compatibilidad con el respaldo `.tachibk` y las extensiones antiguas, tras el anuncio oficial de Mihon en su v0.21.3? Ninguna fecha consta para ellos al corte; es la siguiente verificación a hacer en cada release nueva.

**Siguiente verificación:** reabrir las fichas antes de cualquier recomendación nueva; hacer, si se desea afirmar funcionamiento, una prueba pequeña y reversible en dispositivo identificado con el registro mínimo de la variante privada (fecha, dirección, release, canal, modelo, Android, tarea, permisos, resultado literal, repetición y dato fuera de la prueba).

### Verificado así

- **Identidad y base de trabajo:** `git log --oneline -3`, `git status --short` y `git rev-parse HEAD` devolvieron HEAD `ff405c9b6cefeeab21680b8066beac903052b901`; `git ls-remote github HEAD main` y `git ls-remote gitlab HEAD main` devolvieron ese mismo hash en `HEAD` y en `refs/heads/main` en ambos remotos. `ls publicaciones/23-*` confirmó que no existía pieza 23 previa.
- **Lecturas completas:** `00-MOLDE-MEJORADO.md` (145 líneas), la Publicación 17 completa en su variante pública y la estructura de sus tres variantes (ficha AniZen de la 17: ★215, v1.2.1 del 26-dic, Apache-2.0 — no reproducida como texto, ampliada), la Publicación 22 en su rama Aniyomi/parientes (padre archivado, Animiru/Anikku GPL-3.0, Animetail híbrido), la regla Feynman universal del 2026-12-31 y el repositorio modelo `SA-San49/Hikaru` leído en vivo (README completo: declaración de base Aniyomi+Anikku, créditos, licencia y estructura de portada adoptada como modelo de presentación, sin copiar contenido).
- **Barrido en vivo por API de GitHub** (antes del límite de consultas): identidad, estrellas, `fork`/`parent`/`source`, `archived`, `pushed_at`, rama por defecto y licencia de AniZen, Mihon (`mihonapp`), AniYomi, Animiru, Animetail, Anikku, Hikaru, ShinKu, TachiyomiSY, Komikku y Tadami; releases y tags recientes de los mismos; endpoint de forks de AniZen (19), Hikaru (2), Aniyomi (100 en primera página), Animiru (47), Anikku (85) y Animetail (44); búsqueda por nombre «AniZen» (37 resultados, homónimos descartados por ausencia de vínculo).
- **Fuentes complementarias tras el límite de la API** (reset a ~58 minutos): flujos atom de releases de AniZen Preview (r5135, 2026-12-31), Ngen (v1.1.11, 2026-12-30), Mihon Preview (r8344 y TachiyomiX 1.7-2, 2026-12-23) y de previews de Animiru/Anikku/Animetail/TachiyomiSY; lectura cruda de README, LICENSE y `app/build.gradle.kts` (`minSdk = 26`, `targetSdk = 36` en AniZen y Hikaru); comparación normalizada de README AniZen/Hikaru (93 líneas comunes sobre 107); página oficial `aniyomi.org/forks` (solo Animiru y Animetail respaldados al corte); notas oficiales completas de AniZen v1.2.1 y de Mihon v0.21.3/v0.21.2/v0.21.0. Las 41 direcciones citadas en fichas y enlaces devolvieron HTTP 200 en comprobación directa.
- **Conteos:** mapa de la guía con 12 entradas exactas (contadas antes de cerrar, entradas 1–12 con la última combinada como en la pieza 22); FAQ con 10 preguntas; fichas con ★ en línea única con URL, versión fechada (AAAA-MM-DD) y licencia en la misma línea.

### Ciclo de aprendizaje aplicado

1. **Leer:** molde, piezas 17 y 22, regla Feynman y el README modelo de Hikaru en vivo, completos antes de escribir.
2. **Anotar:** registro fechado de cada proyecto con URL, estado, versión, licencia y evidencia de parentesco, separando grafo, declaración e inferencia antes de redactar el diagrama.
3. **Reinterpretar:** la cadena de forks como una casa con inquilinos que cambian de licencia y de alcance al mudarse; el archivo del padre como un hecho de calendario, no como un insulto.
4. **Analizar:** contradicciones detectadas —la dirección `mihon/mihon` citada en la orden no es el tronco `mihonapp/mihon`; AniZen declara ascendencia sin ser fork en grafo; Hikaru no declara a AniZen— y tratadas como hallazgos, no como detalles a disimular.
5. **Verificar:** cada cifra procede de la consulta del 31-dic-2026 (API, atom, crudo o página oficial), con el límite de la API declarado donde cortó la obtención de un dato.
6. **Universalizar:** ver la regla de abajo, con condiciones y límites.
7. **Explicar con Feynman:** plantilla completa al frente de este informe.
8. **Archivar:** un solo commit local con los cuatro ficheros de esta pieza, sin push, según la orden.

### Regla universal aprendida

**«Un parentesco sin etiqueta de evidencia es un rumor con buena ortografía.»** Condiciones: vale en cualquier árbol de forks, paquetes o copias con nombre parecido; exige separar siempre tres clases de flecha —campo parent en el grafo, declaración literal en la fuente, inferencia del auditor— y marcar la tercera como tal en el texto, no en una nota al pie que nadie lee. Deja de valer cuando exista una cuarta clase de evidencia directa (por ejemplo, una declaración del propio proyecto que la guía no haya podido abrir al corte), caso en el cual se declara el hueco y se reescribe la flecha con fecha.

## Qué se expandió respecto a las piezas 17 y 22 (sin duplicar)

- **Respecto a la 17** (ficha breve de AniZen junto a ShinKu y Project Nox): la Publicación 23 no reproduce su texto. Añade el canal preview separado (`salmanbappi/anizen-preview`, r5135 del 2026-12-31) y el repositorio de extensiones propio con su ausencia de LICENSE declarada; la lectura de las notas de la v1.2.1 con cadencia de diciembre enumerada; el suelo `minSdk = 26` desde la configuración de compilación; los 19 forks en grafo contados y agrupados; la ascendencia declarada Aniyomi+Anikku con el matiz `fork: false`; y el veredicto condicionado en cuatro condiciones con comparación documental AniZen/Hikaru y AniZen/Animiru-Anikku-Animetail. ShinKu se actualiza solo en su línea: de la 2.8.12 de la 17 a la estable 2.8.16 y la pre-release 2.8.17-preview.1, ambas del 2026-12-31. Project Nox no se reevalúa.
- **Respecto a la 22** (genealogía general de lectores): no se recopia su mapa de familias ni sus fichas de tronco, J2K, Kotatsu o novelas. Se toma de ella únicamente el antecedente ya verificado —Aniyomi archivado en v0.18.2.1 del 2026-09-14, Animiru y Anikku bajo GPL-3.0, Animetail híbrido bajo Apache-2.0— y se reverifica en vivo para la rama de video, añadiendo lo que la 22 no cubría: AniZen completo, Hikaru y su fork previo, Tadami como cierre de forks directos, la discrepancia `mihon/mihon` frente a `mihonapp/mihon`, el anuncio de retirada de formatos de Mihon v0.21.3 y la página oficial de forks respaldados con solo dos nombres al corte.
- **Modelo Hikaru:** se adopta su gesto de presentación —declarar base, licencia y créditos en la cabecera de cada ficha— y su estructura de créditos (Aniyomi, Anikku, Anime4K, mpvEx), sin copiar su contenido: el diagrama, las fichas y los textos de esta pieza son de redacción propia a partir de las fuentes citadas, y la similitud medida entre ambos README (93/107 líneas) se declara como evidencia de parentesco inferido, no se reproduce.

## Tabla de auditoría por proyecto (corte 31-dic-2026)

| Nombre citado | Ruta verificada / resultado | Estado | Versión con fecha | Licencia | Parentesco y su evidencia |
|---|---|---|---|---|---|
| AniZen | `salmanbappi/AniZen` — 200 | Activo, sin archivar; push 2026-12-31 | v1.2.1 (2026-12-26), estable | Apache-2.0 | Derivación declarada: README «on the foundation of Aniyomi and Anikku»; `fork: false`, sin parent — declaración, no grafo |
| AniZen Preview | `salmanbappi/anizen-preview` — 200 (atom) | Activo; push 2026-12-31 | r5135 (2026-12-31) | Sin LICENSE en raíz (404 en crudo) | Canal preview enlazado desde README principal; rama `preview` y `nightly` en el repo principal |
| Extensiones AniZen | `salmanbappi/extensions-repo` — 200 | Activo; push 2026-12-31 | Catálogo en `main`, sin release numerada | Sin LICENSE en raíz (404 en crudo) | Declarado en su README como distribución para AniZen y Aniyomi; firma automática declarada, no verificada |
| AniYomi | `aniyomiorg/aniyomi` — 200 | **Archivado**; push 2026-09-14 | v0.18.2.1 (2026-09-14) | Apache-2.0 | README: basado en Tachiyomi/Mihon — declaración |
| Animiru | `animiruorg/Animiru` — 200 | Activo; push 2026-12-28 | v0.20.1.2 (2026-11-18) | GPL-3.0 | Fork en grafo: parent `aniyomiorg/aniyomi` + README |
| Anikku | `komikku-app/anikku` — 200 | Activo; push 2026-12-31 | v0.2.1 (2026-12-28) | GPL-3.0 | Derivación declarada en README sobre Aniyomi; `fork: false` |
| Animetail | `Animetailapp/Animetail` — 200 | Activo; push 2026-12-31 | v0.20.4.0 (2026-08-05) | Apache-2.0 | Fork en grafo: parent `aniyomiorg/aniyomi` + «Official fork» |
| Tadami | `andarcanum/Tadami-Aniyomi-fork` — 200 | Activo; push 2026-12-27 | v0.73-Rewind (2026-12-27) | Apache-2.0 | Fork en grafo: parent `aniyomiorg/aniyomi` |
| Hikaru | `SA-San49/Hikaru` — 200 | Activo; push 2026-12-31 | v0.6.001 (2026-12-25) | Apache-2.0 | Declarado sobre Aniyomi+Anikku; vínculo con AniZen **inferido** (fork previo `SA-San49/AniZen`, rama `rebrand/hikaru`, 93/107 líneas de README comunes) |
| Fork SA-San49 | `SA-San49/AniZen` — 200 | Activo en grafo; push 2026-10-28 | Releases visibles de septiembre de 2026 | Apache-2.0 | Fork en grafo: parent `salmanbappi/AniZen` |
| Ngen | `N3trune/Ngen` — 200 | Fork en grafo; release 2026-12-30 | v1.1.11 (2026-12-30, atom) | Apache-2.0 en raíz | Fork en grafo de AniZen; README vacío y ★ no obtenido (límite API) — **hueco declarado, sin ficha completa** |
| Mihon (tronco) | `mihonapp/mihon` — 200 | Activo; push 2026-12-31 | v0.21.3 (2026-10-25) | Apache-2.0 | Tronco; Aniyomi declara basarse en él. Futuro anunciado en nota v0.21.3: fin de `.tachibk` tras esa versión y de extensiones 1.4 en la siguiente |
| Mihon Preview | `mihonapp/mihon-preview` — 200 | Activo; push 2026-12-25 | r8344 (2026-12-23); TachiyomiX 1.7-2 pre-release (2026-12-23) | Apache-2.0 | Canal preview enlazado desde la portada de Mihon |
| `mihon/mihon` | `mihon/mihon` — 200, proyecto distinto | Sin actividad desde 2025-04-01 | Sin releases ni tags | AGPL-3.0 | **Sin parentesco acreditado con el tronco**; discrepancia con la cita de la orden declarada en ficha y huecos |
| TachiyomiSY | `jobobby04/TachiyomiSY` — 200 | Activo; push 2026-12-20 | 1.13.2 (2026-07-13) | Apache-2.0 | Fork en grafo de `az4521/TachiyomiAZ` (README); línea SY del tronco |
| Komikku | `komikku-app/komikku` — 200 | Activo; push 2026-12-28 | v1.14.3 (2026-12-28) | Apache-2.0 | Organización que aloja a Anikku; línea de lectura del tronco |
| ShinKu | `Harrys-HQ/ShinKu` — 200 | Activo; push 2026-12-31 | Estable 2.8.16 y pre-release 2.8.17-preview.1 (2026-12-31) | Apache-2.0 | README: fork del base SY/Mihon; solo lectura, no video |

**Forks verificados con nombre propio:** SA-San49/AniZen (grafo, directo de AniZen), Hikaru (inferido con evidencia citada), Ngen (grafo, sin ficha por hueco), y en la rama madre Animiru, Animetail y Tadami (grafo, directos de Aniyomi) más Anikku y AniZen (declarados). **No localizados como proyectos con mantenimiento distinguible:** el resto de los 19 forks en grafo de AniZen (copias esporádicas, contadas sin ficha), los homónimos «AniZen» de la búsqueda (37 resultados: tiendas, webs y clientes de escritorio sin vínculo), y cualquier heredero de la dirección `mihon/mihon` (sin releases). Ninguna ruta citada devolvió 404 en la comprobación final; los dos únicos 404 fueron los archivos LICENSE ausentes declarados en los repositorios satélite de AniZen.

## Conteos y salidas literales del validador

```
$ wc -m publicaciones/23-anizen-video-cadena-forks-mihon.md publicaciones/23-anizen-video-cadena-forks-mihon-PRIVADA.md publicaciones/23-anizen-video-cadena-forks-mihon-META.md
75924 publicaciones/23-anizen-video-cadena-forks-mihon.md
80085 publicaciones/23-anizen-video-cadena-forks-mihon-PRIVADA.md
45017 publicaciones/23-anizen-video-cadena-forks-mihon-META.md
201026 total

$ python3 validar_publicacion.py publicaciones/23-anizen-video-cadena-forks-mihon.md archivo --minimo 50000 --maximo 84000
23-anizen-video-cadena-forks-mihon.md: 75924 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 validar_publicacion.py publicaciones/23-anizen-video-cadena-forks-mihon-PRIVADA.md archivo --minimo 50000 --maximo 84000
23-anizen-video-cadena-forks-mihon-PRIVADA.md: 80085 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 validar_publicacion.py publicaciones/23-anizen-video-cadena-forks-mihon-META.md archivo --minimo 0 --maximo 48000
23-anizen-video-cadena-forks-mihon-META.md: 45017 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
```

Mapa: 12 entradas contadas antes de cerrar (En una página; AniZen hoy; cadena de video; antecedentes; novedades Mihon; reconocimiento; cómo elegir; tutorial; lo que se probó; veredicto; huecos; actualización+FAQ+enlaces combinados). FAQ: 10 preguntas. Cada ficha ★N lleva en su misma línea URL, versión con fecha AAAA-MM-DD y licencia. Enlaces del cuerpo y de la sección coinciden (41 direcciones, comprobadas HTTP 200; en META se sustituyen por propietario y nombre y se declara el recorte). La META se validó además contra C22 (sin tokens con forma de dominio) por contener la sección «Compartir sin enlaces»: VERDE.

Derivación de variantes, declarada: la PRIVADA es la pública ya validada más el «Cuaderno privado de lectura» (80.085, dentro de rango) y la línea de edición privada. La META se derivó por programa desde la pública validada: URLs sustituidas por propietario/nombre, ★ sustituido por «estrellas visibles», sección Enlaces sustituida por «Compartir sin enlaces», tabla de la cadena omitida por duplicar fichas, y párrafos de método, tutorial, veredicto, huecos, FAQ y apéndice condensados por frases con recorte declarado en su párrafo de adaptación; iterada en cuatro pasadas (62.498 → 56.943 → 56.164 → 49.160 → 45.017) hasta el tope seguro de 48.000.

## Barrido de erratas

Barrido propio sobre las tres variantes antes del commit: búsqueda de palabras duplicadas consecutivas (0 hallazgos en las tres), de variantes de nombre (AniZen/AniYomi/Aniyomi/Animiru/Animetail/Anikku/Mihon/ShinKu/TachiyomiSY/Komikku/Project Nox/Hikaru: solo aparecen `Animetailapp` y `mihonapp` como propietarios correctos, y la grafía «AniYomi» únicamente acotada como variante en circulación frente a la oficial «Aniyomi»), de comas sin espacio (1 hallazgo corregido: «releases,tags»), y de formas sospechosas detectadas en redacción y corregidas sobre la pública antes de derivar: «AiZen» → «AniZen», «conforme a describes» → «conforme a lo que describe», «quizas» → «quizás», «cabezaleras» → «cabecera», y un fragmento corrupto «Norменьбез hagiografía» → «Sin hagiografía». Ortografía de los condicionales «Si» revisada línea a línea sin cambios necesarios. Sin superlativos prohibidos ni promesas de vigilancia (C9/C10 del validador en verde en las tres).

## Huecos declarados (resumen)

Sin builds ni pruebas en dispositivo; identidad y propósito de `mihon/mihon` sin cerrar; contador de `N3trune/Ngen` no obtenido por límite de la API; sin LICENSE en los repositorios satélite de AniZen (preview y extensiones) y firma de paquetes declarada pero no verificada; resto de forks en grafo contados sin ficha individual; homónimos descartados por falta de vínculo, no por inspección exhaustiva; compatibilidad de respaldos y extensiones entre eslabones sin probar. La pieza pública los declara en su sección de Huecos con la misma lista.

## Entrega

Un commit local con los cuatro ficheros de esta pieza (pública, privada, META e informe), sin push. Piezas 01–22 intactas: `git show --name-only` y `git diff --check` se comprueban antes de reportar, junto con la reejecución literal de `wc -m` y del validador por las tres variantes ya transcritas arriba. Estado de la pieza: **VERDE** en las tres variantes al corte del 31 de diciembre de 2026.

**Pregunta siguiente ya formulada:** ¿qué versión de cada fork de video adoptará primero la retirada de formatos antiguos anunciada por Mihon, y lo declarará en su nota de release o se descubrirá al intentar restaurar un respaldo? Hasta que conste en una nota oficial, esa compatibilidad se trata como pregunta abierta, no como supuesto.
