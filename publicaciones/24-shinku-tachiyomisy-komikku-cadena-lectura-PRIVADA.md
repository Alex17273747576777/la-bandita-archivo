# Publicación 24 — ShinKu: lector de manga y cómic, su base TachiyomiSY y la rama Komikku

La Bandita · 31 de diciembre de 2026 · edición privada de trabajo

🗺️ Mapa de esta guía
├── ⚡ En una página
├── ShinKu hoy: ficha, versiones y mantenimiento
├── La cadena de lectura: del tronco Tachiyomi a ShinKu
├── Antecedentes y bifurcaciones vivas de TachiyomiSY y Komikku
├── Novedades de la rama: versiones estables, preview y futuro anunciado
├── Reconocimiento: legado de Tachiyomi, TachiyomiSY, Komikku y Mihon
├── Cómo elegir hoy: criterios, compatibilidad y riesgos
├── Tutorial de evaluación responsable en casa
├── 🧾 Lo que se probó
├── ⚖️ Veredicto
├── 🕳️ Huecos declarados
└── 🔁 Actualización y vigencia, ❓ Preguntas frecuentes y 🔗 Enlaces

## ⚡ En una página

ShinKu es hoy un lector Android centrado solo en manga, cómic e imagen, publicado por `Harrys-HQ/ShinKu` bajo licencia Apache-2.0. Su propio README se presenta como una bifurcación moderna y renovada de la base SY, a su vez construida sobre Mihon —antes Tachiyomi—, y anuncia funciones propias de descubrimiento, organización de biblioteca, traducción en la página y seguimiento sincronizado. En la Publicación 17 de esta casa ya aparecía como ficha breve junto a AniZen y Project Nox; en la Publicación 22 su nombre quedó delimitado como antecedente de la genealogía general de lectores. Esta pieza no repite ninguno de los dos textos: amplía solo a ShinKu y a sus parientes TachiyomiSY y Komikku, con la cadena completa de bifurcaciones vivas reverificada en vivo, las rutas muertas declaradas y un veredicto condicionado para decidir si conviene probarlo, preferir un pariente o esperar.

El corte documental es el **31 de diciembre de 2026**. Cada proyecto citado se reverificó ese día contra la página de su repositorio, sus releases públicas, sus flujos de publicación y su archivo de licencia, con lectura directa de los README cuando la ficha lo exigía. El método fue documental y estático: no se compilaron aplicaciones, no se instaló ningún APK y no se probó lectura, migración, traducción ni extensión alguna en un dispositivo. Todo lo que esta guía afirma sobre funcionamiento es, por tanto, lo que cada proyecto publica de sí mismo, atribuido a su fuente y fechado; lo que no se pudo comprobar queda declarado como hueco al final, con nombre y fecha.

La idea central es sencilla: **ShinKu no nació en el aire, y tampoco está solo en su calle**. Detrás hay una cadena con nombre y fecha —Tachiyomi como origen retirado, Mihon como tronco sucesor, TachiyomiAZ como eslabón del grafo que TachiyomiSY bifurcó, TachiyomiSY como base declarada de ShinKu y de Komikku, y una generación de forks que en diciembre de 2026 se dispersó en ramas con ritmo propio—. Saber en qué eslabón está cada proyecto ayuda a decidir mejor: qué licencia rige, qué versión estable y qué canal preview publica, si tu respaldo se restaura en el destino y quién mantiene cada capa. Evita, además, la pérdida más frecuente del ecosistema: seguir una dirección de memoria que hoy devuelve un error, instalar una copia con el mismo nombre visible pero otro origen, o migrar una biblioteca entera sobre la fe en el parentesco.

Lo que no encontrarás en esta publicación: enlaces a sitios de lectura, listas de extensiones activas para descargar contenido, instrucciones para acceder a material no autorizado ni promesas de que un repositorio seguirá vivo el año próximo. ShinKu, como cualquier lector, no convierte en legal ni en permanente el contenido al que apunte una extensión o un servidor externo. La licencia del programa y la autorización de cada obra son preguntas distintas, y esta guía te enseña a formularlas por separado antes de instalar nada. Su alcance es estrictamente manga, cómic e imagen: ni video ni novela ligera forman parte de la evaluación de ShinKu en esta pieza.

## ShinKu hoy: ficha, versiones y mantenimiento

### Qué es ShinKu y qué problema intenta resolver

ShinKu se presenta en su README como una bifurcación moderna y renovada de la base SY, a su vez construida sobre Mihon —antes Tachiyomi—, para una lectura de manga más envolvente e inteligente con descubrimiento apoyado en inteligencia artificial e interfaz modernizada. Su lista pública anuncia panel de descubrimiento renovado, navegación flotante translúcida, carrusel de continuidad en la biblioteca, búsqueda en lenguaje natural y recomendaciones con Google Gemini, traducción de zonas con reconocimiento óptico en beta y traducción por capítulos en segundo plano, sincronización bidireccional con seguidores externos, tarjeta de estadísticas, categorías automáticas, escáner de fuentes muertas y controles de velocidad de actualización. Como base retenida declara el menú de portada, las recomendaciones, los filtros avanzados, la edición y fusión de entradas, la lectura local y en línea configurable, varios seguidores y las copias locales o en nube. Es la intención publicada por el proyecto, no una medición nuestra de fluidez, precisión ni estabilidad en un teléfono concreto.

Su público natural es quien ya lee manga, cómic o imágenes en Android y quiere una interfaz rehecha sobre la base SY, con descubrimiento y traducción integrados, aceptando la cadencia de un proyecto pequeño que publica vistas previas y estables en días consecutivos. Quien busque el tronco sin adornos tiene su ficha en Mihon en esta misma pieza y en la Publicación 22; quien prefiera una cadencia estable frecuente encontrará en Komikku al pariente comparado más abajo; y quien quiera TachiyomiSY tal como su autor lo publica tiene también su ficha actualizada, porque ShinKu declara partir de esa base y no la sustituye en el archivo. Su manual declara la descarga desde releases, la posibilidad de seguirlo con Obtainium, la clave propia para la búsqueda inteligente y la restauración del respaldo `.tachibk` desde Mihon o SY: son declaraciones del proyecto que esta guía cita y somete a prueba documental, no garantías de dispositivo.

### Ficha documental al corte

**ShinKu** · https://github.com/Harrys-HQ/ShinKu · ★64 (GitHub, corte 31-dic-2026) · versión estable 2.8.16 (2026-12-31) y pre-release 2.8.17-preview.1 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «a modern, rebranded, and enhanced fork of TachiyomiSY/Mihon, designed for a immersive and intelligent manga-reading experience.» · notas de la casa: activo y sin archivar al corte; en la página consultada no apareció el distintivo de bifurcación en el grafo, y su parentesco con TachiyomiSY se sostiene en la declaración literal de su README y de su descripción, no en un campo parent verificable ese día por el límite de la API declarado en Huecos. Creado como repositorio con miles de confirmaciones en su historial visible durante el barrido. Enlace de releases: https://github.com/Harrys-HQ/ShinKu/releases y licencia: https://github.com/Harrys-HQ/ShinKu/blob/main/LICENSE.

La cadencia de fin de diciembre muestra las vistas previas 2.8.16-preview.3 a 2.8.16-preview.6 entre el 30 y el 31, la estable 2.8.16 y la pre-release 2.8.17-preview.1 el mismo día 31, con la advertencia propia de que el registro estable permanece en la 2.8.16 hasta la final siguiente. Esa frecuencia demuestra pulso de mantenimiento en el último tramo del año bajo revisión; no demuestra que cada versión sea la adecuada para cada teléfono ni que el ritmo se sostenga en 2027. Un proyecto que publica una estable y abre la serie siguiente el mismo día acumula el riesgo contrario: cambios grandes muy juntos y poca distancia entre «se publicó» y «se probó en diversidad de equipos». Por eso la ficha distingue siempre canal estable y canal preview, y esta guía sugiere empezar por el estable.

### Las notas de la versión estable reciente, sin adorno

La nota oficial de la 2.8.16, publicada el 31 de diciembre de 2026, se presenta como una entrega amplia de funciones nuevas para estrenar el año siguiente. En sus bloques anuncia correcciones en paneles divididos con detección opcional en el dispositivo y retirada automática a un método heurístico, mejoras del lector con ajustes por obra, presupuestos de memoria para ampliar imágenes y decodificación de tiras gigantes, marcadores de colores con filtros combinados, ordenación de categorías con deshacer, distribución de puntuaciones de seguimiento y historial de salud por fuente con exportación depurada, guardas de espacio antes de descargar con cola de capítulos fallidos, sincronización con retirada de claves sensibles y vista previa de diferencias, y sincronización cifrada opcional de extremo a extremo, además de presupuestos adaptativos, relaciones, widget y predicciones. La nota de la pre-release 2.8.17-preview.1, del mismo día, anuncia claves estables de rejilla para bibliotecas grandes, perfiles persistentes de reconocimiento y traducción por serie e idioma, y una bóveda de claves de inteligencia artificial con rotación ante límites de cuota. Cada frase procede de la nota del proyecto: la describimos porque orienta qué cambió cerca del corte, no porque la hayamos reproducido en un equipo, y conviene leerla entera en su página antes de actualizar una instalación que ya funciona.

Dos detalles prácticos interesan a quien decide con calma. Primero, las funciones de inteligencia artificial dependen de servicios y claves externas según el propio README —la clave de Google AI Studio para la búsqueda inteligente y los motores compatibles enumerados para la traducción—: activarlas introduce datos y peticiones en servicios ajenos, con su política y su coste, y merece una decisión separada de la lectura local. Segundo, quien instaló a mediados de diciembre ya tiene varias versiones de distancia a fin de mes. La recomendación de la casa sigue siendo aburrida y útil: instalar solo desde la página de releases del repositorio citado, anotar versión y fecha, y no encadenar actualizaciones sin leer la nota de cada una.

### Mantenimiento y compatibilidad declarados

El README declara una tabla de contribuyentes con un mantenedor principal y un colaborador de código cuyos trabajos se enlazan a tres solicitudes públicas concretas, y su historial visible acumula miles de confirmaciones heredadas y propias con actividad también el día del corte. Esa combinación dibuja un mantenimiento activo pero concentrado: ventaja en coherencia de diseño, riesgo en continuidad si las personas que lo sostienen se detienen. GitHub registraba 6 bifurcaciones en su grafo al corte de esta ficha, y la página de bifurcaciones consultada dejaba ver dos nombres propios con actividad distinguible, que se fichan en la cadena de lectura; el resto queda contado sin ficha por no distinguirse como proyectos con mantenimiento, con este límite declarado en Huecos.

En compatibilidad, la evidencia es desigual y no debe igualarse por parentesco. Mihon, TachiyomiSY y Komikku declaran en sus portadas el suelo de Android 8.0 o superior; el README de ShinKu consultado no publica esa cifra, así que esta guía no la hereda del tronco ni la atribuye al proyecto, y la deja como pregunta a responder en la página de la release exacta. Sobre extensiones, ShinKu hereda el modelo de la familia: la aplicación es el lector y la biblioteca, y el acceso externo depende de paquetes y de cada servicio destino, capas con responsables distintos. Que anuncie un escáner de fuentes muertas ayuda a diagnosticar orígenes caídos; no convierte en legítimo ni en permanente origen alguno. Esta guía no enumera extensiones ni recomienda orígenes de contenido en ninguna ficha.

## La cadena de lectura: del tronco Tachiyomi a ShinKu

### Cómo presentar una cadena de forks sin inventarla

El modelo que adoptamos para esta sección procede de la portada de Hikaru, el pariente de video presentado en la Publicación 23: declarar en pocas líneas de qué trabajo superior parte el proyecto, conservar la licencia con las atribuciones exigidas y cerrar con unos créditos que nombran a los antecesores. Ese gesto —declarar base, licencia y créditos en la cabecera de cada ficha— es el criterio que aplicamos a toda la cadena de lectura: un parentesco vale cuando hay campo parent en el grafo, declaración en el README o ambas cosas; cuando solo hay parecido de nombre, de captura o de lista de funciones, lo marcamos como inferencia y decimos qué evidencia falta. Con ese criterio, la cadena de lectura al 31 de diciembre de 2026 se dibuja así, de arriba abajo:

```
Tachiyomi (original; ruta tachiyomiorg/tachiyomi sin resolver al corte)
  │  sucesión documentada como "formerly Tachiyomi" en portadas posteriores
  ▼
Mihon (mihonapp/mihon, Apache-2.0) ──► TachiyomiAZ (fork en grafo de TachiyomiEH)
  │                                      │
  │                                      ▼ fork en grafo
  │                                  TachiyomiSY (jobobby04, Apache-2.0)
  │                                    ├──► MihonSY (declarado en README, Apache-2.0)
  │                                    ├──► Komikku (declarado en README, Apache-2.0)
  │                                    │      ├──► Hyoukan (fork en grafo, Apache-2.0)
  │                                    │      ├──► Garasu, komi-kun, Yomira, Nessu
  │                                    │      │     (forks en grafo, activos en dic-2026)
  │                                    │      └──► (resto de forks: contados, sin ficha)
  │                                    ├──► Chai y discord-RPC (forks en grafo de SY)
  │                                    └──► ShinKu (declarado en README, Apache-2.0)
  │                                           ├──► Alex17273747576777/ShinKu (fork en grafo)
  │                                           └──► wyyqdg/ShinKu (fork en grafo, edición en chino)
  └──► Yomihon (declarado sobre Mihon en README, Apache-2.0)
```

Las flechas continuas son hechos reproducibles en la fecha del corte: un campo parent visible en la página o una frase literal del README de cada proyecto. La sucesión entre Tachiyomi y Mihon no es un campo parent comprobable hoy, porque la dirección del original ya no resuelve: se sostiene en las portadas posteriores que nombran a Mihon como el antiguo Tachiyomi y en la genealogía de la Publicación 22, y así se etiqueta, sin convertir un recuerdo en una flecha de grafo. Las páginas de bifurcaciones de TachiyomiSY y de Komikku enumeraban cientos de copias en la primera página consultada, en su mayoría instantáneas sin actividad distinguible. Solo se fichan las que tienen release fechada, confirmación reciente o renombrado propio verificables; las demás se cuentan con su número de grafo, porque inflar la cadena con copias inertes sería mentir sobre el mantenimiento real.

### Tachiyomi: el origen cuya dirección ya no resuelve

**Tachiyomi (ruta tachiyomiorg/tachiyomi)** · https://github.com/tachiyomiorg/tachiyomi · respuesta al corte: la dirección devolvió error 404 el 31-dic-2026 · versión: no verificable en esa ruta al corte · licencia: no verificable en esa ruta al corte · descripción: sin descripción visible en esa ruta al corte · notas de la casa: no es una ficha de proyecto activo sino el registro fechado de una ruta muerta; la organización que la alojó sigue resolviendo en https://github.com/tachiyomiorg con otros repositorios visibles, entre ellos utilidades y el catálogo histórico de extensiones, pero sin el repositorio principal en la página consultada. Los README posteriores que enlazan esa dirección —incluido el de ShinKu en sus créditos— apuntan hoy a un callejón, y esta guía lo declara en vez de copiar el enlace como si viviera.

La honestidad exige decir también lo que el 404 no prueba: una dirección que no resuelve puede deberse a un repositorio retirado, renombrado sin redirección o hecho privado, y la consulta de un solo día no distingue esas causas ni fecha el cierre. Lo probado al corte es lo único que necesita quien decide hoy: esa ruta no sirve para descargar, contribuir ni verificar licencia el 31 de diciembre de 2026, y toda lista que la cite como vigente debe leerse con esa corrección encima. El legado de Tachiyomi se juzga en esta pieza por lo que acreditan sus sucesores —Mihon se presenta como el antiguo Tachiyomi y ShinKu lo nombra, junto a Mihon, como la fundación en sus créditos—, sin apoyarse en un enlace muerto.

A la misma familia de rutas muertas pertenece la dirección que el encargo de esta pieza citaba para Komikku. Al abrirla en vivo el 31 de diciembre de 2026, `KomikkuApp/komikku` devolvió también error 404: https://github.com/KomikkuApp/komikku. No existe una página de redirección al proyecto vigente bajo ese propietario en la consulta realizada, y la ficha de Komikku más abajo usa la dirección que sí resolvió ese día, con su propietario en minúsculas tal como lo publica la plataforma. La lección práctica vale para ambas rutas: en este ecosistema copiar una dirección de memoria sin abrirla puede cambiar de proyecto, de propietario y de estado con solo variar una mayúscula, y por eso cada ficha de esta pieza se cita con la dirección comprobada en la fecha del corte.

### Mihon: el tronco sucesor sobre el que todo lo demás se apoya

**Mihon** · https://github.com/mihonapp/mihon · ★26701 (GitHub, corte 31-dic-2026) · versión: v0.21.3 (2026-10-25) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su portada exige Android 8.0 o superior y lo presenta como lector completo de manga, webtoon y cómic, con lectura local, lector configurable, seguidores para MangaBaka, MyAnimeList, AniList, Kitsu, MangaUpdates, Shikimori, Bangumi y Hikka, categorías, temas y copias locales. Enlaces: releases en https://github.com/mihonapp/mihon/releases y licencia en https://github.com/mihonapp/mihon/blob/main/LICENSE.

Mihon entra como condición de fondo: es el suelo declarado de TachiyomiSY, de Komikku por su propia portada y de ShinKu a través de la base SY. Su ficha completa, con el anuncio de retirada de formatos, vive en las Publicaciones 22 y 23; aquí se reverifica solo lo que afecta a ShinKu hoy. La nota de su v0.21.3 avisó de que sería la última versión mayor con soporte del respaldo antiguo `.tachibk` de Tachiyomi, y de que la siguiente dejaría de ser compatible con las extensiones de la generación antigua. El README de ShinKu declara, en cambio, compatibilidad plena de los respaldos desde Mihon o SY. Ambas frases son declaraciones de sus proyectos al corte y conviven sin que esta revisión pueda dirimirlas: ShinKu puede conservar su propio lector del formato antiguo, o quedarse atrás al seguir al tronco. La guía registra la tensión con fecha y la traslada al criterio de migración: antes de mover una biblioteca se anota qué formato acepta exactamente la versión de destino de ese día.

**Mihon Preview (canal de desarrollo)** · https://github.com/mihonapp/mihon-preview/releases · ★485 (GitHub, corte 31-dic-2026) · versión observada: nightly r8344 y compilación TachiyomiX 1.7 build 2 (2026-12-23) · push: 2026-12-25 · licencia declarada: Apache-2.0 · descripción: canal separado de compilaciones en desarrollo del tronco · notas de la casa: enlazado desde la portada de Mihon, es el canal donde el futuro anunciado —primero el adiós a las extensiones antiguas, después a los respaldos viejos— se prueba antes de llegar a la estable; esta guía no probó ninguna nightly en dispositivo.

### TachiyomiAZ: el eslabón del grafo del que TachiyomiSY bifurcó

**TachiyomiAZ** · https://github.com/az4521/TachiyomiAZ · ★743 (GitHub, corte 31-dic-2026) · versión visible: «THE sheetrock UPDATE» (2026-12-19) · push: 2026-12-31 · licencia declarada: Apache-2.0 con excepción declarada en su propio archivo para el directorio de la aplicación iOS bajo GPL-3.0 · descripción citada: «Free and open source EMAIL AND FREE DOUJIN reader for Android and iOS» · notas de la casa: activo y sin archivar al corte; su página muestra el distintivo de bifurcación desde `NerdNumber9/TachiyomiEH`, y es el padre en el grafo del que TachiyomiSY declara haber partido. Enlaces: releases en https://github.com/az4521/TachiyomiAZ/releases y licencia en https://github.com/az4521/TachiyomiAZ/blob/master/LICENSE.

Su interés es genealógico y jurídico a la vez. Genealógico, porque sin este eslabón la flecha entre Mihon y TachiyomiSY quedaría en declaración de portada: TachiyomiSY se bifurcó en el grafo desde este repositorio, y este a su vez desde el árbol de TachiyomiEH. Jurídico, porque su archivo de licencia declara un alcance dividido —Apache-2.0 salvo la aplicación iOS bajo GPL-3.0 por su componente Aidoku—, un recordatorio de que ni dentro de un mismo repositorio hay una sola licencia que heredar por costumbre. Quien reutilice código de cualquier eslabón debe leer el LICENSE del repositorio y de la carpeta exactos, no el del nombre conocido de su padre.

### TachiyomiSY: la base declarada de ShinKu y de Komikku

**TachiyomiSY** · https://github.com/jobobby04/TachiyomiSY · ★4252 (GitHub, corte 31-dic-2026) · versión estable: 1.13.2 (2026-07-13) · push: 2026-12-19 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su página muestra el distintivo de bifurcación desde `az4521/TachiyomiAZ`, y su portada lo describe construido sobre aquella base para empujar usabilidad y funciones sin perder la vía de recibir novedades del tronco, tomando también trabajos de otros forks como J2K y Neko. Enlaces: releases en https://github.com/jobobby04/TachiyomiSY/releases y licencia en https://github.com/jobobby04/TachiyomiSY/blob/master/LICENSE.

**TachiyomiSY Preview (canal de compilaciones)** · https://github.com/jobobby04/TachiyomiSYPreview/releases · ★495 (GitHub, corte 31-dic-2026) · versión observada: Dev Build 616 (2026-11-13) · push: 2026-10-23 · licencia: sin ficha de licencia separada consultada en este canal al corte; las compilaciones corresponden al proyecto TachiyomiSY · descripción citada: «A download host for TachiyomiSY Preview builds.» · notas de la casa: repositorio separado de compilaciones en desarrollo enlazado desde la portada de TachiyomiSY, que también expone vistas previas numeradas en su propio repositorio hasta la preview-209 del 13 de noviembre de 2026. La estable visible sigue siendo la de julio de 2026 aunque el código tuvo actividad en diciembre, y esa distancia entre canal estable y código vivo es un dato de mantenimiento, no una promesa de fecha.

Su portada enumera la capa SY: pestaña de últimos estrenos con hasta cinco fuentes, detección automática de webtoon, recomendaciones con MyAnimeList y AniList y las de MangaDex acreditadas a Az, She11Shocked, Carlos y Goldbattle, filtros por contenido adulto y por seguimiento elaborados por She11Shocked, categorías dinámicas y por fuente, edición de metadatos, migración entre fuentes, búsquedas guardadas, caché personalizable, importación por lotes de fuentes y extensiones destacadas, ajustes avanzados por fuente, fusión de versiones de una misma obra y funciones para fuentes internas como E-Hentai y ExHentai. Cada punto es la lista publicada por el proyecto al corte: describe el alcance que ShinKu declara heredar y ampliar, no una medición nuestra. Cuando más abajo se dice «base SY», se quiere decir exactamente este tronco de funciones con fecha.

### ShinKu frente a su propio grafo: las dos copias con nombre propio

**Fork Alex17273747576777 de ShinKu** · https://github.com/Alex17273747576777/ShinKu · ★1 (GitHub, corte 31-dic-2026) · versión: sin releases visibles (consulta 2026-12-31); último commit del flujo consultado con título «Release ShinKu 2.8.8» (2026-12-09) · push: 2026-12-09 · licencia declarada: Apache-2.0 · descripción citada: la misma descripción heredada del repositorio padre en la página consultada · notas de la casa: bifurcación en el grafo de `Harrys-HQ/ShinKu` según el distintivo visible en su página; su propietario aparece además en la tabla pública de contribuyentes de ShinKu con tres solicitudes enlazadas, un dato que se trata en la sección de reconocimiento y que no convierte esta copia en canal oficial de descarga.

**Fork wyyqdg de ShinKu** · https://github.com/wyyqdg/ShinKu · ★0 (GitHub, corte 31-dic-2026) · versión: «ShinKu 2.8.15» edición en chino (2026-12-29) · push: 2026-12-29 · licencia declarada: Apache-2.0 · descripción citada: la misma descripción heredada del repositorio padre en la página consultada · notas de la casa: bifurcación en el grafo de `Harrys-HQ/ShinKu` según el distintivo visible en su página, con releases propias de localización fechadas dos días antes del corte y actividad de código el mismo día de su última entrega visible. Es la única copia del grafo de ShinKu con una línea de publicación propia distinguible además de la anterior, y su ficha no certifica contenido, idioma ni calidad de la traducción: solo registra que la publicación existe y está fechada.

Entre los 6 forks que la cabecera de ShinKu marcaba al corte, estos dos son los que la página dejó ver con actividad o publicación distinguible; el resto eran copias sin releases ni confirmaciones recientes atribuibles en lo consultado. Contarlos como alternativas sería inflar la cadena: esta pieza los agrupa en una frase con su número y fecha, y reserva ficha completa a las bifurcaciones con entrega fechada o trabajo propio documentado. La misma regla rige para los cientos de forks de TachiyomiSY y de Komikku en los resultados consultados.

## Antecedentes y bifurcaciones vivas de TachiyomiSY y Komikku

### Tres maneras de heredar, una sola manera de comprobar

El ecosistema de lectura hereda por tres vías que las listas rápidas confunden. La primera es el fork en el grafo: GitHub guarda el campo parent cuando alguien pulsa el botón de bifurcar, y es el caso de TachiyomiSY respecto a TachiyomiAZ, de las dos copias fichadas de ShinKu respecto a ShinKu, de Hyoukan, Garasu, komi-kun, Yomira y Nessu respecto a Komikku, y de Chai y el fork con presencia en Discord respecto a TachiyomiSY. La segunda es la derivación declarada: el proyecto copia o continúa el árbol en un repositorio nuevo, la página no muestra el distintivo de bifurcación y el parentesco solo se sostiene por la frase del README —Komikku respecto a TachiyomiSY y Mihon/Tachiyomi, ShinKu respecto a la base SY, MihonSY respecto a TachiyomiSY e Yomihon respecto a Mihon, según sus respectivas portadas—. La tercera es la afinidad sin código compartido acreditado: mismo género, mismas capturas o mismo nombre, sin distintivo ni declaración. Solo las dos primeras vías entran en el diagrama; la tercera se nombra únicamente para descartarla, como se hizo con las rutas que no resuelven.

La Publicación 22 ya dejó fijada esta distinción para todo el árbol de lectores y esta pieza la aplica sin repetir su texto: allí vive el mapa completo de familias Mihon, J2K, Kotatsu y novelas, y aquí solo se desarrolla la rama de ShinKu con las fichas reverificadas el 31 de diciembre de 2026. Quien quiera el tronco entero tiene su guía; quien llegó buscando ShinKu encontrará su ascendencia inmediata y a sus primos vivos sin tener que reconstruirla desde listas de terceros, y encontrará también el aviso de que dos direcciones muy citadas —la del origen y la que el encargo traía para Komikku— devolvieron error ese día.

### Komikku: la prima declarada que publica con otra cadencia

**Komikku** · https://github.com/komikku-app/komikku · ★5256 (GitHub, corte 31-dic-2026) · versión: v1.14.3 (2026-12-28) · push: 2026-12-28 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android» · notas de la casa: activo y sin archivar; su portada lo declara basado en TachiyomiSY y en Mihon/Tachiyomi, como fork pensado para aportar funciones nuevas tomando con regularidad las novedades de Mihon y de otros forks como SY, J2K y Neko, y exige Android 8.0 o superior. Enlaces: releases en https://github.com/komikku-app/komikku/releases y licencia en https://github.com/komikku-app/komikku/blob/master/LICENSE.

**Komikku Preview (canal de compilaciones)** · https://github.com/komikku-app/komikku-preview/releases · ★268 (GitHub, corte 31-dic-2026) · versión observada: Komikku Preview r10894 (2026-12-28) · push: 2026-12-28 · licencia declarada: Apache-2.0 en el proyecto principal del que procede el canal · descripción: canal separado de compilaciones preview enlazado desde la portada de Komikku · notas de la casa: publica compilaciones numeradas por revisión en paralelo a la línea estable, con actividad también el día del corte de su última estable; no es el canal que esta guía sugiere para empezar.

El contraste con TachiyomiSY es de calendario: Komikku cerró 2026 con la v1.14.3 del 28 de diciembre y su preview r10894 el mismo día, tras la v1.14.2 del 5; TachiyomiSY mantiene su estable en julio con código activo en diciembre. Ambos comparten base declarada, licencia y suelo de Android en sus portadas, pero quien elija por ritmo de publicación encontrará perfiles opuestos: un primo que versiona cada pocas semanas y una base que espacia sus estables guardando el trabajo en canales de desarrollo. Ningún calendario certifica ausencia de fallos en un teléfono concreto.

### Los renombrados de Komikku que publicaron en diciembre

**Hyoukan** · https://github.com/PineappleTwilight/hyoukan · ★75 (GitHub, corte 31-dic-2026) · versión: Hyoukan v2.1.3 (2026-12-24) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Formerly Houri» en los metadatos del repositorio y «A new approach to Komikku» con «formerly known as Houri» en su portada · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con nombre de pantalla propio distinto del de su madre y siete bifurcaciones propias en su cabecera al corte. Es el renombrado de la rama Komikku con contador y cadencia propios más distinguibles en el barrido de fin de año.

**Garasu** · https://github.com/avikshith2609/Garasu · ★2 (GitHub, corte 31-dic-2026) · versión: Garasu r192 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «a Komikku-based manga reader for Android with a Liquid Glass UI and Tachimanga's layout» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con compilaciones numeradas por revisión publicadas el mismo día del corte y rama principal propia distinta de la de su madre.

**komi-kun** · https://github.com/komi-kun/komi-kun · ★2 (GitHub, corte 31-dic-2026) · versión: Komikun Nightly r10739 (2026-12-31) · push: 2026-12-31 · licencia de la distribución: GPL-3.0-or-later para el conjunto, con los archivos heredados de Mihon, TachiyomiSY y Komikku conservados bajo Apache-2.0 según su propio archivo de licencia · descripción citada: «a personal vendoring fork of Komikku» en su portada, que declara la cadena Komikku desde TachiyomiSY sobre Mihon, el antiguo Tachiyomi · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con canal nightly separado de la estable de su madre y una licencia de distribución distinta a la de la familia, hecho que debe leerse en su LICENSE antes de reutilizar nada.

**Yomira** · https://github.com/MathisVerstrepen/Yomira · ★2 (GitHub, corte 31-dic-2026) · versión: Yomira v0.6.0 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Android manga reader for Suwayomi server, adapted from Komikku, free and open source.» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, que recorta el alcance hacia un servidor doméstico de lectura y publica su primera serie versionada fechada el día del corte.

**Nessu** · https://github.com/churchesyt/Nessu · ★2 (GitHub, corte 31-dic-2026) · versión: compilación r10962 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source man» truncada en los metadatos consultados, con la portada describiendo una bifurcación que añade un seguidor nuevo para títulos manuales · notas de la casa: activo y sin archivar; bifurcación en el grafo de `komikku-app/komikku` según el distintivo visible en su página, con actividad y entrega numerada el mismo día del corte. Su ficha registra publicación fechada, no una evaluación de la función añadida.

Esta fila corrige dos tentaciones: creer que «fork de Komikku» es un solo proyecto —el 31 de diciembre convivían al menos cinco líneas con nombre, canal y cadencia propios, y una con licencia de distribución distinta—; y confundir actividad de un día con mantenimiento acreditado, porque cuatro fichas publicaron o confirmaron código el día del propio corte. Por eso la tabla siguiente separa parentesco de recomendación, y los criterios tratan a estos renombrados como territorio para curiosos con respaldo comprobado, no como sustitutos automáticos de la madre.

### Los renombrados de TachiyomiSY y los primos declarados recientes

**Chai** · https://github.com/Smol-Ame/Chai · ★13 (GitHub, corte 31-dic-2026) · versión: sin releases visibles (consulta 2026-12-31); último commit del flujo consultado el 2026-12-03 · push: 2026-12-03 · licencia declarada: Apache-2.0 · descripción citada: «Free & open source manga reader for Android forked from TachiyomiSY» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `jobobby04/TachiyomiSY` según el distintivo visible en su página, y su portada se presenta como bifurcación de SY pensada para integrar cambios y funciones antes, manteniéndose en línea con SY mientras tanto.

**Fork con presencia en Discord de TachiyomiSY** · https://github.com/jeryjs/TachiyomiSY-with-discord-RPC · ★10 (GitHub, corte 31-dic-2026) · versión: TachiyomiSY Dev Build 47 (2026-11-15) · push: 2026-12-27 · licencia declarada: Apache-2.0 · descripción citada: «Fork of TachiyomiSY with discord rich presence support (and a bit more including volume support in trackers)» · notas de la casa: activo y sin archivar; bifurcación en el grafo de `jobobby04/TachiyomiSY` según el distintivo visible en su página, con compilaciones de desarrollo propias y actividad de código en la última semana del año. Su portada conserva todavía el texto de TachiyomiSY, un recordatorio de que el nombre de pantalla no siempre se actualiza al ritmo del código.

**Faxyomi** · https://github.com/Fiaxpico/Faxyomi · ★4 (GitHub, corte 31-dic-2026) · versión: Version 9 (2026-08-29) · push: 2026-08-29 · licencia declarada: Apache-2.0 · descripción citada: «TachiyomiSY but i forked it so i could have 2 of them on my phone» · notas de la casa: bifurcación en el grafo de `jobobby04/TachiyomiSY` según el distintivo visible en su página, con entrega propia en agosto de 2026 y sin actividad posterior distinguible en el barrido de fin de año. Su descripción, citada literal, declara un motivo personal de instalación simultánea: un caso útil para no atribuir a cada fork una ambición de proyecto que su autor no declara.

**MihonSY** · https://github.com/ruzhe85/MihonSY · ★64 (GitHub, corte 31-dic-2026) · versión: MihonSY 1.5.0 (2026-12-31) · push: 2026-12-31 · licencia declarada: Apache-2.0 · descripción citada: «MihonSY — A Mihon Fork focused on image enhancement, an enhanced webtoon experience and multi-device sync» · notas de la casa: activo y sin archivar; su portada en chino lo presenta como lector basado en TachiyomiSY, con paquete propio `eu.kanade.mihonsy`, versión 1.5.0 y suelo de Android 8.0 o superior declarados en el mismo texto, y no apareció como bifurcación en el grafo en la página consultada. Es un primo declarado reciente de la rama SY, no un eslabón de ShinKu: comparte base y año de publicación intensa, pero su ficha no lo convierte en alternativa de la misma interfaz.

**Yomihon** · https://github.com/yomihon/yomihon · ★150 (GitHub, corte 31-dic-2026) · versión: Yomihon v0.5.0 (2026-12-26) · push: 2026-12-21 · licencia declarada: Apache-2.0 · descripción citada: «Free and open source manga reader for Android - now with OCR (text recognition)» · notas de la casa: activo y sin archivar; su portada declara tomar las funciones de Mihon y potenciarlas con reconocimiento óptico de texto en el dispositivo, diccionario Yomitan y tarjetas para Anki, y exige Android 8.0 o superior. Su genealogía completa como pariente del tronco vive en la Publicación 22; aquí se reverifica solo su pulso de fin de año y su parentesco declarado con Mihon, sin convertirlo en rama de ShinKu.

### Detenidos y rutas muertas que conviene saber nombrar

El reverso del expediente también debe nombrarse. Además de la ruta del origen en 404 y la dirección `KomikkuApp/komikku` en 404 ya fichadas, el crédito a Neko en el README de ShinKu apunta a una dirección con el propietario `nekomanga` que también devolvió 404, mientras el lector de ese nombre resolvió ese día bajo la organización `nekomangaorg` en https://github.com/nekomangaorg/Neko, con ficha completa en la Publicación 22 y sin que esta guía afirme una redirección entre propietarios que la plataforma no mostró. Tres errores de copiado bastan para perder una tarde, y los tres circulan en listas y portadas vigentes.

Entre los vivos que se detuvieron, el caso con enseñanza más clara sigue siendo el de la rama J2K de la Publicación 22, aquí reverificado por su relación con Komikku: el repositorio `cuong-tran/tachiyomiJ2K`, en https://github.com/cuong-tran/tachiyomiJ2K, sin releases visibles y con su último commit consultado el 2024-08-15. No está archivado en el sentido de la plataforma, pero tampoco recibe código: es el ejemplo permanente de que «no archivado» no equivale a «mantenido». En la propia rama SY, el renombrado `achmadss/Shinyomi` mostró su única entrega visible en mayo de 2025 y su último commit consultado en julio de 2025: detenido distinguible a fin de 2026, contado sin ficha de alternativa vigente.

### Tabla de la cadena de lectura al corte

| Proyecto | Parentesco y su evidencia | Estado al 31-dic-2026 | Última versión visible | Licencia |
|---|---|---|---|---|
| Tachiyomi | Origen; Mihon se presenta como el antiguo Tachiyomi | Ruta 404 al corte | No verificable en esa ruta | No verificable en esa ruta |
| Mihon | Tronco sucesor declarado en portadas | Activo | v0.21.3 (2026-10-25) | Apache-2.0 |
| TachiyomiAZ | Fork en grafo de TachiyomiEH; padre en grafo de SY | Activo | «THE sheetrock UPDATE» (2026-12-19) | Apache-2.0 con excepción iOS GPL-3.0 |
| TachiyomiSY | Fork en grafo de TachiyomiAZ | Activo | 1.13.2 estable (2026-07-13); preview-209 (2026-11-13) | Apache-2.0 |
| Komikku | Declarado en README sobre SY y Mihon/Tachiyomi | Activo | v1.14.3 (2026-12-28) | Apache-2.0 |
| ShinKu | Declarado en README sobre base SY y Mihon | Activo | 2.8.16 estable y 2.8.17-preview.1 (2026-12-31) | Apache-2.0 |
| Hyoukan | Fork en grafo de Komikku; antes Houri | Activo | v2.1.3 (2026-12-24) | Apache-2.0 |
| komi-kun | Fork en grafo de Komikku, vendoring personal declarado | Activo, nightly | r10739 (2026-12-31) | GPL-3.0-or-later, conjunto |
| MihonSY | Declarado en README sobre TachiyomiSY | Activo | 1.5.0 (2026-12-31) | Apache-2.0 |

La tabla resume fichas, no las sustituye: cada fila se sostiene en la ficha con dirección, contador, versión fechada y licencia que aparece junto a su nombre arriba. Léase también en negativo: ningún proyecto fichado aparece archivado en el sentido de la plataforma al corte, y las únicas rutas rotas son las tres direcciones con error declaradas en esta sección y en la ficha del origen. La cadena está viva en diccionario —diciembre de 2026 publica en casi todas las filas—, pero viva no es sinónimo de intercambiable: cada salto cambia cadencia en todos los casos, alcance en varios y licencia de distribución en dos.

### Compatibilidad entre eslabones: lo que se puede afirmar y lo que no

Con evidencia documental se puede afirmar poco y útil. Primero, la base compartida y su suelo declarado: Mihon, TachiyomiSY, Komikku, MihonSY e Yomihon declaran Android 8.0 o superior en sus portadas, mientras que ShinKu no publica esa cifra en el README consultado, así que no se le hereda por parentesco. Segundo, el modelo de extensiones es común en la familia Mihon: la aplicación no incluye las fuentes, se apoya en paquetes externos y en índices publicados aparte, y TachiyomiSY añade además fuentes internas y delegadas con vistas mejoradas según su propia lista, mientras Komikku declara poder activar y desactivar repositorios de extensiones en su portada y ShinKu declara conservar la biblioteca de fuentes de la base. Tercero, los respaldos no se presumen intercambiables entre eslabones distintos aunque el README de ShinKu declare compatibilidad plena del archivo `.tachibk` desde Mihon o SY: es una declaración del proyecto receptor fechada en diciembre de 2026, que convive con el anuncio del tronco de retirar ese formato viejo tras la v0.21.3, y ninguna de las dos frases equivale a una restauración presenciada por esta guía.

No se puede afirmar, en cambio, que una extensión publicada para un eslabón funcione en otro sin comprobarlo en ese cliente y esa versión; que un respaldo de TachiyomiSY se restaure en Komikku o en ShinKu aunque compartan base; ni que las nightly de Komikku acepten los mismos paquetes que su madre estable. La diferencia práctica entre el mecanismo SY y el del tronco, al nivel de evidencia disponible, es de capa añadida y no de motor sustituido: SY declara funciones sobre fuentes internas, fusión entre fuentes y vistas delegadas mejoradas; Mihon mantiene el modelo base de lector, extensiones externas y copias; Komikku y ShinKu se apoyan en esa capa SY con funciones propias encima. Son preguntas de dispositivo, fuera del alcance documental, y quedan como Huecos.

## Novedades de la rama: versiones estables, preview y futuro anunciado

### ShinKu: una estable y la siguiente serie el mismo día

El hecho de calendario más denso ocurre el 31 de diciembre de 2026 en la página de releases de ShinKu: vistas previas 2.8.16-preview.3 a .6 entre el 30 y el 31, la estable 2.8.16 con bloques de paneles detectados en el dispositivo, lector con ajustes por obra, marcadores, salud de fuentes, descargas con guardas de espacio y sincronización cifrada opcional; y el mismo día la pre-release 2.8.17-preview.1 con claves estables de rejilla, perfiles persistentes de reconocimiento y traducción, y bóveda de claves con rotación ante límites. La propia nota advierte de que el registro estable permanece en la 2.8.16 hasta la final: preview y estable conviven en el mismo repositorio con etiquetas distintas, y confundirlos es el error más fácil de fin de año.

Separado queda lo que es conversación y lo que es anuncio. Al corte, la portada de ShinKu no publica un calendario con fechas de funciones venideras: describe las funciones como presentes o en beta dentro de su lista, enlaza sus releases y permite seguir el desarrollo por las vistas previas. Las claves de fase citadas en las notas son referencias internas de trabajo del proyecto, no compromisos con mes. Cualquier afirmación del tipo «la próxima versión traerá tal función en tal mes» que no se apoye en una nota oficial enlazada pertenece a la conversación de la comunidad, no a esta guía, y así se trata en el Veredicto: se afirma lo que las notas de la 2.8.16 y de su preview declaran publicado ese día, y no se afirma calendario alguno que ningún documento del proyecto sostenga.

### TachiyomiSY y Komikku: dos calendarios opuestos sobre la misma base

La rama SY no se mueve al ritmo de ShinKu, y esa es la diferencia más útil para quien elige hoy. TachiyomiSY mantiene la estable 1.13.2 del 13 de julio de 2026, con código hasta el 19 de diciembre y Dev Build 616 y preview-209 el 13 de noviembre. Komikku cerró el año con la estable v1.14.3 del 28 de diciembre —tras la v1.14.2 del 5— y su preview r10894 el mismo día. Mihon mantiene la v0.21.3 de octubre como última estable, con nightly r8344 y compilación experimental TachiyomiX el 23 de diciembre en su canal de desarrollo.

Traducido a decisión: quien necesite una estable reciente de la base SY sin vistas previas encontrará en Komikku el pulso más frecuente del barrido, con parentesco declarado y no de grafo; quien prefiera la casa madre SY aceptará una estable de julio y seguirá el trabajo vivo en canales de desarrollo; y quien salte a ShinKu encontrará el pulso contrario, estable y siguiente preview el mismo día, con funciones de inteligencia artificial que ningún pariente de este barrido declara en ese alcance. Ningún calendario certifica ausencia de fallos: una fecha prueba publicación, y la distancia entre estable y preview es el margen que hay que leer antes de instalar.

### El futuro anunciado que sí consta: la retirada de formatos del tronco

El único plan de futuro de toda esta familia que consta en un documento oficial con fecha y consecuencia práctica es el ya citado del tronco Mihon: su nota de la v0.21.3, de octubre de 2026, avisa de que esa será la última versión mayor capaz de restaurar el respaldo antiguo `.tachibk`, y de que la siguiente abandonará las extensiones de la generación de Tachiyomi. Es un plan publicado por el proyecto en su release, no una especulación de esta guía, y afecta a la cadena entera en distinto grado: TachiyomiSY y Komikku heredan un modelo de extensiones compatible con esa generación, ShinKu declara hoy compatibilidad plena de respaldos viejos desde Mihon y SY, y cada fork decidirá por su cuenta cuándo sigue al tronco y cuándo se queda en el formato anterior. Las compilaciones experimentales del canal preview de Mihon muestran ese futuro en pruebas, pero su numeración de construcción no es un compromiso de llegada a la estable ni una fecha.

La traducción práctica es de orden de operaciones: quien tenga un respaldo antiguo y quiera conservarlo en la línea Mihon debe restaurarlo primero en la última versión que lo acepta según la nota del tronco, antes de actualizar, y comprobar que su biblioteca quedó íntegra. Quien migre a ShinKu debe hacer la misma comprobación en pequeño, anotando versión de origen, de destino y formato exacto, porque la frase de compatibilidad de un README no sustituye a una restauración presenciada. Y quien ya viva en una instalación concreta no necesita cambiar de canal por esta guía: necesita saber qué formato guarda su copia y dónde está la copia que no depende de ninguna aplicación.

## Reconocimiento: legado de Tachiyomi, TachiyomiSY, Komikku y Mihon

### Tachiyomi y Mihon: el origen retirado y el tronco que lo sucedió

El reconocimiento empieza por el proyecto cuya dirección ya no resuelve: Tachiyomi. Su aporte documentado es una arquitectura que sobrevive en todos sus sucesores: biblioteca por categorías, lector configurable, actualización programada, seguimiento externo y copias en un solo archivo, apoyada en extensiones externas ajenas a la aplicación. Las portadas posteriores lo acreditan: Mihon se presenta como el antiguo Tachiyomi, Komikku declara basarse en Mihon/Tachiyomi y ShinKu lo nombra, junto a Mihon, como la fundación del lector moderno en sus créditos, aunque ese enlace devuelva hoy un error. El origen merece crédito por la arquitectura y claridad sobre el estado de su dirección, en la misma frase.

Mihon, el sucesor que consolidó el tronco tras la retirada del original según la Publicación 22, sostiene hoy esa arquitectura con estable de octubre de 2026, canal preview activo en diciembre, suelo de Android 8.0 o superior y la misma Apache-2.0 de la familia. Su expediente incluye también el gesto de publicar por escrito y con versión puente sus retiradas de compatibilidad, como hizo con el respaldo antiguo y las extensiones anteriores: avisar a tiempo es una forma de cuidado que esta guía registra, no un elogio vacío.

### TachiyomiSY: la capa de funciones que dos ramas reconocen como base

La línea SY es, según las portadas reverificadas, la base declarada de Komikku y de ShinKu, además de existir por derecho propio. Su aporte en su README es la capa de gestión que el tronco base no traía con ese alcance: fusión de versiones de una misma obra entre fuentes, migración entre fuentes, recomendaciones con seguidores y con el grafo de similitud de MangaDex —acreditadas por alias público a Az, She11Shocked, Carlos y Goldbattle—, filtros de contenido y de seguimiento elaborados por She11Shocked, categorías dinámicas y por fuente, edición de metadatos, fuentes internas con vistas mejoradas y ajustes avanzados por fuente. Nada se afirma como medición propia: es lo que el proyecto publica al corte, y su valor documental es que Komikku y ShinKu declaran construir sobre esa capa conservando la Apache-2.0.

La otra mitad del expediente: su última estable visible es de julio de 2026 y el trabajo vivo se refugia en canales preview y en confirmaciones de diciembre sin una nueva estable que lo cierre al corte. Eso no es decadencia ni virtud: es un calendario que quien elige debe conocer, porque la diferencia entre la estable de SY y su código actual es hoy de cinco meses en el barrido realizado.

### Komikku: la convergencia que se publica cada pocas semanas

Komikku entra por derecho propio: su portada lo declara basado en TachiyomiSY y Mihon/Tachiyomi, convergencia que toma con regularidad novedades de Mihon y de otros forks como SY, J2K y Neko. Su lista publicada incluye sugerencias automáticas por fuente, categorías ocultas, color de tema según la portada, paletas personalizables, favorito en lote, iconos de fuente e idioma, panel de portada para todas las fuentes, actualizaciones agrupadas inspiradas en J2K, sincronización en dos direcciones con seguidores, fusión múltiple, selección por rangos al migrar y pantallas de errores de actualización. Son declaraciones de su portada al corte, y explican su cadencia de diciembre —estable el 28 y preview el mismo día— para quien busca esa convergencia sin montar dos aplicaciones.

A las personas se les nombra solo donde las fuentes públicas lo hacen, por artefactos reabribles en los enlaces: TachiyomiSY acredita a Az, She11Shocked, Carlos y Goldbattle; Komikku exhibe el enlace público de patrocinio de su mantenimiento bajo el alias `cuong-tran`; ShinKu publica a `Harrys-HQ` como mantenedor principal y a `Alex17273747576777` como colaborador autor de tres trabajos enlazados sobre fusión de biblioteca y límites del panel de portada. Sin biografías ni méritos añadidos.

### ShinKu en curso: el trabajo propio sobre la base SY

El reconocimiento de ShinKu en curso se limita a su expediente al corte. Su portada declara sobre la base SY un trabajo de interfaz y funciones: descubrimiento renovado, navegación flotante, continuidad en carrusel, traducción de zonas y capítulos con motores enumerados, sincronización con ocho seguidores nombrados, estadísticas de lectura y migración de fuentes muertas. Sus notas de fin de diciembre añaden paneles detectados en el dispositivo, ajustes por obra, marcadores, salud de fuentes, guardas de descarga y sincronización cifrada opcional; su preview abre perfiles de traducción y bóveda de claves. Atribuido y fechado, ese es el trabajo que se reconoce: una rama pequeña, de cadencia diaria en la última semana del año, que conserva la Apache-2.0 y acredita en créditos a Mihon/Tachiyomi, a TachiyomiSY como base primaria, a TachiyomiJ2K como inspiración de interfaz y a Neko como inspiración de descubrimiento.

La otra mitad debe decirse igual de claro: con 64 estrellas al corte, seis bifurcaciones en su grafo y una tabla pública de dos contribuyentes, ShinKu es mantenimiento concentrado, y sus funciones de inteligencia artificial dependen de claves y servicios externos según su propio manual. Reconocerlo no exige inflar su tamaño ni convertir su portada en prueba de dispositivo: exige citar dirección, versión fechada, licencia y declaración, como con los demás eslabones.

## Cómo elegir hoy: criterios, compatibilidad y riesgos

### Para quién ShinKu es recomendable hoy, con sus límites escritos

Con el expediente completo, el veredicto condicionado es este. ShinKu es **candidato recomendable para probar** si se cumplen a la vez cuatro condiciones: necesitas un lector Android solo de manga, cómic e imagen; puedes obtener el paquete desde su página oficial de releases y comprobar allí variante y suelo de esa versión concreta, porque su README no publica el suelo en el texto consultado; tienes contenido o una fuente cuya autorización sabes establecer por tu cuenta; y aceptas un proyecto pequeño de publicación frecuente, con notas leídas, canal estable y respaldos restaurables. Si encajan, su ficha sostiene sin haberla ejecutado: licencia clara, créditos de ascendencia declarados, estable y preview separados por etiqueta y actividad de diciembre que no es de un solo día.

No lo es si falta alguna condición. Para el tronco sin capa SY, Mihon mantiene su ficha sobria con estable de octubre. Para la misma base con cadencia estable frecuente, Komikku cerró diciembre con su v1.14.3 y preview el mismo día, con parentesco declarado. Para TachiyomiSY de su autor, la advertencia es de calendario: estable de julio y trabajo vivo en desarrollo. Y si buscas la traducción con inteligencia artificial, recuerda que el manual la ata a claves y servicios externos con sus políticas y cuotas: activarla se decide aparte de leer.

Entre ShinKu y los renombrados de Komikku que publicaron el día del corte, el criterio es canal y respaldo, no tamaño del nombre: cuatro de ellos mostraron entregas con contadores de una o dos estrellas —actividad real en esa fecha, historia corta— y komi-kun suma una licencia de distribución distinta. Quien ya tenga una de esas ramas funcionando y restaurable no necesita cambiar por esta guía; quien empiece debería elegir por canal oficial estable, respaldo comprobado en pequeño y gusto tras prueba acotada, en ese orden. Las estrellas se citan como contexto del repositorio en la fecha del corte, nunca como medida de calidad.

### Riesgos concretos del ecosistema, con fecha

El primer riesgo es la putrefacción de direcciones: tres rutas citadas en portadas y encargos —la del origen, la variante con mayúsculas citada para Komikku y la antigua del crédito a Neko— devolvieron error el 31 de diciembre de 2026 sin avisar a quien siga una lista vieja. La defensa es la de siempre: dirección exacta de la ficha reverificada, propietario comprobado letra a letra y descarga solo desde la página de releases de ese repositorio.

El segundo es la retirada de compatibilidad del tronco, anunciada por Mihon para versiones posteriores a la v0.21.3 en respaldos y en la generación antigua de extensiones, frente a la compatibilidad plena que el manual de ShinKu declara hoy para ese formato: la tensión no se dirime en un barrido documental, se resuelve anotando el formato que acepta la versión instalada y restaurando una copia pequeña. El tercero es de superficie nueva: búsqueda inteligente, traducción de páginas y sincronización cifrada mueven claves, peticiones y datos hacia servicios externos y almacenes locales que el propio proyecto describe, y merecen la letra pequeña de cualquier aplicación conectada, sin que esta guía haya medido qué sale de tu teléfono. El cuarto es confundir actividad con mantenimiento: diciembre dejó entregas el día del corte en ShinKu y en cuatro renombrados, y una estable de SY con cinco meses de antigüedad y código vivo sin cerrar; leer la cadencia con fecha evita coronar a quien publicó el día del barrido y descartar a quien mantiene su trabajo en otro canal. El quinto, permanente, es la procedencia del paquete frente a espejos sin firma comprobable. Este análisis es documental: no hubo builds ni pruebas en dispositivo, y ninguna frase debe leerse como si las hubiera habido.

## Tutorial de evaluación responsable en casa

### Antes de descargar: cuatro comprobaciones de papel

1. **Fija el repositorio exacto.** Escribe la dirección completa de la ficha que corresponde a tu elección —ShinKu, Mihon, TachiyomiSY, Komikku o uno de sus renombrados— y comprueba que la página abierta coincide letra a letra, incluido el propietario en minúsculas de Komikku. Si la dirección viene de un mensaje reenviado o de una lista antigua, trátala como no verificada hasta abrirla y compararla con la ficha de esta guía, porque tres direcciones de esta familia devolvieron error en el barrido del corte.
2. **Distingue canal estable y canal preview.** En ShinKu, estable y preview conviven en el mismo repositorio con etiquetas distintas y el registro estable permanece en la 2.8.16 hasta la final de la serie siguiente según su propia nota; en Komikku y en TachiyomiSY, el desarrollo vive en repositorios separados enlazados desde sus portadas. Para una primera prueba se elige el canal estable y se anota su etiqueta exacta con fecha.
3. **Comprueba suelo y compatibilidad en la release.** Busca en la nota de esa versión la variante que el proyecto publica y contrasta el suelo declarado por cada proyecto: Android 8.0 o superior declarado en las portadas del tronco y de la rama SY/Komikku, sin cifra visible para ShinKu en el README consultado al corte. Si tu equipo no encaja en lo publicado para esa versión, no fuerces paquetes de terceros.
4. **Lee la licencia del cliente que vas a instalar.** Apache-2.0 en Mihon, TachiyomiSY, Komikku y ShinKu; Apache-2.0 con excepción iOS en TachiyomiAZ; distribución GPL-3.0-or-later en el renombrado komi-kun pese a heredar archivos Apache-2.0. Anota cuál rige tu caso y recuerda que ninguna de las dos autoriza por sí sola contenido alguno.

### La primera prueba, pequeña y reversible

Empieza con un archivo local propio o con una fuente cuya autorización ya conoces, nunca con la biblioteca entera ni con una cuenta importante. Observa lo observable: si el lector abre el archivo, qué controles responde, cómo se comporta el botón de retroceso, si la aplicación pide permisos coherentes con la tarea y qué ocurre al cerrar sin guardar. Anota modelo de teléfono, versión de Android, versión exacta de la aplicación, canal de descarga y fecha: cinco datos que convierten una impresión en un reporte útil para otra persona.

Si la prueba pasa, el paso siguiente es el respaldo, no la migración: exporta una copia pequeña desde tu aplicación actual, guárdala fuera de la aplicación y comprueba que se restaura en el destino antes de confiarle la colección. Entre eslabones distintos no des por bueno ningún formato sin esa comprobación, y recuerda el aviso del tronco sobre el respaldo antiguo: la restauración puente se hace en la última versión que lo soporta, anunciada como la v0.21.3, antes de actualizar el origen si ese es tu camino. Si pruebas búsqueda inteligente o traducción, hazlo en segunda prueba separada, con clave creada para la evaluación si el servicio lo permite, y anota qué datos salen del teléfono según lo que la pantalla declara antes de conceder el permiso.

Por último, decide qué capa no necesitas. Si solo lees archivos propios en local, no hace falta añadir repositorios de extensiones ni conceder acceso a red más allá de lo que la tarea exige. Si añades un repositorio de extensiones o activas un seguidor externo, hazlo copiando su dirección desde la documentación oficial del cliente y revisando cada paquete por separado: quién lo mantiene, qué permisos pide y a qué dominio conecta. Detenerse ante una respuesta que no puedes atribuir es un resultado válido de la evaluación, no un fracaso.

### Cuaderno de decisión: cinco preguntas antes de recomendar

Ante cualquier pariente de la cadena, escribe la respuesta a estas cinco preguntas con su fuente y su fecha. Si una respuesta no tiene fuente, la pregunta queda abierta y la recomendación se vuelve condicionada o se retira.

- **¿Qué tarea concreta resuelvo con este lector?** Leer archivos locales, seguir series desde una fuente autorizada o traducir páginas con un servicio externo son trabajos distintos y piden aplicaciones y permisos distintos.
- **¿Quién mantiene cada capa?** Aplicación, canal de releases, repositorio de extensiones, paquete concreto y servicio destino pueden tener cuatro responsables diferentes.
- **¿Qué licencia rige el código que instalaré?** La respuesta está en el LICENSE de ese repositorio en esa fecha, no en el nombre conocido de su padre, como muestran la excepción iOS de TachiyomiAZ y la distribución de komi-kun.
- **¿Puedo volver atrás?** Si no hay copia restaurable ni forma de desinstalar sin perder datos que importan, la prueba se hace más pequeña o no se hace.
- **¿Qué dato queda fuera de mi prueba?** Un archivo local que se abre no valida una fuente remota; una extensión que carga no valida su origen; una traducción que acierta una página no valida el capítulo entero ni el servicio que la procesó.

## Cuaderno privado de lectura: separar evidencia de inferencia

Esta edición conserva íntegro el texto público y añade solo este cuaderno de trabajo para la conversación editorial de la casa. No aporta datos nuevos sobre ShinKu ni sobre sus parientes: ordena cómo se leen los que ya están fichados, para que una corrección futura toque una línea concreta y no arrastre toda la pieza.

### Identidad del proyecto y homónimos

La unidad segura para citar en esta familia es siempre la misma: dirección exacta del repositorio, canal, etiqueta de versión y fecha de consulta. «ShinKu» a secas puede señalar al proyecto de `Harrys-HQ`, a una de sus dos copias con nombre propio en el grafo, a una vista previa de la serie siguiente o a la estable asentada, y en diciembre esas etiquetas cambiaban a diario. Lo mismo ocurre con Komikku: la madre vigente resolvió bajo `komikku-app` en minúsculas mientras la dirección citada con otro propietario devolvió error el día del corte, y cinco renombrados publicaron con nombre y canal propios. En esta pieza el ShinKu de la ficha es el de `Harrys-HQ/ShinKu` en la 2.8.16 estable del 31 de diciembre de 2026; ninguna otra dirección hereda ese dato por compartir nombre visible o descripción heredada en los metadatos.

Con Tachiyomi ocurre lo contrario y también debe decirse con precisión: su ficha no afirma estado alguno de proyecto porque su dirección no resolvió. Lo que el expediente conserva es la cadena de sustitución documentada en portadas —Mihon como antiguo Tachiyomi, TachiyomiAZ y TachiyomiSY enlazados por distintivos de grafo, Komikku y ShinKu declarados sobre SY— y el registro fechado del 404. Si la ruta reaparece con una nota fechada del propietario, la ficha se reescribe entera; si se confirma retirada, el 404 se conserva como antecedente. Ninguna de las dos cosas se anticipa en el texto público.

### Cómo leer las señales sin inflarlas

- Una licencia en la raíz describe el código de ese repositorio y, en casos como TachiyomiAZ o komi-kun, ni siquiera cubre todo el árbol con la misma regla; no audita paquetes ni autoriza contenido.
- Una release fechada prueba publicación, no rendimiento: la cadencia de ShinKu y de los renombrados de Komikku dice actividad en diciembre, no calidad medida en equipos ajenos.
- Un distintivo de bifurcación prueba el botón de fork visible en la página, no la intención posterior: la mayoría de los cientos de forks de SY y Komikku son copias sin mantenimiento distinguible.
- Una declaración de README —base SY, compatibilidad de respaldos, funciones de inteligencia artificial— es fuente primaria de intención; se cita atribuida y fechada, no se convierte en constatación independiente.
- Una ruta en 404 prueba que no resolvió ese día; no prueba por sí sola retirada, renombrado ni privatización.

### Registro mínimo para una nota comunitaria

Fecha y hora local; dirección del repositorio; release, tag o commit visible; canal del paquete; modelo y versión de Android; tarea exacta ejecutada; permiso concedido; origen local o remoto del medio; resultado literal; repetición realizada; y dato que quedó fuera de la prueba. Con esos once campos, un reporte sobre cualquier eslabón de la cadena se puede contrastar sin pedir confianza a quien lo lee. Sin ellos, «funciona» y «no funciona» son adjetivos sin expediente.

### Matriz de salida de la prueba

| Lo observado | Lo que se puede decir | Lo que no se desprende |
|---|---|---|
| Una obra local se abre en una versión concreta | Ese archivo, en ese equipo y esa versión, se abrió | Que otra fuente, otro formato u otro teléfono se comporte igual |
| El canal estable publica una versión nueva | El proyecto mantiene cadencia en esa fecha | Que sea estable en el sentido de ausencia de fallos |
| Un respaldo se restaura entre dos versiones | Esos dos formatos concretos conversan | Que toda la cadena restaure respaldos ajenos |
| La portada declara base en SY | El proyecto declara esa ascendencia | Que la organización madre lo respalde o lo haya auditado |

## 🧾 Lo que se probó

### 🧪 Lo que se probó

Las comprobaciones de esta pieza fueron documentales y se ejecutaron el 31 de diciembre de 2026 contra fuentes en vivo, en este orden. Primero, identidad del repositorio de trabajo: `git log`, `git status` y `git rev-parse HEAD` confirmaron que el trabajo partía del commit 27402f07a2248ddd66ae1230952a1d0250d97aab en la rama main, y la consulta a los dos remotos configurados devolvió ese mismo hash en `HEAD` en ambos casos; no existía ningún archivo `24-*` previo en `publicaciones/`. Segundo, lectura previa completa: el molde de la casa, la Publicación 17 en lo relativo a ShinKu, la Publicación 22 en su tronco Mihon y su rama SY/Komikku, la Publicación 23 como modelo de forma y de auditoría de forks, y la regla Feynman citada en el informe de entrega.

Tercero, barrido en vivo de cada proyecto. La API pública de GitHub devolvió error 403 por límite de consultas en el primer intento, así que los datos se cerraron con fuentes equivalentes y el límite queda declarado: páginas públicas con distintivos, contadores y estado de archivo; flujos atom de releases y de confirmaciones de ShinKu, TachiyomiSY y su preview, Komikku y su preview, Mihon y el suyo, y de cada renombrado fichado; lectura cruda de README y LICENSE de los proyectos con ficha; y comprobación HTTP de las direcciones citadas, con 200 en los repositorios fichados y 404 en las tres rutas muertas. Cuarto, evidencia de parentesco: distintivos de bifurcación visibles en TachiyomiSY desde TachiyomiAZ y en TachiyomiAZ desde TachiyomiEH, declaraciones literales de base en Komikku, ShinKu, MihonSY, komi-kun e Yomihon, y páginas de bifurcaciones con 6 copias en ShinKu y cientos en SY y Komikku, de las que solo se ficharon entregas distinguibles. Quinto, compatibilidad declarada: suelos de Android en portadas, ausencia de esa cifra en el README de ShinKu consultado, frase de migración de su manual frente al aviso de retirada de Mihon v0.21.3, y notas de ShinKu 2.8.16 y 2.8.17-preview.1.

No se ejecutó ninguna compilación de aplicación, ninguna instalación de APK y ninguna lectura, migración ni traducción en dispositivo. No se verificó la firma de paquete alguno, no se inspeccionó ninguna extensión individual y no se accedió a servicio de lectura alguno. Cada afirmación de funcionamiento de esta pieza procede, atribuida y fechada, de la documentación pública de su proyecto.

## ⚖️ Veredicto

**Qué se puede afirmar al 31 de diciembre de 2026:** ShinKu es un lector Android de manga, cómic e imagen activo y sin archivar, en su estable 2.8.16 del 31 de diciembre de 2026 bajo Apache-2.0, declarado en su README como bifurcación moderna de la base TachiyomiSY sobre Mihon, el antiguo Tachiyomi, con preview 2.8.17-preview.1 el mismo día y mantenimiento concentrado en un equipo pequeño cuyos nombres públicos constan en su portada. Su cadena está documentada eslabón por eslabón: Tachiyomi retirado con dirección en 404, Mihon como tronco sucesor, TachiyomiAZ y TachiyomiSY enlazados por bifurcaciones en el grafo, Komikku como derivación declarada de publicación frecuente, y renombrados en las tres ramas con entregas fechadas en diciembre y licencias no siempre idénticas a su madre. El tronco anunció el fin del respaldo antiguo tras la v0.21.3 y ShinKu declara compatibilidad plena de ese formato: tensión que ninguna lectura documental dirime sin una restauración presenciada.

**Qué queda como hipótesis razonable:** que las funciones anunciadas de ShinKu rindan en un teléfono concreto conforme a su README y sus notas; solo una prueba en ese equipo lo cierra. **Qué no se sabe:** el comportamiento real de ninguna versión en ningún dispositivo, la firma de los paquetes, el suelo de Android declarado para ShinKu en sus releases al no constar en el README consultado, la causa exacta de los tres 404, el contenido de cada extensión y servicio destino, y qué parte de la actividad de un solo día en los renombrados pequeños se sostendrá en 2027.

Para quien decide hoy: ShinKu es recomendable como prueba acotada en el perfil descrito en la sección de criterios, con canal oficial, respaldo previo y funciones externas activadas solo si se entienden. Para quien no cumple esas condiciones, los parientes activos de esta misma tabla ofrecen respuestas por calendario y por alcance —tronco sobrio, base SY histórica o convergencia de publicación frecuente— sin necesidad de forzar al protagonista a un trabajo que no es el suyo.

## 🕳️ Huecos declarados

- **Sin prueba en dispositivo ni builds.** No se compiló ni se instaló ninguna aplicación de la cadena; toda afirmación de funcionamiento procede de la documentación pública de cada proyecto, atribuida y fechada.
- **Límite de la API de GitHub al corte.** El primer barrido por la API pública devolvió 403 por cuota excedida para la dirección de salida, así que contadores, estados y parentescos de grafo se cerraron con páginas públicas, flujos atom y lectura cruda. Los datos obtenidos por esa vía quedan declarados en cada ficha; ninguno se sustituyó por memoria.
- **Suelo de Android de ShinKu no localizado.** El README consultado el 31 de diciembre de 2026 no publica la cifra de versión mínima en el texto revisado, a diferencia de Mihon, TachiyomiSY, Komikku, MihonSY e Yomihon. No se hereda del tronco por parentesco: debe leerse en la release exacta antes de descargar en un equipo concreto.
- **Tres rutas en 404 sin causa cerrada.** `tachiyomiorg/tachiyomi`, `KomikkuApp/komikku` y la dirección antigua del crédito a Neko devolvieron error el día del corte. La consulta prueba que no resuelven ese día, no si fueron retiradas, renombradas o hechas privadas, y esta guía no afirma ninguna de las tres causas.
- **Resto de forks en grafo.** ShinKu marcaba 6 bifurcaciones en cabecera y solo dos se ficharon por actividad distinguible; TachiyomiSY y Komikku sumaban cientos en los resultados consultados y solo se ficharon los renombrados con entrega fechada. Los demás quedan contados como señal de interés, sin evaluación individual.
- **Privacidad de las funciones conectadas.** Qué datos envían la búsqueda inteligente, la traducción y la sincronización de ShinKu a cada servicio enumerado en su manual, y qué retiene cada uno, no se midió ni consta en las fuentes consultadas más allá de las declaraciones del proyecto.
- **Compatibilidad cruzada sin probar.** Restauración de respaldos entre eslabones, funcionamiento de una misma extensión en clientes distintos y lectura de las descargas entre canales son preguntas de dispositivo que esta revisión documental no resolvió, incluida la tensión entre la frase de migración de ShinKu y el aviso de retirada del tronco.

## 🔁 Actualización y vigencia

Corte documental: 31 de diciembre de 2026, hora local del entorno de trabajo. Los datos de esta pieza caducan por capas: los contadores de estrellas y los push cambian a diario; las versiones estables de ShinKu, Komikku y sus renombrados cambian en semanas; la retirada de formatos anunciada por Mihon para versiones posteriores a la v0.21.3 y el estado de las rutas muertas cambian en meses. Antes de una instalación o de una recomendación concreta hay que reabrir la ficha oficial de cada proyecto, registrar versión, fecha y licencia de ese día, y sustituir el dato nuevo en la copia que se comparta, sin reutilizar las cifras de esta publicación como si fueran de hoy.

La próxima revisión de esta familia debería ocurrir cuando cambie cualquiera de estos hechos: la llegada de la final 2.8.17 de ShinKu tras su preview de fin de año, una nueva estable de TachiyomiSY tras la de julio de 2026, la versión de Mihon que retire el respaldo antiguo, un cambio de estado en Komikku o en sus renombrados fichados, o la resurrección verificable de alguna de las tres rutas en 404. Esta publicación no promete avisos automáticos de esos cambios: la vigencia se defiende reabriendo las fuentes, que es exactamente el procedimiento con el que nació.

## ❓ Preguntas frecuentes

**1. ¿ShinKu es un fork en el grafo de TachiyomiSY o una derivación declarada?**
Al corte es una derivación declarada: su README dice literalmente que es una bifurcación moderna de la base SY, a su vez construida sobre Mihon, y su descripción repite ese linaje. En la página consultada no apareció el distintivo de bifurcación en el grafo, y el límite de la API impidió cerrar ese campo por la vía habitual, así que la guía sostiene el parentesco por la declaración y declara el límite.

**2. ¿Sigue existiendo el repositorio original de Tachiyomi?**
La dirección `tachiyomiorg/tachiyomi` devolvió error 404 el 31 de diciembre de 2026, mientras la organización que la alojó siguió resolviendo con otros repositorios. La consulta no distingue entre retirada, renombrado o cambio a privado, pero sí prueba que esa ruta no sirvió ese día para descargar ni verificar nada.

**3. ¿La dirección KomikkuApp/komikku es el proyecto Komikku vigente?**
No según el barrido del corte: esa dirección devolvió 404 y el proyecto resolvió bajo el propietario `komikku-app` en minúsculas, con su v1.14.3 del 28 de diciembre de 2026. Copiar una dirección de memoria sin abrirla es exactamente el error que esta pieza documenta en dos casos.

**4. ¿Cuál es la diferencia de calendario entre TachiyomiSY y Komikku?**
Ambos comparten base declarada, licencia Apache-2.0 y suelo de Android 8.0 o superior en sus portadas. TachiyomiSY mantiene su última estable visible en julio de 2026 con código activo en diciembre y desarrollo en canales preview; Komikku publicó su estable v1.14.3 el 28 de diciembre tras la del día 5 del mismo mes, con preview paralelo.

**5. ¿La 2.8.16 de ShinKu es estable o es una beta?**
La página de releases la presenta como estable y abre el mismo día la pre-release 2.8.17-preview.1 de la serie siguiente, con la advertencia de que el registro estable permanece en la 2.8.16 hasta la final. Estable y preview conviven en el mismo repositorio con etiquetas distintas.

**6. ¿Puedo restaurar mi respaldo antiguo de SY o de Mihon en ShinKu?**
El manual de ShinKu declara que sí, con el archivo `.tachibk` en los ajustes de datos. El tronco Mihon, en cambio, anunció que su v0.21.3 sería la última mayor con ese respaldo antiguo. Ambas frases son declaraciones fechadas de sus proyectos; la respuesta segura exige restaurar una copia pequeña en la versión exacta de destino antes de mover la biblioteca.

**7. ¿Qué Android necesita ShinKu?**
No consta en el README consultado al corte. Mihon, TachiyomiSY, Komikku, MihonSY e Yomihon declaran Android 8.0 o superior en sus portadas, pero esa cifra no se hereda por parentesco: hay que leer el suelo declarado en la página de la release que vayas a instalar.

**8. ¿Las extensiones de un eslabón sirven en otro?**
No se puede afirmar sin comprobarlo en ese cliente y esa versión. La familia comparte el modelo de la aplicación con paquetes externos e índices aparte, y TachiyomiSY añade fuentes internas y delegadas según su lista, pero cada paquete, cada sitio y cada cuenta son capas con responsables distintos.

**9. ¿ShinKu obliga a usar inteligencia artificial con clave externa?**
Su manual describe un paso de instalación para activar la búsqueda inteligente introduciendo una clave propia de un servicio de inteligencia artificial, y enumera motores compatibles para la traducción. La lectura local no se presenta en ese manual como dependiente de esa clave, pero qué datos sale cada función conectada no lo midió esta revisión documental.

**10. ¿Puedo borrar mi aplicación actual después de migrar a ShinKu?**
No antes de la comprobación en pequeño: copia desde el origen guardada fuera de ambas aplicaciones, restauración presenciada en el destino con versiones anotadas, y lectura de una serie completa en el destino. El parentesco entre aplicaciones no restaura nada por sí solo, y la retirada de formatos del tronco hace ese orden todavía más importante.

## 🔗 Enlaces

- ShinKu: https://github.com/Harrys-HQ/ShinKu
- ShinKu, releases: https://github.com/Harrys-HQ/ShinKu/releases
- ShinKu, licencia: https://github.com/Harrys-HQ/ShinKu/blob/main/LICENSE
- Fork de ShinKu en chino: https://github.com/wyyqdg/ShinKu
- Fork de ShinKu con nombre de propietario: https://github.com/Alex17273747576777/ShinKu
- Tachiyomi, ruta sin resolver al corte: https://github.com/tachiyomiorg/tachiyomi
- Organización tachiyomiorg: https://github.com/tachiyomiorg
- Ruta KomikkuApp sin resolver al corte: https://github.com/KomikkuApp/komikku
- Crédito Neko en ruta antigua sin resolver: https://github.com/nekomanga/Neko
- Neko en su organización vigente al corte: https://github.com/nekomangaorg/Neko
- Mihon: https://github.com/mihonapp/mihon
- Mihon, releases: https://github.com/mihonapp/mihon/releases
- Mihon, licencia: https://github.com/mihonapp/mihon/blob/main/LICENSE
- Mihon Preview, releases: https://github.com/mihonapp/mihon-preview/releases
- TachiyomiAZ: https://github.com/az4521/TachiyomiAZ
- TachiyomiAZ, releases: https://github.com/az4521/TachiyomiAZ/releases
- TachiyomiAZ, licencia: https://github.com/az4521/TachiyomiAZ/blob/master/LICENSE
- TachiyomiSY: https://github.com/jobobby04/TachiyomiSY
- TachiyomiSY, releases: https://github.com/jobobby04/TachiyomiSY/releases
- TachiyomiSY, licencia: https://github.com/jobobby04/TachiyomiSY/blob/master/LICENSE
- TachiyomiSY Preview, releases: https://github.com/jobobby04/TachiyomiSYPreview/releases
- Komikku: https://github.com/komikku-app/komikku
- Komikku, releases: https://github.com/komikku-app/komikku/releases
- Komikku, licencia: https://github.com/komikku-app/komikku/blob/master/LICENSE
- Komikku Preview, releases: https://github.com/komikku-app/komikku-preview/releases
- Hyoukan: https://github.com/PineappleTwilight/hyoukan
- Garasu: https://github.com/avikshith2609/Garasu
- komi-kun: https://github.com/komi-kun/komi-kun
- Yomira: https://github.com/MathisVerstrepen/Yomira
- Nessu: https://github.com/churchesyt/Nessu
- Chai: https://github.com/Smol-Ame/Chai
- Fork de TachiyomiSY con presencia en Discord: https://github.com/jeryjs/TachiyomiSY-with-discord-RPC
- Faxyomi: https://github.com/Fiaxpico/Faxyomi
- MihonSY: https://github.com/ruzhe85/MihonSY
- Yomihon: https://github.com/yomihon/yomihon
- Rama J2K detenida: https://github.com/cuong-tran/tachiyomiJ2K

😄 **Meme de la casa**

—Llegué buscando un lector para mi manga.
—Volviste con una cadena de parentesco, tres rutas muertas y un respaldo antiguo. Bienvenido a la familia.

La Bandita informa a partir de fuentes fechadas.

Remate propio: quien sabe qué base sostiene su lector y qué formato guarda su copia ya ha empezado a decidir mejor que quien solo mira el icono.

**Nota del corte — 31 de diciembre de 2026:** versiones, estados, licencias y contadores se revisaron en las fuentes enlazadas en esa fecha; ningún dato certifica su vigencia posterior.

### Caso de evaluación: Manga local con ShinKu

Si tu caso es leer archivos propios, descarga solo desde releases, confirma en esa release variante y suelo declarados, y abre un archivo pequeño antes de mover biblioteca alguna. Anota controles, modos de lectura y qué ocurrió al cerrar sin guardar: ese resultado describe tu escenario, no todas las obras ni todos los teléfonos.

### Caso de evaluación: ShinKu frente a Komikku y TachiyomiSY

Compara primero lo documental: canal oficial con etiqueta y fecha, calendario de estables, suelo de Android y licencia. Komikku cerró diciembre con estable y preview; TachiyomiSY, con estable de julio y código vivo; ShinKu, con estable y siguiente preview el mismo día. Después decide con prueba pequeña y respaldo restaurable.

### Caso de evaluación: Migrar con respaldo antiguo

No borres el origen para «probar suerte». Guarda una copia, anota versión de origen y comprueba qué formato declara aceptar la versión de destino. ShinKu declara compatibilidad plena del archivo antiguo y el tronco anunció su retirada tras la v0.21.3: la migración segura se hace con puente comprobado en pequeño, no con fe en el parentesco.

### Caso de evaluación: Activar búsqueda inteligente y traducción

Hazlo como segunda prueba separada de la lectura local, con clave creada para la evaluación si el servicio lo permite. Anota qué datos declaras entregar antes de conceder el permiso: una página traducida con acierto no valida el capítulo entero, ni el servicio que la procesó, ni la retención en disco.

### Caso de evaluación: Licencias distintas en la misma familia

Si vas a modificar o publicar una versión propia, detente en la licencia de cada eslabón: Apache-2.0 en ShinKu, Komikku, TachiyomiSY y Mihon; excepción iOS en TachiyomiAZ; distribución GPL-3.0-or-later en komi-kun con archivos heredados Apache-2.0 según su texto. Lee el LICENSE del repositorio exacto y conserva los créditos acreditados en las portadas.

### Caso de evaluación: Renombrados con entrega el día del corte

Una entrega fechada el 31 de diciembre de 2026 prueba publicación ese día, no una trayectoria: registra tipo de entrega —estable, numerada o nightly—, licencia de la distribución y canal de desarrollo de cada renombrado, y conserva intacto tu respaldo de origen hasta completar la prueba pequeña.

### Caso de evaluación: Fuentes externas y repositorio de extensiones

Añadir un repositorio o un seguidor externo es añadir un índice y una conexión, no un aval. Copia la dirección desde la documentación oficial, revisa paquete, mantenedor y dominio, y concede solo los permisos que la tarea exige. Si un origen pide credenciales o instalar otro paquete sin explicación atribuible, detente.

### Caso de evaluación: Recomendar a otra persona

Entrega el paquete completo: dirección exacta, versión y fecha, canal, suelo de Android declarado en esa release, licencia y resultado literal de tu prueba pequeña con lo que quedó fuera. Sin ese sobre, «ShinKu» puede señalar tres cosas distintas en tres teléfonos.

### Lente de decisión: Evidencia frente a portada

Un README describe intenciones; una nota de release, cambios publicados; una ficha fechada, un corte. Ninguno equivale a una prueba en tu dispositivo: cuando una afirmación importe, trátala como pregunta pendiente hasta ejecutarla con modelo, versión y fecha anotados.

### Lente de decisión: Parent en grafo frente a declaración

Antes de afirmar que un proyecto «viene de» otro, busca el distintivo de bifurcación visible y la frase del README que declara la base. Si solo existe la segunda —como en Komikku y ShinKu respecto a SY—, dilo así; si solo hay parecido de nombre, dilo también.

### Lente de decisión: Estable, preview y nightly

No son tres nombres de lo mismo: ShinKu publica preview y estable en el mismo repositorio reteniendo el registro estable hasta la final; Komikku y TachiyomiSY separan el desarrollo en repositorios propios; varios renombrados publican nightly el día del corte. La primera prueba elige siempre el estable.

## Cobertura de formatos de lectura y video: manga, manhwa, manhua, doujinshi, comics, novelas ligeras, novelas visuales, anime, donghua, series, películas, doramas, +18 (animado y real)

Esta pieza **cuenta paquetes en español por sede, no formatos**: el índice de cada sede declara idioma (o nombre de idioma), no el formato de la obra. La distinción de formato se anota **solo cuando el propio índice o el nombre del paquete/fuente la declaran**, con la misma vara que el tipo de fuente: es una anotación de esta casa, no una certificación.

| Categoría | ¿Qué cubre en esta pieza? | Dónde se ficha | Nota metodológica |
|---|---|---|---|
| **Manga** | Obras de historieta japonesa (shonen, seinen, shojo, josei, kodomo, 4-koma, etc.) | Tabla manga (público, META, PRIVADA) | Formato genérico del catálogo; se anota **(manga)** solo cuando el nombre del paquete lo sugiere o el índice lo declara. |
| **Manhwa** | Historieta coreana (webtoon vertical, formato tradicional) | No declarado por ningún paquete en español al corte | Hueco: ningún paquete de la pieza declara *manhwa* en su nombre ni en `language`. Quien lo busque debe revisar la lista de fuentes de cada paquete. |
| **Manhua** | Historieta china | SamuraiScan (`manhuaonline`) | Único caso con **(manhua)** explícito en el nombre del paquete. |
| **Doujinshi** | Comics de aficionados, obras derivadas, fan-works (incl. adulto) | E-Hentai, Hitomi (sede menor Cursed) | Anotado **(doujinshi)** + contenido adulto declarado. No certifica autoría ni legalidad. |
| **Comics** | Cómics occidentales, indie, formato página | Mangas Sin Censura, Lector Hentai, orígenes MangaDex | Sin declarar salvo lo que diga el índice; **doujinshi son comics de aficionados** por definición. |
| **Novelas ligeras (LN)** | Texto fluido con ilustraciones, típicamente serializado | Tabla novelas (público, META, PRIVADA) | Índice LNReader no declara formato por plugin; se infiere del nombre del plugin. |
| **Novelas visuales (VN)** | Texto + imágenes + decisiones (ren'ai, ADV, NVL) | No hay plugins específicos declarados en español | Hueco: ningún plugin de novela declara *visual novel* en su identificador. |
| **Anime** | Animación japonesa (TV, OVA, ONA, película, especial) | Tabla anime (público, META, PRIVADA) | 45 paquetes dedicados `.es.` en Project Nox; formato implícito en `animeextension`. |
| **Donghua** | Animación china | MundoDonghua | Anotado **(fansub)** por ser animación; índice no distingue donghua vs anime. |
| **Series / Películas** | Video live-action, cine, TV general | Cine24h, CineCalidad, Cuevana, PelisPlusHD, etc. | Anotados **(agregador)** por ser video no-animado genérico. |
| **Doramas** | Drama live-action asiático (K-drama, J-drama, C-drama) | AsiaLiveAction, Doramasflix, Doramasyt, EnNovelas, Pandrama | Anotados **(agregador)**; no hay fansub dedicado en la pieza. |
| **+18 Animado** | Hentai, ecchi, animación adulta | Hentaijk, Hentaila, HentaiTk, Samato's Den, TioanimeH, VeoHentai | Anotados **(fansub)** + contenido adulto declarado. |
| **+18 Real** | Video adulto live-action | LocoPelis, MhdFlix, Latanime (parcial) | Anotados **(agregador)** + contenido adulto declarado. |

**Principios de esta casa:**
1. **Formato ≠ procedencia ≠ autorización.** La anotación de formato (ej. *manhua*) no certifica la región de la obra ni su licencia. Un paquete puede traer manhua chino traducido por un fansub español y publicarse en una sede sin licencia.
2. **Evidencia del índice.** Solo se anota lo que el índice declara (`language`, nombre de paquete, `content_type` si existe) o lo que el nombre del paquete/fuente hace explícito. La ausencia es un **hueco declarado**, no una afirmación negativa.
3. **Separación de columnas.** El formato se anota aparte del **tipo de fuente** (oficial/fansub/scanlation/agregador) y del **contenido adulto**, porque cada pregunta tiene su propia evidencia en el índice.
4. **Manhwa pendiente.** Al corte, **ningún paquete en español declara *manhwa* ni *webtoon coreano***. Quien lo busque debe inspeccionar la lista de fuentes de cada paquete o recurrir a lectores especializados (ej. Neko para MangaDex, que sí trae manhwa).
5. **Novelas visuales.** El catálogo LNReader no distingue LN de VN en sus plugins; se ficha todo como novela ligera salvo que el nombre del plugin declare *visual novel* (ninguno lo hace hoy).

## Censo del Proyecto Nox — Extensiones en español

**Corte:** 1 de enero de 2027, 07:45 AST · **Fuentes:** índices del día de ProjectNox-org (manga-extensoes, anime-extensoes, novel-extensoes).

### Resumen global
- Total en español, todos los índices de ProjectNox-org: manga **152** + anime **45** + novela **25** = **222**.
- Dedicadas (.es.): manga 143, anime 45, novela 25 → **213**
- Alcance general (.all.): manga 9, anime 0, novela 0 → **9**
- Adulto (nsfw=1): manga 37, anime 10, novela 0 → **47**
- Versiones: manga 1.6.0 a 1.6.9 · anime 16.115 a 16.86 · novela 1.0.0 a 2.5.0
- Idiomas de fuentes manga: es (155), en (7), pt-BR (5), fr (2), tr (1), ru (1), de (1), th (1). Anime: es (46). Novelas: Español (25).
- Fuentes por entrada (manga): mínimo 1, máximo 5, media 1.1.

Ver detalle completo por extensión en `25-censo-project-nox-espanol.md`.
