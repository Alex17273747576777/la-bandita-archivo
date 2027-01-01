# Publicación 19 — Archivo privado · Audio personal en Android: streaming, archivos, servidor propio y podcasts

La Bandita · 31 de diciembre de 2026

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Catálogos remotos: Metrolist y SimpMusic
├── OuterTune: estado declarado y lectura de forks
├── Archivos locales: Auxio y la biblioteca propia
├── Servidor de casa: Finamp y Jellyfin
├── Vídeo, audio y NewPipe
├── Podcasts y radio: RSS, episodios y emisiones
├── Elegir sin confundir servicio, cliente y catálogo
├── Privacidad, licencias y copias
├── Lo que se probó, veredicto y vigencia
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

Escuchar audio en Android puede significar cuatro cosas distintas: pedir canciones a un catálogo remoto, reproducir archivos que ya tienes, conectarte a una biblioteca que sirves desde casa o seguir episodios y emisiones. Un cliente es la aplicación que presenta controles y consulta una fuente; no siempre es dueño del catálogo, del archivo ni del servidor. Esa diferencia ayuda a escoger sin confundir “tiene reproductor” con “tiene música disponible”.

El corte de esta guía es el 31 de diciembre de 2026. Revisamos páginas oficiales, repositorios, releases, documentación y licencias disponibles en esa fecha. Metrolist muestra la release 14.2.1 del 26 de diciembre; SimpMusic identifica 2.9.0 entre sus cambios de diciembre; Finamp publicó 1.1.0 el 25 de diciembre bajo MPL-2.0 y su proyecto ya vive en la organización `finamp-app`; el mantenedor de OuterTune anunció el 1 de febrero que la app de YouTube Music no seguía en desarrollo activo sin que alguien asumiera el mantenimiento; NewPipe muestra 0.29.4 del 30 de diciembre y advierte que esa versión aún no resuelve los problemas de reproducción de YouTube. Los estados describen lo que publican sus proyectos, no pruebas nuestras.

La guía sirve para elegir una ruta inicial, revisar procedencia, entender qué se conserva si el servicio cambia y reducir sorpresas con datos, red o actualizaciones. No promete que una fuente remota esté disponible mañana, que cada estación mantenga su URL, que una app reproduzca todos los formatos ni que un teléfono concreto sostenga una biblioteca casera.

No instalamos APK, no compilamos, no medimos audio ni hicimos pruebas en dispositivo. El análisis es documental y estático. La música, episodios y transmisiones se mencionan como categorías; no enlazamos ni reproducimos grabaciones protegidas.

## Cuatro caminos para escuchar

### 1. Catálogo remoto

La aplicación consulta un servicio que mantiene índices y entrega audio por red. Metrolist y SimpMusic se presentan como clientes de YouTube Music. El servidor, sus reglas, su API, la cuenta, el país y la conexión influyen en lo que aparece y en si se puede escuchar. Un cliente independiente no convierte el catálogo en una colección propia ni asegura continuidad cuando el servicio cambia.

La lista de favoritos de un cliente puede ser solo una lista local de identificadores. Puede depender de una cuenta remota, de un identificador interno o de la capacidad de resolver cada tema en otro momento. Antes de usarla como archivo, comprueba si el proyecto documenta una exportación legible y si esa exportación contiene audio, metadatos o únicamente referencias. No des por sentado que una copia de la base de datos conserva los derechos o los medios.

### 2. Archivos locales

Un reproductor local indexa archivos guardados en el teléfono, una tarjeta o una carpeta compartida. El lector controla de dónde proceden, qué copia mantiene y qué metadatos incorpora. La app puede organizar artistas, álbumes, géneros y listas, pero esas etiquetas no son garantía de que el archivo esté completo o de que la portada embebida sea correcta.

Auxio se orienta a bibliotecas locales en Android. La ficha del repositorio permite revisar funciones, versiones y licencia del código; la reproducción real depende de los formatos, etiquetas, almacenamiento, Android y del propio archivo. Si una app no encuentra una carpeta, primero confirma permisos y ubicación; no muevas la única copia ni conviertas todo el archivo para resolver un problema de índice.

### 3. Servidor propio

En esta ruta, un servidor administra o publica la biblioteca y el teléfono usa un cliente. Finamp es un cliente de música para Jellyfin. El servidor puede estar en una computadora, NAS u otro equipo que el dueño administra. Para que funcione fuera de casa hay que resolver acceso remoto, certificados, cuentas, actualizaciones y copias; instalar la app móvil no crea el servidor ni hace pública la música automáticamente.

Una biblioteca propia puede reducir dependencia de un único cliente, pero agrega tareas: mantener el servidor encendido, vigilar espacio, respaldar la base y comprobar que el acceso remoto no exponga más de lo esperado. Si se configura una URL pública, usar contraseña robusta y TLS no reemplaza actualizar el servidor ni limitar usuarios. La guía oficial del servidor y la guía del cliente son las referencias pertinentes para cada lado.

### 4. Podcasts, radio y emisiones

Muchos podcasts se distribuyen como un feed RSS con metadatos y enlaces a episodios. Una aplicación puede recordar suscripciones y progreso, pero no es la dueña de todos los archivos enlazados. Si el sitio cambia de dominio o deja de alojar un episodio, la app puede conservar el título sin poder recuperar el audio. La exportación de suscripciones es una forma práctica de reducir esa pérdida.

La radio por internet usa direcciones y formatos que cada estación publica. La URL puede cambiar, expirar o permitir solo una cantidad de conexiones. Un directorio comunitario de estaciones y una emisora son fuentes diferentes: comprueba que el dominio corresponda a la estación y no introduzcas credenciales en una página de terceros para “desbloquear” una señal. Esta publicación no verifica ni cataloga emisoras particulares.

## Catálogos remotos: Metrolist y SimpMusic

### Metrolist: nueva release y canales

La página oficial de releases muestra 14.2.1 como última release observada, publicada el 26 de diciembre de 2026. Sus notas describen ajustes de reproducción, sincronización de biblioteca y listas, controles en dispositivos conectados, además de una función Mix marcada beta. Esas notas son el registro del equipo: no son un ensayo independiente y no demuestran que cada función esté disponible en todo sistema listado.

El repositorio mantiene licencia GPL-3.0. El proyecto publica instaladores o artefactos para distintos entornos, pero el nombre de un archivo y la lista de plataformas no reemplazan verificar el artefacto exacto y su firma. Las instrucciones vigentes explican canales y paquetes; las releases estables y las nocturnas no son equivalentes. Para el teléfono de uso diario, comprueba si el paquete que vas a bajar es estable o preliminar, cuál es la fuente y cómo se verifica su identidad.

No se debe leer “release reciente” como “servicio garantizado”. El catálogo remoto puede responder de forma distinta por país, cuenta o cambios del servicio. Si la reproducción falla, separa las preguntas: ¿abre la app?, ¿resuelve la búsqueda?, ¿carga carátulas?, ¿empieza una pista?, ¿se interrumpe después? Un error específico ayuda a diagnosticar; “la música no funciona” mezcla red, servicio, cuenta, app y archivo.

**Metrolist** · https://github.com/MetrolistGroup/Metrolist · release 14.2.1, publicada 26-dic-2026; verificada 31-dic-2026 · estado: proyecto con release reciente; la página también publica canal nightly/pre-release · push: la release registra el artefacto el 26-dic-2026; no se atribuye esa fecha al último commit general · licencia del repositorio: GNU GPL-3.0, según `LICENSE` · descripción oficial: cliente de YouTube Music · documentación nueva relacionada: instalación y canales de publicación del propio proyecto · nota: no se probaron cuentas, playback ni la disponibilidad regional de YouTube Music.

### SimpMusic: cambios recientes y licencia con condiciones adicionales

El repositorio oficial describe SimpMusic como app multiplataforma que usa YouTube Music como backend. La documentación consultada identifica 2.9.0 en el changelog actual y las notas de diciembre incluyen una opción de “solo música descargada”. El README también advierte que la app sigue en etapa beta y que, por depender de YouTube Music, pueden ocurrir errores de reproducción. El cierre de una tarea o su mención en una nota no garantiza que el comportamiento satisfaga toda configuración; tampoco significa que el audio pase a ser independiente del servicio cuando la app vuelve a conectarse.

La licencia declarada es GPL-3.0 con condiciones adicionales en la sección 7 del archivo del proyecto. Entre ellas, la página pide mantener avisos, atribución y diferenciación de marca para trabajos derivados; la licencia del código no concede permiso para usar el nombre o logo como si fueran propios. Quien solo instala no necesita resolver una redistribución, pero sí puede distinguir código abierto de derechos sobre marcas, servicios y contenidos.

La ficha de un repositorio de cliente no acredita que un proveedor remoto autorice todas las formas de acceso. No inferimos una conclusión legal a partir de que el código sea público. El estado del backend depende de los sistemas externos y puede cambiar sin una release del cliente. Si el catálogo remoto es esencial para una rutina, conserva una alternativa con archivos propios o una fuente oficial independiente.

**SimpMusic** · https://github.com/maxrave-dev/SimpMusic · versión 2.9.0, documentada en cambios y tareas de diciembre de 2026; corte 31-dic-2026 · estado: el README declara etapa beta; el repo registra actividad en diciembre, sin promesa de continuidad · push: actividad observada en diciembre; no se fija un último push como cifra estable · licencia: GPL-3.0 con términos adicionales en sección 7, según el repositorio · descripción oficial: app de música multiplataforma con backend YouTube Music · recurso nuevo: README, releases y archivo de licencia del proyecto · nota: no se validaron servicios externos, APIs, cuentas ni reproducción.

### Una comparación que no convierte popularidad en compatibilidad

Para comparar dos clientes, apunta el mismo caso de uso y las mismas condiciones. Por ejemplo: búsqueda de un artista, cola de cinco pistas, salto a la siguiente, restauración de biblioteca después de reiniciar y exportación de una lista. Un número de estrellas no responde si la app funciona con tu cuenta, si el catálogo está disponible donde vives o si tu teléfono conserva la sesión.

Anota por separado: fuente de audio, cuenta requerida, conexión necesaria, listas exportables, reproducción local, sincronización remota, canales de actualización y licencia. Si el repositorio es público pero la descripción de una dependencia no explica su origen, ese punto queda pendiente. Si el changelog dice que una función se añadió, queda verificada como una afirmación del proyecto, no como resultado probado aquí.

Haz una prueba reversible si decides probar por tu cuenta: usa una cuenta que puedas recuperar, una lista pequeña, no importes de inmediato una biblioteca entera y conserva un export independiente. Apunta versión, fecha, Android y síntoma. No publiques capturas con correos, identificadores de cuenta ni tokens. Si algo solo funciona con una sesión iniciada, evita compartir un archivo de diagnóstico sin revisar qué contiene.

### YumaPlayer: mezcla declarada de servicios

YumaPlayer describe un modelo híbrido: combina descubrimiento ligado a Spotify, biblioteca de YouTube Music, archivos locales y otras fuentes anunciadas en su README. La release oficial v1.3.0 figura Latest, publicada el 23 de diciembre de 2026, y el changelog se autodescribe como estable. El README del repositorio marca GPL-3.0. “Estable” es la etiqueta del proyecto, no una medición de compatibilidad ni una garantía de las APIs que consulta.

La mezcla de servicios no significa que la app controle esos catálogos o que una cuenta autorice cada forma de acceso. Spotify, YouTube Music, Qobuz y cualquier fuente añadida conservan sus propios términos y pueden cambiar endpoints o permisos. El repositorio declara funciones; esta revisión no inicia sesión, no descarga audio y no verifica las afirmaciones de FLAC, pérdida cero, automatización o privacidad en una build concreta. Si la app pide credenciales, revisa su política y el flujo actual antes de usar una cuenta personal.

**YumaPlayer** · https://github.com/MuwMx/YumaPlayer · release v1.3.0, publicada 23-dic-2026 y marcada Latest; corte 31-dic-2026 · estado: el changelog del proyecto la presenta como estable · push: se cita la fecha de release, no último commit general · licencia: GPL-3.0, según repositorio · descripción oficial: app Android híbrida con funciones de Spotify, YouTube Music y archivos locales · recurso nuevo: README, releases y aviso de privacidad del repo · nota: ninguna fuente, cuenta, calidad lossless ni disponibilidad se probó aquí.

## OuterTune: estado declarado y lectura de forks

El 1 de febrero de 2026, quien mantenía OuterTune publicó en la discusión oficial “State of the ‘Tune” que la versión enfocada en YouTube Music no estaba en desarrollo activo, a menos que otra persona quisiera hacerse cargo. La frase describe una decisión comunicada por el proyecto en esa fecha; no prueba que el código se haya borrado ni que ningún fork exista. Tampoco equivale a una declaración de que la app sea maliciosa o que deje de abrir de inmediato.

La distinción entre “se puede descargar”, “hay commits”, “hay releases” y “el equipo declara mantenimiento activo” evita convertir actividad superficial en salud del proyecto. Una página que todavía responde no demuestra soporte. Un fork que usa nombre parecido no hereda automáticamente firma, historial, configuración, datos, licencias de dependencias ni reputación del repositorio original.

Antes de migrar, confirma el propietario, el repo canónico, la relación declarada con el proyecto original, el nombre de paquete, firma, cambios de licencia, método para exportar datos y canal de descarga. No instales un APK que aparece en un issue o comentario sin comprobar quién lo publicó y qué commit produjo el artefacto. Si no hay instrucciones de migración oficiales, conserva tu instalación y exportación hasta confirmar que la nueva ruta recupera tus listas.

En este corte se consultó el estado oficial publicado en febrero y la página oficial de releases. El estado actual de mantenimiento puede cambiar y requiere otra lectura de la discusión o un anuncio mantenido por el proyecto antes de presentar un fork como sucesor. No afirmamos aquí cuál fork será el recomendado ni que haya una transferencia formal.

**OuterTune** · https://github.com/OuterTune/OuterTune · estado declarado por el mantenedor el 1-feb-2026: no desarrollo activo salvo que otra persona asuma mantenimiento; lectura revalidada 31-dic-2026 · release/versión: se consulta la página de releases; no se presenta una versión como recomendación vigente sin confirmar el canal estable al momento de instalar · push: el aviso es una discusión fechada, no un dato de último push · licencia: la licencia del repo debe revisarse en la rama/commit concreto; no se extiende a forks · recurso nuevo: discusión oficial “State of the ‘Tune” · hueco: no se confirma sucesor ni transferencia formal al corte.

## Archivos locales: Auxio y la biblioteca propia

Una biblioteca local es más que una carpeta de canciones. Incluye archivos, etiquetas, listas, portadas, historial, favoritos y, a veces, letras o configuraciones. Si cambias de app, algunos de esos datos pueden migrar y otros no. Antes de borrar nada, comprueba qué formatos exporta la app, si los metadatos están escritos dentro del archivo o guardados en su base interna y qué copia se puede leer sin la app.

Auxio se presenta como reproductor de música local para Android y su README declara GPL-3.0-or-later. La página de releases ofrece cambios y artefactos; el release visible en el corte se debe anotar desde esa página y no inferir por una versión citada en una publicación antigua. Una actualización de interfaz o soporte del sistema no permite deducir que todos los formatos de audio estén cubiertos.

La biblioteca de prueba debe contener copias de pocos archivos autorizados, con etiquetas distintas y un nombre de carpeta no sensible. Observa si la app muestra título, artista, álbum, duración y portada; luego cambia una etiqueta en una copia y vuelve a indexar. Así separas un problema del reproductor de un problema del archivo. Si Android pregunta por acceso a medios, concede solo el permiso necesario y revisa si la app documenta la forma de seleccionar carpetas.

La estructura simple ayuda a cambiar de aplicación: conserva carpetas humanas, evita depender solo de una base opaca, exporta playlists cuando el formato esté documentado y mantén una copia de seguridad. No ordenes todo por fecha o número de pista sin examinar duplicados. Una conversión masiva puede perder etiquetas, carátulas o calidad; guarda el original hasta comparar el resultado.

**Auxio** · https://github.com/OxygenCobalt/Auxio · release v4.1.5, publicada 04-ago-2026; corte 31-dic-2026 · estado: la página oficial la marca Latest en la lectura del corte · push: la fecha corresponde al release, no al último commit general · licencia: GPL-3.0-or-later, según README/licencia del proyecto · descripción oficial: reproductor de música local para Android · recurso nuevo: README, releases y guía de uso del repositorio · nota: no se instaló la app ni se verificaron códecs en dispositivo.

### Copias y etiquetas sin perder el original

Una copia de seguridad útil se prueba: abre un archivo restaurado en otra carpeta y comprueba que no dependa de la ubicación original. Para listas, exporta una pequeña, inspecciona si contiene rutas absolutas, rutas relativas o identificadores de servicio y prueba su importación en una copia de biblioteca. “Exportado” significa que existe un archivo; “recuperable” significa que otra instalación puede leerlo y encuentra los elementos.

Si hay duplicados, compara tamaño, duración, formato y suma criptográfica antes de eliminar. El nombre igual no basta para identificar copias idénticas; dos versiones de una pista pueden compartir nombre con una calidad o edición distinta. Si las etiquetas aparecen mal, primero observa el archivo con una herramienta que lea metadatos y luego decide si corriges la copia o el original.

Mantén una convención sencilla, explica a otra persona dónde está la copia y fecha el respaldo. Si almacenas música familiar o material de trabajo, limita quién tiene acceso. Una nube no es respaldo si sincroniza borrados de inmediato y no tiene historial; un servidor casero tampoco es respaldo si comparte el único disco con la biblioteca.

## Servidor de casa: Finamp y Jellyfin

Finamp ofrece una app para reproducir música desde Jellyfin. El repo actual está bajo `finamp-app/finamp`; el historial oficial de releases explica que el proyecto pasó a una organización nueva. La release 1.1.0 se publicó el 25 de diciembre de 2026. El archivo LICENSE declara Mozilla Public License 2.0. Se cita la dirección vigente del proyecto, no se usa la dirección anterior como ruta recomendada.

La separación importa: Jellyfin administra el servidor y Finamp es un cliente. Una actualización de Finamp no actualiza por sí sola el servidor. La compatibilidad de API, usuarios, bibliotecas y descargas depende de versiones y ajustes concretos. Si el cliente puede descargar para uso sin conexión, revisa cómo se protegen esos archivos y si el borrado de la app los elimina; no trates la caché como copia permanente.

Para acceso dentro de casa, confirma si el teléfono y el servidor comparten red y qué dirección documenta el servidor. Para acceso desde fuera, no abras puertos al tanteo. Lee la documentación oficial de acceso remoto, usa una cuenta separada con los permisos mínimos y verifica certificados. El servidor puede guardar títulos, usuarios, historial y direcciones IP: el administrador responde por el acceso y por la actualización del sistema anfitrión.

El cambio de organización es una mudanza de repositorio, no una garantía automática sobre la firma de cada APK, el paquete instalado o las instrucciones viejas. Comprueba la release del proyecto vigente y compara el canal de instalación. Si el instalador firmado por una tienda y el APK de GitHub no comparten firma, Android puede impedir una actualización encima de la app existente. No desinstales antes de revisar exportación y respaldo.

**Finamp** · https://github.com/finamp-app/finamp · release 1.1.0, publicada 25-dic-2026; corte verificado 31-dic-2026 · estado: proyecto con release estable reciente según su página · push: fecha del release 25-dic; no se declara como último push total · licencia: MPL-2.0, archivo LICENSE · descripción oficial: reproductor de música para Jellyfin · recurso nuevo: releases, documentación de instalación y guía de servidor Jellyfin enlazada abajo · nota: no se levantó servidor ni se probó sincronización o descarga offline.

### Qué conservar si cambia el servidor

La biblioteca que vive en Jellyfin puede tener metadatos de servidor que no están dentro de tus archivos. Conserva originales fuera del servidor y exporta configuración siguiendo la documentación de esa versión. No supongas que la copia de una base por sí sola basta: la estructura de carpetas y las rutas también pueden importar. Una restauración se ensaya en una copia aislada antes de sustituir el servidor real.

Si una app móvil deja de conectar, apunta la versión de ambos extremos, la red usada, la hora aproximada y el mensaje exacto. El problema puede estar en DNS, certificado, proxy, acceso remoto, cuenta, actualización o una caída temporal. No pegues en foros tokens, contraseñas, nombres de usuario personales ni URL que incluyan claves. Comparte solo lo necesario y con datos sensibles borrados.

## Vídeo, audio y NewPipe

NewPipe es un front-end Android de varias fuentes; no es un servicio de música ni almacena por sí mismo un catálogo permanente. Su release oficial 0.29.4 fue publicada el 30 de diciembre de 2026. La nota oficial indica que esa versión no arregla todavía problemas de reproducción de YouTube y que el equipo trabaja en una solución. Esta es una condición relevante del corte y evita recomendarlo como salida fiable para escuchar desde ese servicio hoy.

El README del proyecto explica que NewPipe usa extractores y ofrece vías de instalación. La app y el extractor son piezas relacionadas, pero deben revisarse por separado en código, versión y licencia. El repo de NewPipe declara GPL-3.0-or-later en sus avisos; las dependencias pueden tener sus propias condiciones. El hecho de que el release sea reciente no elimina el estado de fallo que el proyecto advierte explícitamente.

Para probar una fuente, distingue tres resultados: el canal se abre, el listado carga y el audio se mantiene. Un listado que aparece no demuestra que una pista vaya a reproducirse. Si el proyecto declara interrupciones o cambios de backend, anótalos como limitación del momento. No saltes a un APK de issue o una compilación de una persona desconocida solo porque parezca resolver el problema.

**NewPipe** · https://github.com/TeamNewPipe/NewPipe · release 0.29.4, publicada 30-dic-2026; corte 31-dic-2026 · estado: release oficial reciente; las notas dicen que los problemas de playback de YouTube no están corregidos en esa versión · push: fecha de release 30-dic, no se presenta como último commit general · licencia del repositorio: GPL-3.0-or-later según los avisos del proyecto · descripción oficial: front-end libre de streaming para Android · recursos nuevos: README, releases y FAQ de instalación del proyecto · nota: esta ficha no certifica acceso ni reproducción de ninguna fuente.

## Podcasts y radio: RSS, episodios y emisiones

Un feed RSS de podcast describe episodios y sus direcciones. La app puede revisar el feed, descargar un episodio y recordar el punto de escucha. Si el productor cambia la URL o retira un archivo, la app puede conservar metadatos antiguos sin poder reproducirlo. Para reducir pérdida, exporta suscripciones con el formato que ofrezca tu reproductor y guarda aparte episodios que tengas derecho a conservar.

AntennaPod publica código, releases, instrucciones de importación/exportación y documentación para administrar suscripciones. La página oficial de releases marca 3.13.0 como Latest, publicada el 22 de noviembre de 2026. El README declara GPL-3.0. Esto identifica la release y licencia del proyecto en el corte, pero no demuestra que el paquete de cualquier tienda tenga la misma firma ni prueba cada función en un dispositivo.

Para la radio en vivo, apunta el nombre oficial de la estación, el sitio de origen y la hora de verificación. Un enlace directo puede ser un flujo temporal o depender de un reproductor web; que funcione una vez no prueba que sea permanente. No presentamos una lista de emisoras como “vivas” ni compartimos streams concretos. El recurso nuevo para empezar es la documentación oficial del cliente que uses y la página oficial de la emisora, cuando exista.

Un podcast y una radio no son lo mismo. El podcast suele ofrecer episodios con un archivo descargable; la radio transmite un flujo continuo y no siempre permite retroceder. La lista de suscripciones puede portarse; el audio puede no ser portable. En un viaje, prueba la descarga antes de salir y confirma el espacio, pero no conviertas un episodio protegido en un archivo distribuible.

### Ficha de alcance para audio hablado

**AntennaPod** · https://github.com/AntennaPod/AntennaPod · release 3.13.0, publicada 22-nov-2026 y marcada Latest; corte 31-dic-2026 · estado: release estable visible en la página oficial · push: se cita fecha de release, no último commit general · licencia: GPL-3.0 según README y LICENSE del repo · descripción oficial: reproductor y gestor de podcasts para Android · recurso nuevo: documentación de suscripciones y exportación del proyecto · nota: no se verificó la firma de un artefacto de tienda ni se probaron feeds o episodios.

## Elegir sin confundir servicio, cliente y catálogo

| Si tu necesidad es… | Empieza por… | Comprueba antes… | No concluyas que… |
|---|---|---|---|
| Buscar un catálogo remoto | Metrolist o SimpMusic | servicio, cuenta, país, versión, canal y reglas del backend | la biblioteca queda guardada si el servicio cambia |
| Escuchar archivos que ya conservas | Auxio u otro reproductor local | formato, etiquetas, permisos, exportación y respaldo | la app contiene música o hace copia de seguridad |
| Acceder a tu servidor de casa | Finamp y Jellyfin | versiones de cliente/servidor, red, TLS y cuentas | instalar el cliente configura acceso remoto seguro |
| Seguir episodios | un cliente RSS como AntennaPod | exportación de feeds, descarga y almacenamiento | cada episodio seguirá disponible en el servidor del autor |
| Escuchar una emisión | página de la estación o cliente compatible | dominio oficial, URL y política de acceso | el enlace medido hoy durará o será legal en toda región |
| Ver o escuchar una fuente que NewPipe soporta | NewPipe según su documentación vigente | problemas actuales del extractor y canal del release | una release nueva ya resolvió todos los fallos |

La pregunta decisiva es qué parte quieres conservar. Si quieres conservar canciones, necesitas archivos autorizados y una copia independiente. Si quieres conservar preferencias, exporta listas y etiquetas. Si quieres conservar acceso, documenta cómo recuperar una cuenta o restablecer el servidor. Son tres objetivos distintos y pueden requerir tres respaldos.

No uses estrellas, descargas o número de commits como sustituto de una prueba concreta. Son señales de actividad en un lugar y fecha, no medidas de compatibilidad, calidad de audio o privacidad. Para elegir, define una tarea y un límite: “quiero reproducir 20 archivos FLAC locales”, “quiero escuchar un episodio descargado en el bus”, “quiero entrar al servidor desde casa”. El resultado observado debe corresponder a esa tarea y a ese dispositivo.

## Privacidad, licencias y copias

Una app de audio puede manejar términos de búsqueda, historial, listas, portadas, credenciales, identificadores de cuenta, direcciones del servidor y diagnósticos. Antes de iniciar sesión, revisa si la app documenta qué almacena localmente, qué sincroniza y a qué servicio se conecta. Un repo visible no demuestra que una compilación descargada coincida con su código; una firma tampoco prueba que el servicio remoto sea privado.

Las licencias se atribuyen al componente correcto. GPL-3.0 de un cliente no licencia el catálogo remoto, la música ni las marcas de servicios. MPL-2.0 de Finamp cubre su software según sus términos, no cualquier contenido que llegue desde Jellyfin. Un permiso de usar un feed para reproducir no siempre autoriza re-publicarlo. Si no hay una declaración clara en el proyecto o el contrato del servicio, deja el punto sin afirmar.

Para compartir una biblioteca, usa cuentas separadas y permisos limitados. No expongas un servidor a internet con una contraseña débil ni pegues una URL con token en un issue. Para una instalación familiar, acuerda quién mantiene el host, dónde está la copia y cómo se revoca acceso cuando alguien deja de usarlo. Si el servidor desaparece, una copia local segura permite recuperar archivos; una lista de enlaces no.

## Lo que se probó

El 31 de diciembre de 2026 se revisaron páginas oficiales de releases, README, archivos de licencia, documentación de instalación y anuncios de estado de los proyectos enlazados. Se contrastaron nombres de repositorio, fechas de release visibles y estados comunicados por sus autores. La inspección fue documental y estática. No se descargaron artefactos para comparar firmas o sumas, no se instalaron apps, no se ejecutaron builds y no se probaron servicios, cuentas, feeds ni emisiones en un teléfono.

Por eso, el dato “versión 14.2.1 publicada” significa que la página oficial la presenta con esa fecha. No significa que se verificó el APK. “OuterTune dejó desarrollo activo según el mantenedor” significa que se leyó su aviso fechado, no que nadie haya hecho commits después ni que una futura persona no retome el proyecto. “NewPipe no arregla aún el problema” refleja la nota oficial del release, no una prueba independiente de reproducción.

## ⚖️ Veredicto

Se puede afirmar qué rutas y proyectos documentan las páginas consultadas, y qué releases o estados declaran al 31-dic-2026.

No se puede afirmar desde este análisis qué app suena mejor, qué formatos reproduce un teléfono concreto o qué servicio remoto estará disponible luego.

Para decidir, parte del tipo de audio y de lo que deseas conservar; prueba una tarea reversible y registra el resultado en tu propio dispositivo.

## 🕳️ Huecos declarados

- No medimos calidad subjetiva, volumen, consumo, latencia, temperatura, codecs o estabilidad en hardware.
- No confirmamos la región, cuenta o permisos de servicios remotos ni interpretamos términos legales para una jurisdicción concreta.
- No se verificó la firma de artefactos de AntennaPod en tienda; el release y licencia del proyecto sí quedaron identificados documentalmente.
- No identificamos un sucesor oficial de OuterTune ni verificamos forks como sucesores transferidos.
- No catalogamos radios, podcasts ni fuentes de audio; sus URLs y disponibilidad cambian y requieren comprobación directa.
- No prometemos que una app o feed siga disponible después del corte. Relectura necesaria antes de recomendar una descarga.

## 🔁 Actualización y vigencia

Las fechas de release y el aviso de OuterTune son hechos fechados, no una promesa de estado permanente. Antes de instalar, vuelve a mirar la página oficial de releases, la licencia del commit o etiqueta concreta y los avisos del servicio remoto. Si aparece un cambio que altera una recomendación, registra qué dato cambió, cuándo y en qué fuente; no reemplaces esta fecha sin nota visible. La vigencia práctica de una ruta remota puede caducar antes que la del reproductor local.

## ❓ Preguntas frecuentes

**¿Metrolist y SimpMusic guardan las canciones en mi teléfono?**
Sus repositorios describen clientes de YouTube Music y ofrecen funciones que dependen del proyecto y el servicio. No interpretes caché o descarga como archivo exportable; comprueba las condiciones del servicio y la documentación de la versión concreta.

**¿Qué cambia entre streaming y música local?**
En streaming el catálogo y la disponibilidad dependen de un servicio remoto. En local, el reproductor organiza archivos que ya tienes y el respaldo depende de tus copias. La interfaz puede parecer igual, pero el control de los medios es distinto.

**¿OuterTune está abandonado?**
El mantenedor dijo el 1-feb-2026 que no seguía en desarrollo activo salvo que otra persona asumiera mantenimiento. Esa es la formulación precisa del aviso; revisa el repo y anuncios recientes antes de describir su estado actual.

**¿Finamp reemplaza a Jellyfin?**
No. Finamp es un cliente de música; Jellyfin es el servidor. Debes administrar ambos lados y revisar qué versiones, cuentas y configuración de red participan.

**¿Por qué la URL de Finamp cambió?**
El proyecto se trasladó a la organización `finamp-app`. Usa el repo vigente enlazado en esta guía y verifica allí releases y licencia; no uses un enlace antiguo como descarga recomendada.

**¿NewPipe ya resolvió los problemas con YouTube?**
La release 0.29.4 publicada el 30-dic-2026 indica que no los resuelve aún. Su estado puede cambiar; consulta el aviso oficial actual antes de basar una escucha importante en esa fuente.

**¿Un feed RSS garantiza que los episodios se puedan descargar?**
No. El feed puede enumerar un episodio cuyo archivo ya no está disponible, y la app puede estar configurada para streaming en vez de descarga. Confirma el comportamiento con un episodio que tengas derecho a guardar.

**¿Puedo mover listas entre aplicaciones?**
Depende del formato y de si la lista usa rutas locales o IDs de un servicio. Exporta una lista pequeña, inspecciónala y prueba importarla en una copia. Un archivo exportado no demuestra que cada elemento se pueda resolver.

**¿Una licencia libre significa que todo el audio también es libre?**
No. La licencia del cliente se refiere a su código dentro del alcance de esa licencia. Canciones, podcasts, marcas y servicios mantienen condiciones independientes.

**¿Hace falta abrir un puerto para usar el servidor desde fuera?**
No tomes esa decisión solo por una app cliente. Lee la guía oficial de acceso remoto, evalúa TLS, cuentas y firewall, y evita publicar un servicio sin entender qué datos expone.

**¿Cuál app suena mejor?**
No lo medimos. El resultado depende de archivos o servicio, dispositivo, ruta de audio, audífonos y ajustes. Una comparación útil requiere el mismo archivo y condiciones equivalentes.

**¿Qué debo guardar antes de cambiar de app?**
Conserva archivos originales, exporta listas y suscripciones si la app lo permite, respalda configuración siguiendo la guía oficial y verifica una restauración de prueba antes de borrar la instalación anterior.

### Prueba doméstica de una biblioteca local

Si quieres saber si un reproductor local te sirve, prepara una carpeta temporal con seis copias que puedas borrar. Incluye archivos con etiquetas completas, una etiqueta incompleta, una portada embebida y dos pistas con títulos parecidos. El propósito no es medir una app contra otra; es ver si tus hábitos reales encajan con su forma de ordenar la colección. Mantén en otra carpeta los originales y un inventario simple del conjunto de prueba.

Primero observa el permiso que Android muestra y el directorio exacto que elegiste. Una app puede leer medios seleccionados mediante el selector del sistema y otra pedir acceso más amplio para examinar colecciones. El permiso no revela por sí solo qué datos salen por red; para eso hace falta documentación, inspección de tráfico o una auditoría separada. Esta guía no hizo esa auditoría. Si el permiso parece mayor que la tarea, para y busca la opción documentada de elegir una carpeta.

Después mira cómo se resuelven las etiquetas. Compara lo que muestra el reproductor con un editor de metadatos o con la lectura de propiedades del archivo. Si el artista queda en blanco, la causa puede estar en la etiqueta, en un índice antiguo o en el modo de agrupar artistas. Cambia una sola variable y vuelve a escanear. Si el reproductor ofrece “compilaciones” o “artista del álbum”, lee qué campo toma; las convenciones de nombres no son universales.

Prueba una lista pequeña y expórtala. Abre el texto o archivo exportado en una herramienta que no dependa de esa misma base y comprueba si aparecen nombres o rutas. Una lista que guarda rutas absolutas quizá falle si cambias de carpeta. Una lista basada en URI de Android puede depender de permisos que no se conservan al reinstalar. Una lista remota puede guardar identificadores que solo el servicio entiende. Anota qué se preservó y qué quedó atado a la app.

Por último, restaura una copia, no la biblioteca original. Cambia de dispositivo de prueba o usa un directorio aparte, importa la lista y anota qué pistas encontró. Las ausencias son información: señalan una ruta rota, un archivo con otro nombre, una referencia remota o un permiso pendiente. No completes el informe diciendo “respaldo exitoso” hasta que puedas abrir varios elementos restaurados. Un respaldo que nunca se ha restaurado es una hipótesis de recuperación.

### Prueba de un servidor propio sin abrirlo de más

Una prueba de Finamp y Jellyfin se divide en dos. Dentro de casa, identifica primero qué equipo ejecuta el servidor y qué usuario tiene permiso para la biblioteca. Usa una cuenta de prueba sin privilegios administrativos y una subcarpeta pequeña con archivos autorizados. Apunta qué versión del servidor aparece en su panel y cuál versión del cliente figura en la sección de información. No compartas capturas que revelen la dirección de tu red o el nombre de tu cuenta.

Comprueba navegación, reproducción de un archivo y detención de la sesión. Si falla, cambia una sola condición: Wi-Fi frente a datos móviles, otra pista, cliente actualizado o una cuenta sin filtro. No hagas todas las pruebas a la vez. Escribe el mensaje literal, la hora y la versión. Aun si la app muestra una canción, no concluyas que las descargas están listas para escuchar sin red; activa modo avión solo con una copia de prueba y verifica qué se conserva.

El acceso remoto requiere su propio diseño. La guía oficial de Jellyfin explica el servidor, y la configuración depende del proxy, DNS, firewall, TLS y red de cada casa. No abras un puerto porque un tutorial aleatorio lo pide. Antes de cambiar una regla, entiende qué servicio quedará expuesto y cómo revertirla. Un túnel puede cambiar la superficie de acceso, pero añade otro proveedor o componente a mantener. Ninguna ruta se puede declarar segura solo porque conectó una vez.

Si vas a permitir que otra persona escuche, crea una cuenta aparte y limita bibliotecas y administración. Define cómo retirar el acceso y cómo cambiar credenciales. Comprueba si la aplicación registra reproducciones o descargas y quién puede leer esos datos. Mantén el sistema operativo anfitrión al día, usa copia independiente de la carpeta de música y ensaya restauración. El servidor y el respaldo no deberían depender de la misma unidad física.

### Qué significa una lista guardada

“Lista” puede significar varias cosas: una secuencia dentro de la app, un archivo M3U, una colección sincronizada de una cuenta, favoritos internos del servidor o una lista de episodios. Pregunta cuál tipo se usa antes de asumir que puede moverse. Un export puede llevar solo títulos y rutas, no el archivo de audio. Un archivo con IDs de un catálogo remoto puede volver a importar pero no resolver cada pista si el backend cambia.

Si una app permite exportar, guarda un ejemplar fechado y conserva una nota de qué versión lo creó. No lo edites con una herramienta que cambie la codificación o los separadores sin entender el formato. Si el programa exporta una carpeta con varios archivos, guarda la carpeta completa. A la hora de importar, usa una copia nueva del perfil y no mezcles dos bibliotecas antes de saber cómo maneja los duplicados.

El nombre “sin conexión” también es ambiguo. Puede describir una caché temporal, una descarga sujeta a cuenta, una copia para el modo avión o un archivo normal en una carpeta. Revisa si el proyecto publica dónde se guarda, cómo se borra y qué condiciones de uso tiene. La descripción de una función no decide derechos sobre el contenido. Tampoco prueba que el archivo sobreviva a limpiar datos o reinstalar la app.

### Radio: reconocer una dirección temporal

Una emisora puede ofrecer un botón web que abre un reproductor, una URL de flujo y un enlace de directorio. Esos elementos pueden apuntar a destinos distintos. El botón quizá use un token temporal; el flujo puede cambiar cuando la estación migra de proveedor. Por eso una medición de hoy no sirve como promesa para otro día. Anota la página oficial que publica el vínculo y cuándo lo abriste; no publiques una URL con credenciales o parámetros privados.

Si el sitio no indica que una dirección sea para reproductores externos, no se debe inventar una ruta desde la estructura de la página. Si el flujo exige autenticación, respeta el acceso documentado. Si una guía solo entrega una URL y no explica origen o permisos, no la trates como una fuente oficial. Esta publicación no revisó flujos individuales y no recomienda listas de radio redistribuidas por terceros.

Para escuchar durante un trayecto, considera que una emisión continua requiere conexión y puede consumir datos. Una descarga de podcast puede evitar cortes después de bajar el archivo, pero solo cuando el feed y el productor permiten esa descarga. No confundas el botón de “guardar” con una licencia de redistribución. Si el episodio es de pago o restringido, conserva el acceso según las condiciones del autor y no compartas una copia fuera de ese alcance.

### Podcast: seguir, bajar y recuperar suscripciones

La suscripción suele apuntar a un feed, y el feed describe episodios que pueden cambiar. Exportar la lista de feeds ayuda a reconstruir qué seguías, pero no conserva los archivos pasados ni el punto exacto de escucha. Revisa si tu aplicación exporta OPML u otro formato y guarda el archivo en una carpeta respaldada. Antes de cambiar de reproductor, importa solo unas pocas suscripciones de prueba y comprueba títulos, fechas y reproducción.

Hay diferencias entre “descargar automáticamente”, “descargar al suscribirse”, “guardar una vez” y “mantener episodios”. Revisa la política de retención para no llenar el teléfono. Si un episodio desaparece, anota si el feed cambió la dirección, si la descarga quedó incompleta o si Android retiró almacenamiento. Evita borrar datos de la app antes de exportar suscripciones y verificar que los archivos importantes estén en una ruta recuperable.

El historial también es personal. Un podcast puede revelar intereses, salud, trabajo o postura política. Si sincronizas progreso o listas, averigua qué servicio participa y qué cuenta lo almacena. Si compartes un dispositivo, usa perfiles o borra datos de reproducción según las opciones que la app documenta. “Open source” no responde por sí solo cuánto telemetría incorpora la compilación; se necesita evidencia concreta sobre esa build y sus dependencias.

### Tabla para registrar una prueba reversible

| Campo | Qué anotar | Ejemplo neutral |
|---|---|---|
| Fecha y hora | cuándo hiciste la observación | 31-dic-2026, 18:00 |
| App/canal | nombre y origen del instalador | cliente local, release oficial |
| Versión | número que muestra la app | dato leído, no recordado |
| Dispositivo | modelo y Android, sin identificadores | teléfono de prueba, Android anotado |
| Fuente | local, servidor, feed o catálogo | carpeta temporal autorizada |
| Acción | pasos pequeños y repetibles | abrir carpeta, reproducir 30 s, pausar |
| Resultado | lo que viste, separado de la causa | pista aparece; al pausar no retoma |
| Evidencia | captura recortada, log limpio o ruta de copia | imagen sin cuenta ni token |
| Reversión | cómo volver al estado anterior | quitar carpeta de ensayo y borrar copias |

No uses esta tabla para publicar datos personales. Una dirección de servidor, nombre de usuario, título de una lista privada o contenido de diagnóstico puede revelar más de lo que parece. Antes de adjuntar un log, busca términos como `token`, `auth`, `cookie`, `email` y direcciones IP. Si no sabes qué incluye, no lo publiques entero.

### Diagnóstico por síntomas sin saltar a conclusiones

**La búsqueda devuelve resultados, pero no inicia audio.** Eso puede indicar que la lista está disponible pero la entrega falla. Revisa el aviso de mantenimiento del proyecto, la conexión y el estado del backend en una fuente oficial. No cambies cuatro ajustes al mismo tiempo ni concluyas que la cuenta está suspendida sin un mensaje que lo indique.

**La app reproduce un archivo pero no lo encuentra después.** Comprueba ubicación, permiso y si el archivo fue movido. Si Android devolvió una URI temporal, la app pudo perder acceso cuando cambió la carpeta. Prueba una copia pequeña seleccionada con el selector del sistema antes de cambiar permisos de toda la biblioteca.

**Una playlist queda vacía tras restaurar.** Compara el formato exportado, las rutas, los IDs y la cuenta. La importación puede haber conservado la estructura y no haber resuelto contenido. Si la lista era remota, el servicio pudo cambiar el elemento. Mantén la exportación original y prueba con una lista de pocos ítems.

**Un servidor funciona en casa y no desde fuera.** Separa DNS, TLS, firewall, proxy, red móvil y cuenta. No hagas público el panel de administración solo para probar. Lee la documentación oficial del servidor y del componente de red que usas; si no puedes explicar cómo cerrar el acceso, no abras uno nuevo.

**La radio abre en navegador y no en el reproductor.** El sitio puede entregar una URL firmada temporal, un formato diferente o un flujo que requiere encabezados. Vuelve a la página oficial y busca una instrucción de reproducción externa. No derives endpoints a partir de parámetros privados ni copies enlaces de directorios no verificados.

**Un episodio aparece pero marca error.** Verifica la fecha del feed y si el archivo responde desde la página del productor. La app puede tener metadatos obsoletos; el servidor puede haber retirado el media; la conexión puede cortar la descarga. Guarda un episodio con permiso y prueba sin datos móviles para separar streaming de archivo local.

**La notificación desaparece o Android detiene reproducción.** Anota versión de Android, modo de batería y acción realizada. Las políticas de segundo plano pueden variar por fabricante. No desactives todas las protecciones del sistema como primera respuesta. Busca la ayuda oficial de Android y del proyecto para esa versión y cambia solo la excepción necesaria si entiendes el costo.

**La actualización no instala encima de la versión previa.** No borres datos de inmediato. Comprueba si ambas compilaciones tienen firma compatible, si el canal cambió y si el repo ofrece una guía migratoria. Si no sabes cómo conservar la base local, exporta primero. Desinstalar puede eliminar datos privados no respaldados.

### Lectura del estado de un proyecto

Una release reciente es un evento fechado. Un commit es una modificación; un issue es una conversación; una respuesta automatizada puede no ser una decisión humana. Para decir “activo”, busca evidencia de releases o mantenimiento y lee el contexto. Para decir “detenido”, cita el anuncio y la fecha exacta. Para un proyecto sin anuncio, usa “no confirmado” en vez de completar la historia con una inferencia.

Los forks requieren cotejo adicional. Mira el dueño actual, la fecha y naturaleza de commits, qué ramas publica, si hay releases reproducibles, qué licencia conserva y si el fork explica su relación con el original. El nombre de un fork puede ser genérico o compartir términos de marca sin autorización; no lo llames oficial salvo que el proyecto original lo haya dicho. Un README que invita a descargar no demuestra que el binario corresponda a la fuente.

Los contadores sociales cambian y no son necesarios para explicar una decisión de escucha. Esta guía no transfiere cifras de estrellas ni descargas de publicaciones antiguas. Una cifra necesita una fuente de fecha y un uso que realmente ayude a decidir. Si el punto central es que una app tiene reproductor local, el contador no añade prueba de compatibilidad.

### Licencias: una lista de comprobación breve

Lee el archivo de licencia en la etiqueta o commit pertinente, no solo un badge del README. Mira si las dependencias tienen avisos separados, si la marca o el logo quedan fuera y si el distribuidor añade términos. El proyecto puede aceptar que el código se comparta y, a la vez, reservar el nombre. Una licencia de software tampoco autoriza copiar catálogos, letras, portadas o grabaciones de terceros.

Cuando una app cambia de organización, comprueba si la licencia se mantiene, quién conserva acceso al repo original y qué hash o firma tienen las releases. Cuando la app incorpora componentes, evita atribuirles la licencia del conjunto sin una lista de dependencias. Para redistribuir, compilar o modificar, hace falta leer la licencia exacta y cumplir sus condiciones; un párrafo informativo no es asesoría jurídica.

Cuando la página de licencia no se ve o no deja asociarla con el artefacto, registra ese hueco. Puede ser más correcto decir “licencia no verificada para esta build” que poner una etiqueta del repo por aproximación. Si un repo muestra GPL y el APK viene de otra fuente, hay que verificar el vínculo antes de decir que ese APK es el binario del proyecto.

### Lista de salida antes de confiar una biblioteca

- ¿Sé dónde viven los archivos originales y tengo una segunda copia independiente?
- ¿Puedo exportar mis listas, suscripciones o configuración sin la app abierta?
- ¿Probé una restauración en una carpeta o perfil separado?
- ¿Identifiqué fuente y canal de la build instalada?
- ¿La versión que anoté es estable, beta o nightly?
- ¿El servidor recibe solo los permisos y cuentas que necesita?
- ¿Puedo revocar accesos y cerrar conexiones externas?
- ¿Entiendo qué información contiene un log antes de publicarlo?
- ¿La licencia revisada corresponde al código/artefacto del que hablo?
- ¿Sé qué parte depende de una API externa que puede cambiar?

Una respuesta “no” no convierte una app en insegura o inútil. Solo indica que falta una pieza antes de confiarle la única copia o una cuenta sensible. Completa primero el paso reversible y guarda evidencia sencilla. Si la documentación no resuelve la duda, anótala como pregunta abierta en vez de sustituirla por una suposición.

### Recomendación por situación, con límites

Para alguien que ya tiene una carpeta de audio, comienza con una app local y una copia pequeña. Revisa etiquetas y lista antes de importar toda la colección. Para alguien que usa una biblioteca de casa, primero comprueba si el servidor está administrado, actualizado y respaldado; después agrega el cliente móvil. Para quien quiere catálogo remoto, registra el backend y la fecha, y conserva una ruta alternativa que no dependa del mismo servicio.

Para podcasts, exportar feeds suele ser más importante que cambiar colores del reproductor. Para radio, guarda el sitio oficial de la emisora y la fecha de la URL si la publicación la ofrece. Para descubrir audio de servicios de vídeo, lee el estado del extractor en la versión actual, porque cambios remotos pueden romper flujos sin que el teléfono haya cambiado. Para una persona que solo necesita un archivo ocasional, el reproductor del sistema quizá sea suficiente.

No hay que instalar un paquete de apps para cubrir todo. Mantener menos cuentas, menos fuentes y menos componentes puede hacer más fácil saber qué falla. Si tienes una necesidad combinada, por ejemplo listas remotas y MP3 locales, comprueba explícitamente que el cliente soporta ambos modelos; que dos apps compartan nombre o linaje no asegura que tengan funciones equivalentes.

La pregunta práctica final es: “si mañana esta app desaparece, ¿qué pierdo?”. Si la respuesta es “solo la interfaz”, ya tienes archivos y listas exportadas. Si pierdes catálogo, historial o acceso a servidor, identifica cómo recuperarlos. Si no puedes saberlo, no guardes allí la única versión de algo importante.

## 🔗 Enlaces

- Metrolist, releases y código: https://github.com/MetrolistGroup/Metrolist
- SimpMusic, README, releases y licencia: https://github.com/maxrave-dev/SimpMusic
- YumaPlayer, README, releases y licencia: https://github.com/MuwMx/YumaPlayer · https://github.com/MuwMx/YumaPlayer/releases
- OuterTune, repo y discusión oficial de estado: https://github.com/OuterTune/OuterTune · https://github.com/OuterTune/OuterTune/discussions/1116
- Auxio, repo, README y releases: https://github.com/OxygenCobalt/Auxio
- Finamp, repo vigente y releases: https://github.com/finamp-app/finamp
- Jellyfin, documentación del servidor: https://jellyfin.org/docs/
- NewPipe, repo, releases y FAQ: https://github.com/TeamNewPipe/NewPipe · https://newpipe.net/FAQ/
- AntennaPod, repo y documentación: https://github.com/AntennaPod/AntennaPod · https://antennapod.org/documentation/

— ¿La lista de reproducción se fue de paseo?
— Que vuelva con el recibo de exportación.

La Bandita informa a partir de fuentes fechadas.

La música puede cambiar de puerta; guarda clara la ruta que sí controlas.

**Nota del corte — 31-dic-2026:** fichas y estado se revisaron para esta fecha; las direcciones remotas requieren nueva comprobación antes de uso futuro.

## Apéndice privado · procedencia, cobertura y decisiones editoriales

### Alcance de la reconstrucción

El mapa del 31-dic-2026 clasifica 205 temas como SIN EQUIVALENTE, 157 como PARCIALES y 5 como CON EQUIVALENTE. Esta pieza toma 12 entradas del primer grupo relacionadas con aplicaciones y herramientas para audio personal. El conjunto cubre clientes remotos, reproducción de archivos, bibliotecas autoalojadas, radio/podcast y el estado volátil de proyectos. Los temas se enlazan por uso y dependencia de fuentes de audio, no por cercanía numérica.

La selección excluye deliberadamente otros renglones que el mapa clasifica PARCIAL, aunque se relacionen con Android, repositorios, streaming o tiendas. Tampoco se reconstruye la pieza de computación de bolsillo 18 ni se altera el contenido viejo. Las fichas actuales se redactaron de nuevo desde páginas y avisos del proyecto consultados al corte.

### Matriz interna de evidencia y cambios

| Proyecto o afirmación | Evidencia oficial leída al corte | Qué permite decir | Límite conservado |
|---|---|---|---|
| Metrolist | Página oficial de releases; 14.2.1 publicada 26-dic-2026. LICENSE del repo GPL-3.0. | Release reciente y licencia del repositorio. | Release no equivale a prueba de reproducción, disponibilidad regional o verificación del APK. |
| SimpMusic | Repo/README, LICENSE, historial de cambios y tarea del 16-dic que marca la función offline en 2.9.0. | Versión documentada 2.9.0 y GPL-3.0 con términos adicionales de sección 7. | Backend y acceso remoto cambian; la tarea cerrada no se midió en dispositivo. |
| OuterTune | Discusión oficial “State of the ‘Tune”, publicada 1-feb-2026; repositorio y releases consultados 31-dic. | Estado declarado: YTM no sigue en desarrollo activo salvo que alguien lo mantenga. | No se afirma sucesor ni que no haya commits posteriores; la fecha del aviso queda visible. |
| Auxio | Página oficial de releases marca v4.1.5 Latest, publicada 04-ago-2026; README declara GPL-3.0-or-later. | Release actual observada y licencia indicada por el proyecto. | No se instaló ni se verificaron códecs en hardware. |
| Finamp | Repo vigente `finamp-app/finamp`, release 1.1.0 de 25-dic-2026, LICENSE MPL-2.0; notas documentan mudanza de organización. | Repositorio moved y release reciente; licencia del repo. | No se levantó Jellyfin ni se probaron login, offline o certificados. |
| NewPipe | Releases oficiales: v0.29.4 publicada 30-dic-2026; nota advierte que no arregla playback de YouTube. README/LICENSE declaran GPL-3.0-or-later. | Estado del release, problema reconocido y licencia del proyecto. | No se probó playback y la situación puede cambiar después del corte. |
| YumaPlayer | Repo declara licencia GPL-3.0; releases marca v1.3.0 Latest y estable, publicada 23-dic-2026. | Cliente híbrido declarado y release reciente; su lenguaje de marketing se mantiene atribuido al proyecto. | No se inició sesión ni se verificaron proveedores, calidad o privacidad. |
| AntennaPod | Releases oficiales muestran 3.13.0 Latest, publicada 22-nov-2026; README/ LICENSE dicen GPL-3.0. | Release estable visible y licencia del repo. | No verificamos la firma de un artefacto de tienda ni probamos feeds/playback. |
| Radio en vivo | Ninguna emisora individual forma parte de la selección o fue sometida a medición. | Solo se explica cómo separar feed, estación, flujo y cliente. | No hay URLs de streams ni afirmación de disponibilidad. |

Las fechas de releases y de un anuncio se presentan como datos distintos de la fecha del último push. Si no pudimos confirmar ese último dato con precisión, no lo sustituimos por la fecha de release. Las cifras sociales, valoraciones y descargas antiguas se omitieron porque no ayudan a decidir entre las cuatro rutas y caducan rápido.

### Tabla de los temas viejos seleccionados

| Tema viejo del mapa (fichero completo) | Tratamiento en la publicación 19 | Dato/revisión al 31-dic-2026 | Fuente oficial principal |
|---|---|---|---|
| `archivo-viejo/contenido/piezas/02-la-musica-que-no-se-cae-trece-repositorios-de-audio-medidos-hoy-dos-que-firman-y-once-que-te-piden-fe-facebook-La-Bandita-2026-11-07-dominicano-ES.html` | “Catálogos remotos”; método de comparación por tarea | La pieza vieja solo trae portada/metadatos; no se trasladan sus conteos. Se revalidan clientes y sus dependencias actuales. | Metrolist y SimpMusic, releases/README enlazados en pública. |
| `archivo-viejo/contenido/piezas/13-El-audio-que-le-faltaba-al-kit-cincuenta-y-cuatro-programas-medidos-hoy-de-la-musica-propia-al-registro-de-lo-que-oyes-Facebook-La-Bandita-2026-11-04-dominicano-ES.html` | “Cuatro caminos”, “Podcasts y radio” y criterios de escucha | Archivo viejo de solo metadatos; no se hereda el censo de programas. La guía explica límites de RSS y flujo, sin catálogo de emisoras. | Documentación AntennaPod y páginas oficiales de las apps enlazadas. |
| `archivo-viejo/contenido/piezas/14-Spotify-sin-Spotify-cuarenta-y-cinco-clientes-medidos-hoy-quince-nacidos-en-2026-tres-muertos-y-la-proporcion-de-firma-mas-alta-de-la-serie-Facebook-La-Bandita-2026-11-04-dominicano-ES.html` | Catálogos remotos; licencias, cuentas y servicio | Archivo viejo de solo metadatos; sin conservar recuentos o estados de noviembre. SimpMusic 2.9.0 y Metrolist 14.2.1 reconsultados. | Repos oficiales Metrolist, SimpMusic; licencias y releases. |
| `archivo-viejo/contenido/piezas/18-La-radio-y-el-directo-treinta-y-dos-piezas-medidas-hoy-el-enlace-que-dura-un-minuto-y-la-guia-que-hay-que-mantener-a-mano-Facebook-La-Bandita-2026-11-05-dominicano-ES.html` | “Podcasts y radio”; URL temporal, feed y emisiones | Archivo viejo de solo metadatos; no se trasladan 32 direcciones o resultados. Ningún stream individual se afirma vivo. | Documentación oficial de cliente/estación (sin lista de URLs). |
| `archivo-viejo/contenido/piezas/50-la-discoteca-i-la-mina-de-las-231-facebook-la-bandita-2026-09-15-dominicano-es.html` | “Cuatro caminos”, local, servidores y criterios | Censo antiguo de proyectos no reutilizado. Modelo actual por tipo de fuente. | Releases/README de Auxio, Finamp y Jellyfin. |
| `archivo-viejo/contenido/piezas/51-la-discoteca-ii-el-jugador-grande-y-la-mudanza-de-finamp-facebook-la-bandita-2026-09-15-dominicano-es.html` | “Servidor de casa: Finamp y Jellyfin” | Finamp vive hoy bajo `finamp-app/finamp`; 1.1.0 de 25-dic-2026; MPL-2.0. | Repo vigente y release oficial Finamp. |
| `archivo-viejo/contenido/piezas/08-musica-foss-clientes-con-repo-simpmusic-bloquea-reempaques-whatsapp-la-bandita-2026-10-15-dominicano-es.html` | “Catálogos remotos”, ficha SimpMusic | SimpMusic 2.9.0; GPL-3.0 con términos adicionales sección 7; revisado 31-dic. | README, LICENSE y release/issues del repositorio oficial. |
| `archivo-viejo/contenido/piezas/08-musica-foss-clientes-con-repo-facebook-la-bandita-2026-09-15-dominicano-es.html` | “Catálogos remotos” | Metrolist 14.2.1, fecha 26-dic-2026, GPL-3.0. | Release y LICENSE del repo oficial. |
| `archivo-viejo/contenido/piezas/21-musica-ii-los-diez-reproductores-y-la-biblioteca-que-nadie-te-devuelve-facebook-la-bandita-2026-11-02-dominicano-es.html` | “Archivos locales”, copias, etiquetas y exportación | Auxio v4.1.5 publicada 04-ago-2026, GPL-3.0-or-later. | Release y README del repo oficial Auxio. |
| `archivo-viejo/contenido/piezas/08-musica-foss-clientes-con-repo-la-bandita-2026-09-22-dominicano-es.html` | “Catálogos remotos” y lectura de lineage | No trasladamos sus estados; OuterTune tiene anuncio de mantenimiento detenido del 1-feb-2026. | Discusión oficial OuterTune y releases. |
| `archivo-viejo/contenido/piezas/127-yumaplayer-y-la-musica-hibrida-spotify-descubre-youtube-suena-facebook-la-bandita-2026-10-29.html` | “Catálogos remotos” y subsección YumaPlayer híbrido | v1.3.0 Latest/estable, 23-dic-2026; GPL-3.0 según repositorio; fuentes y claims no se probaron. | `https://github.com/MuwMx/YumaPlayer`; releases y README oficiales. |
| `archivo-viejo/contenido/piezas/23-la-sala-la-tele-que-no-depende-de-una-caja-servidor-clientes-y-reproductores-facebook-la-bandita-2026-11-02-dominican.html` | “Servidor de casa”; separación de servidor y cliente | No se miden servicios ni se declara compatibilidad entre versiones. | Documentación Jellyfin y repo Finamp vigente. |

Los cuatro ficheros del mapa que solo contenían una carcasa de metadatos se usaron para confirmar título y tema, no para inferir recomendaciones que su cuerpo no permitía leer. Los ocho ficheros históricos largos se ojeaban por secciones y subtemas para afinar límites. Esta limitación se conserva aquí para que nadie confunda un título con una revisión completa de su antiguo contenido.

### Decisiones de redacción y no reutilización

Se tomó la familia temática, no su prosa. Se descartaron ratings, totales de repositorios, clasificaciones de “muerto/vivo” no revalidadas, enlaces de descarga, contenido musical y recomendaciones antiguas. Las pocas expresiones exactas que aparecen son nombres de proyectos, nombres de releases/licencias o citas breves de descripción/aviso necesarias para identificar el estado.

El tratamiento no repite la temática de la pieza 18 (emulación/terminal/VM). Tampoco convierte el panorama en un inventario exhaustivo ni una lista de APK. Los 6 productos actuales se usan como ejemplos documentales y cada uno queda asociado a limitaciones. La guía no dice que las aplicaciones hayan sido compiladas o ejecutadas aquí.

### Relectura y preguntas abiertas

La próxima comprobación debe empezar por las releases oficiales y las etiquetas LICENSE de cada repo, con atención a Finamp y a la rama exacta de cada artefacto. Para AntennaPod quedó confirmada la release 3.13.0 Latest del 22-nov-2026 y GPL-3.0 del README/LICENSE; sigue pendiente la prueba de artefacto y reproducción. Para OuterTune hay que mirar si un nuevo mantenedor fue aceptado después del anuncio. Para NewPipe hay que reabrir el aviso de reproducción antes de recomendar uso con YouTube.

La pregunta de seguimiento del bloque es: ¿cuál será la siguiente familia de 10–15 temas SIN EQUIVALENTE que comparta necesidad y tenga fuentes oficiales actuales suficientes para separar versiones, licencias y estado? La propuesta inicial queda en el informe hermano, con preferencia por apps de utilidad cuyo dueño, disponibilidad o release haya cambiado.

La copia privada mantiene la publicación completa como base. Este apéndice añade trazabilidad y huecos de verificación sin añadir datos personales, binarios ni materiales descargados. Si se corrige una ficha, la variante pública y Meta deben actualizarse de forma visible y el registro del cambio debe llevar fecha.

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
