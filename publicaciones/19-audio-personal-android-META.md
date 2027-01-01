# Publicación 19 — Audio personal en Android: streaming, archivos, servidor propio y podcasts · adaptación para Meta

La Bandita · 31 de diciembre de 2026

Adaptación para Meta: se mantienen los proyectos, fechas de corte, licencias, estados, límites, recomendaciones, veredicto, huecos y FAQ. Se recortan casos largos y ejemplos paso a paso; las diez secciones de apéndice ausentes se restauran tras las FAQ condensadas, conservando datos, nombres, versiones y licencias y omitiendo repeticiones. No contiene URLs; busca las fuentes oficiales por el nombre de cada proyecto y verifica el canal antes de instalar.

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

**Metrolist** · [fuente oficial por nombre] · release 14.2.1, publicada 26-dic-2026; verificada 31-dic-2026 · estado: proyecto con release reciente; la página también publica canal nightly/pre-release · push: la release registra el artefacto el 26-dic-2026; no se atribuye esa fecha al último commit general · licencia del repositorio: GNU GPL-3.0, según `LICENSE` · descripción oficial: cliente de YouTube Music · documentación nueva relacionada: instalación y canales de publicación del propio proyecto · nota: no se probaron cuentas, playback ni la disponibilidad regional de YouTube Music.

### SimpMusic: cambios recientes y licencia con condiciones adicionales

El repositorio oficial describe SimpMusic como app multiplataforma que usa YouTube Music como backend. La documentación consultada identifica 2.9.0 en el changelog actual y las notas de diciembre incluyen una opción de “solo música descargada”. El README también advierte que la app sigue en etapa beta y que, por depender de YouTube Music, pueden ocurrir errores de reproducción. El cierre de una tarea o su mención en una nota no garantiza que el comportamiento satisfaga toda configuración; tampoco significa que el audio pase a ser independiente del servicio cuando la app vuelve a conectarse.

La licencia declarada es GPL-3.0 con condiciones adicionales en la sección 7 del archivo del proyecto. Entre ellas, la página pide mantener avisos, atribución y diferenciación de marca para trabajos derivados; la licencia del código no concede permiso para usar el nombre o logo como si fueran propios. Quien solo instala no necesita resolver una redistribución, pero sí puede distinguir código abierto de derechos sobre marcas, servicios y contenidos.

La ficha de un repositorio de cliente no acredita que un proveedor remoto autorice todas las formas de acceso. No inferimos una conclusión legal a partir de que el código sea público. El estado del backend depende de los sistemas externos y puede cambiar sin una release del cliente. Si el catálogo remoto es esencial para una rutina, conserva una alternativa con archivos propios o una fuente oficial independiente.

**SimpMusic** · [fuente oficial por nombre] · versión 2.9.0, documentada en cambios y tareas de diciembre de 2026; corte 31-dic-2026 · estado: el README declara etapa beta; el repo registra actividad en diciembre, sin promesa de continuidad · push: actividad observada en diciembre; no se fija un último push como cifra estable · licencia: GPL-3.0 con términos adicionales en sección 7, según el repositorio · descripción oficial: app de música multiplataforma con backend YouTube Music · recurso nuevo: README, releases y archivo de licencia del proyecto · nota: no se validaron servicios externos, APIs, cuentas ni reproducción.

### Una comparación que no convierte popularidad en compatibilidad

Para comparar dos clientes, apunta el mismo caso de uso y las mismas condiciones. Por ejemplo: búsqueda de un artista, cola de cinco pistas, salto a la siguiente, restauración de biblioteca después de reiniciar y exportación de una lista. Un número de estrellas no responde si la app funciona con tu cuenta, si el catálogo está disponible donde vives o si tu teléfono conserva la sesión.

Anota por separado: fuente de audio, cuenta requerida, conexión necesaria, listas exportables, reproducción local, sincronización remota, canales de actualización y licencia. Si el repositorio es público pero la descripción de una dependencia no explica su origen, ese punto queda pendiente. Si el changelog dice que una función se añadió, queda verificada como una afirmación del proyecto, no como resultado probado aquí.

Haz una prueba reversible si decides probar por tu cuenta: usa una cuenta que puedas recuperar, una lista pequeña, no importes de inmediato una biblioteca entera y conserva un export independiente. Apunta versión, fecha, Android y síntoma. No publiques capturas con correos, identificadores de cuenta ni tokens. Si algo solo funciona con una sesión iniciada, evita compartir un archivo de diagnóstico sin revisar qué contiene.

### YumaPlayer: mezcla declarada de servicios

YumaPlayer describe un modelo híbrido: combina descubrimiento ligado a Spotify, biblioteca de YouTube Music, archivos locales y otras fuentes anunciadas en su README. La release oficial v1.3.0 figura Latest, publicada el 23 de diciembre de 2026, y el changelog se autodescribe como estable. El README del repositorio marca GPL-3.0. “Estable” es la etiqueta del proyecto, no una medición de compatibilidad ni una garantía de las APIs que consulta.

La mezcla de servicios no significa que la app controle esos catálogos o que una cuenta autorice cada forma de acceso. Spotify, YouTube Music, Qobuz y cualquier fuente añadida conservan sus propios términos y pueden cambiar endpoints o permisos. El repositorio declara funciones; esta revisión no inicia sesión, no descarga audio y no verifica las afirmaciones de FLAC, pérdida cero, automatización o privacidad en una build concreta. Si la app pide credenciales, revisa su política y el flujo actual antes de usar una cuenta personal.

**YumaPlayer** · [fuente oficial por nombre] · release v1.3.0, publicada 23-dic-2026 y marcada Latest; corte 31-dic-2026 · estado: el changelog del proyecto la presenta como estable · push: se cita la fecha de release, no último commit general · licencia: GPL-3.0, según repositorio · descripción oficial: app Android híbrida con funciones de Spotify, YouTube Music y archivos locales · recurso nuevo: README, releases y aviso de privacidad del repo · nota: ninguna fuente, cuenta, calidad lossless ni disponibilidad se probó aquí.

## OuterTune: estado declarado y lectura de forks

El 1 de febrero de 2026, quien mantenía OuterTune publicó en la discusión oficial “State of the ‘Tune” que la versión enfocada en YouTube Music no estaba en desarrollo activo, a menos que otra persona quisiera hacerse cargo. La frase describe una decisión comunicada por el proyecto en esa fecha; no prueba que el código se haya borrado ni que ningún fork exista. Tampoco equivale a una declaración de que la app sea maliciosa o que deje de abrir de inmediato.

La distinción entre “se puede descargar”, “hay commits”, “hay releases” y “el equipo declara mantenimiento activo” evita convertir actividad superficial en salud del proyecto. Una página que todavía responde no demuestra soporte. Un fork que usa nombre parecido no hereda automáticamente firma, historial, configuración, datos, licencias de dependencias ni reputación del repositorio original.

Antes de migrar, confirma el propietario, el repo canónico, la relación declarada con el proyecto original, el nombre de paquete, firma, cambios de licencia, método para exportar datos y canal de descarga. No instales un APK que aparece en un issue o comentario sin comprobar quién lo publicó y qué commit produjo el artefacto. Si no hay instrucciones de migración oficiales, conserva tu instalación y exportación hasta confirmar que la nueva ruta recupera tus listas.

En este corte se consultó el estado oficial publicado en febrero y la página oficial de releases. El estado actual de mantenimiento puede cambiar y requiere otra lectura de la discusión o un anuncio mantenido por el proyecto antes de presentar un fork como sucesor. No afirmamos aquí cuál fork será el recomendado ni que haya una transferencia formal.

**OuterTune** · [fuente oficial por nombre] · estado declarado por el mantenedor el 1-feb-2026: no desarrollo activo salvo que otra persona asuma mantenimiento; lectura revalidada 31-dic-2026 · release/versión: se consulta la página de releases; no se presenta una versión como recomendación vigente sin confirmar el canal estable al momento de instalar · push: el aviso es una discusión fechada, no un dato de último push · licencia: la licencia del repo debe revisarse en la rama/commit concreto; no se extiende a forks · recurso nuevo: discusión oficial “State of the ‘Tune” · hueco: no se confirma sucesor ni transferencia formal al corte.

## Archivos locales: Auxio y la biblioteca propia

Una biblioteca local es más que una carpeta de canciones. Incluye archivos, etiquetas, listas, portadas, historial, favoritos y, a veces, letras o configuraciones. Si cambias de app, algunos de esos datos pueden migrar y otros no. Antes de borrar nada, comprueba qué formatos exporta la app, si los metadatos están escritos dentro del archivo o guardados en su base interna y qué copia se puede leer sin la app.

Auxio se presenta como reproductor de música local para Android y su README declara GPL-3.0-or-later. La página de releases ofrece cambios y artefactos; el release visible en el corte se debe anotar desde esa página y no inferir por una versión citada en una publicación antigua. Una actualización de interfaz o soporte del sistema no permite deducir que todos los formatos de audio estén cubiertos.

La biblioteca de prueba debe contener copias de pocos archivos autorizados, con etiquetas distintas y un nombre de carpeta no sensible. Observa si la app muestra título, artista, álbum, duración y portada; luego cambia una etiqueta en una copia y vuelve a indexar. Así separas un problema del reproductor de un problema del archivo. Si Android pregunta por acceso a medios, concede solo el permiso necesario y revisa si la app documenta la forma de seleccionar carpetas.

La estructura simple ayuda a cambiar de aplicación: conserva carpetas humanas, evita depender solo de una base opaca, exporta playlists cuando el formato esté documentado y mantén una copia de seguridad. No ordenes todo por fecha o número de pista sin examinar duplicados. Una conversión masiva puede perder etiquetas, carátulas o calidad; guarda el original hasta comparar el resultado.

**Auxio** · [fuente oficial por nombre] · release v4.1.5, publicada 04-ago-2026; corte 31-dic-2026 · estado: la página oficial la marca Latest en la lectura del corte · push: la fecha corresponde al release, no al último commit general · licencia: GPL-3.0-or-later, según README/licencia del proyecto · descripción oficial: reproductor de música local para Android · recurso nuevo: README, releases y guía de uso del repositorio · nota: no se instaló la app ni se verificaron códecs en dispositivo.

### Copias y etiquetas sin perder el original

Una copia de seguridad útil se prueba: abre un archivo restaurado en otra carpeta y comprueba que no dependa de la ubicación original. Para listas, exporta una pequeña, inspecciona si contiene rutas absolutas, rutas relativas o identificadores de servicio y prueba su importación en una copia de biblioteca. “Exportado” significa que existe un archivo; “recuperable” significa que otra instalación puede leerlo y encuentra los elementos.

Si hay duplicados, compara tamaño, duración, formato y suma criptográfica antes de eliminar. El nombre igual no basta para identificar copias idénticas; dos versiones de una pista pueden compartir nombre con una calidad o edición distinta. Si las etiquetas aparecen mal, primero observa el archivo con una herramienta que lea metadatos y luego decide si corriges la copia o el original.

Mantén una convención sencilla, explica a otra persona dónde está la copia y fecha el respaldo. Si almacenas música familiar o material de trabajo, limita quién tiene acceso. Una nube no es respaldo si sincroniza borrados de inmediato y no tiene historial; un servidor casero tampoco es respaldo si comparte el único disco con la biblioteca.

## Servidor de casa: Finamp y Jellyfin

Finamp ofrece una app para reproducir música desde Jellyfin. El repo actual está bajo `finamp-app/finamp`; el historial oficial de releases explica que el proyecto pasó a una organización nueva. La release 1.1.0 se publicó el 25 de diciembre de 2026. El archivo LICENSE declara Mozilla Public License 2.0. Se cita la dirección vigente del proyecto, no se usa la dirección anterior como ruta recomendada.

La separación importa: Jellyfin administra el servidor y Finamp es un cliente. Una actualización de Finamp no actualiza por sí sola el servidor. La compatibilidad de API, usuarios, bibliotecas y descargas depende de versiones y ajustes concretos. Si el cliente puede descargar para uso sin conexión, revisa cómo se protegen esos archivos y si el borrado de la app los elimina; no trates la caché como copia permanente.

Para acceso dentro de casa, confirma si el teléfono y el servidor comparten red y qué dirección documenta el servidor. Para acceso desde fuera, no abras puertos al tanteo. Lee la documentación oficial de acceso remoto, usa una cuenta separada con los permisos mínimos y verifica certificados. El servidor puede guardar títulos, usuarios, historial y direcciones IP: el administrador responde por el acceso y por la actualización del sistema anfitrión.

El cambio de organización es una mudanza de repositorio, no una garantía automática sobre la firma de cada APK, el paquete instalado o las instrucciones viejas. Comprueba la release del proyecto vigente y compara el canal de instalación. Si el instalador firmado por una tienda y el APK de GitHub no comparten firma, Android puede impedir una actualización encima de la app existente. No desinstales antes de revisar exportación y respaldo.

**Finamp** · [fuente oficial por nombre] · release 1.1.0, publicada 25-dic-2026; corte verificado 31-dic-2026 · estado: proyecto con release estable reciente según su página · push: fecha del release 25-dic; no se declara como último push total · licencia: MPL-2.0, archivo LICENSE · descripción oficial: reproductor de música para Jellyfin · recurso nuevo: releases, documentación de instalación y guía de servidor Jellyfin enlazada abajo · nota: no se levantó servidor ni se probó sincronización o descarga offline.

### Qué conservar si cambia el servidor

La biblioteca que vive en Jellyfin puede tener metadatos de servidor que no están dentro de tus archivos. Conserva originales fuera del servidor y exporta configuración siguiendo la documentación de esa versión. No supongas que la copia de una base por sí sola basta: la estructura de carpetas y las rutas también pueden importar. Una restauración se ensaya en una copia aislada antes de sustituir el servidor real.

Si una app móvil deja de conectar, apunta la versión de ambos extremos, la red usada, la hora aproximada y el mensaje exacto. El problema puede estar en DNS, certificado, proxy, acceso remoto, cuenta, actualización o una caída temporal. No pegues en foros tokens, contraseñas, nombres de usuario personales ni URL que incluyan claves. Comparte solo lo necesario y con datos sensibles borrados.

## Vídeo, audio y NewPipe

NewPipe es un front-end Android de varias fuentes; no es un servicio de música ni almacena por sí mismo un catálogo permanente. Su release oficial 0.29.4 fue publicada el 30 de diciembre de 2026. La nota oficial indica que esa versión no arregla todavía problemas de reproducción de YouTube y que el equipo trabaja en una solución. Esta es una condición relevante del corte y evita recomendarlo como salida fiable para escuchar desde ese servicio hoy.

El README del proyecto explica que NewPipe usa extractores y ofrece vías de instalación. La app y el extractor son piezas relacionadas, pero deben revisarse por separado en código, versión y licencia. El repo de NewPipe declara GPL-3.0-or-later en sus avisos; las dependencias pueden tener sus propias condiciones. El hecho de que el release sea reciente no elimina el estado de fallo que el proyecto advierte explícitamente.

Para probar una fuente, distingue tres resultados: el canal se abre, el listado carga y el audio se mantiene. Un listado que aparece no demuestra que una pista vaya a reproducirse. Si el proyecto declara interrupciones o cambios de backend, anótalos como limitación del momento. No saltes a un APK de issue o una compilación de una persona desconocida solo porque parezca resolver el problema.

**NewPipe** · [fuente oficial por nombre] · release 0.29.4, publicada 30-dic-2026; corte 31-dic-2026 · estado: release oficial reciente; las notas dicen que los problemas de playback de YouTube no están corregidos en esa versión · push: fecha de release 30-dic, no se presenta como último commit general · licencia del repositorio: GPL-3.0-or-later según los avisos del proyecto · descripción oficial: front-end libre de streaming para Android · recursos nuevos: README, releases y FAQ de instalación del proyecto · nota: esta ficha no certifica acceso ni reproducción de ninguna fuente.

## Podcasts y radio: RSS, episodios y emisiones

Un feed RSS de podcast describe episodios y sus direcciones. La app puede revisar el feed, descargar un episodio y recordar el punto de escucha. Si el productor cambia la URL o retira un archivo, la app puede conservar metadatos antiguos sin poder reproducirlo. Para reducir pérdida, exporta suscripciones con el formato que ofrezca tu reproductor y guarda aparte episodios que tengas derecho a conservar.

AntennaPod publica código, releases, instrucciones de importación/exportación y documentación para administrar suscripciones. La página oficial de releases marca 3.13.0 como Latest, publicada el 22 de noviembre de 2026. El README declara GPL-3.0. Esto identifica la release y licencia del proyecto en el corte, pero no demuestra que el paquete de cualquier tienda tenga la misma firma ni prueba cada función en un dispositivo.

Para la radio en vivo, apunta el nombre oficial de la estación, el sitio de origen y la hora de verificación. Un enlace directo puede ser un flujo temporal o depender de un reproductor web; que funcione una vez no prueba que sea permanente. No presentamos una lista de emisoras como “vivas” ni compartimos streams concretos. El recurso nuevo para empezar es la documentación oficial del cliente que uses y la página oficial de la emisora, cuando exista.

Un podcast y una radio no son lo mismo. El podcast suele ofrecer episodios con un archivo descargable; la radio transmite un flujo continuo y no siempre permite retroceder. La lista de suscripciones puede portarse; el audio puede no ser portable. En un viaje, prueba la descarga antes de salir y confirma el espacio, pero no conviertas un episodio protegido en un archivo distribuible.

### Ficha de alcance para audio hablado

**AntennaPod** · [fuente oficial por nombre] · release 3.13.0, publicada 22-nov-2026 y marcada Latest; corte 31-dic-2026 · estado: release estable visible en la página oficial · push: se cita fecha de release, no último commit general · licencia: GPL-3.0 según README y LICENSE del repo · descripción oficial: reproductor y gestor de podcasts para Android · recurso nuevo: documentación de suscripciones y exportación del proyecto · nota: no se verificó la firma de un artefacto de tienda ni se probaron feeds o episodios.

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

Prepara una carpeta temporal con seis copias borrables —etiquetas completas, una incompleta, portada embebida, dos títulos parecidos— y guarda originales e inventario aparte. Anota permiso y directorio: el reproductor puede usar el selector de medios o pedir acceso amplio, y el permiso no revela qué sale por red (sin auditoría aquí); si sobra, elige la opción documentada de carpeta.

Compara la app con un editor de metadatos: un artista en blanco puede ser la etiqueta, un índice viejo o el campo de agrupación («artista del álbum» y compilaciones no son universales); cambia una variable y reescanea. Exporta una lista pequeña e inspéctala fuera: rutas, URI de Android o identificadores remotos la atan a app o servicio. Restaura en carpeta o dispositivo aparte: cada ausencia es ruta rota, renombrado, referencia remota o permiso pendiente, y sin abrir lo restaurado no hay «respaldo exitoso», solo hipótesis.

### Prueba de un servidor propio sin abrirlo de más

Dentro de casa: identifica equipo servidor y usuario, usa cuenta de prueba sin administración en subcarpeta pequeña autorizada y anota versión de servidor (panel) y cliente (información), sin capturar red ni cuenta. Prueba navegar, reproducir y cerrar sesión; si falla, cambia una condición —Wi-Fi/datos, otra pista, cliente actualizado, cuenta sin filtro— y anota mensaje, hora y versiones. Que suene en casa no prueba la escucha sin red: el modo avión se ensaya con una copia, distinguiendo caché de descarga.

El acceso remoto es aparte: la guía de Jellyfin cubre el servidor; proxy, DNS, cortafuegos y TLS dependen de tu casa. No abras puertos por tutoriales: entiende qué expones, cómo revertir y que un túnel es otro proveedor que mantener. Para otra persona, cuenta limitada aparte, revocación definida y comprobación de qué reproducciones quedan registradas y quién las lee. Host al día, copia fuera del servidor —no en el mismo disco— y restauración ensayada.

### Qué significa una lista guardada

«Lista» puede ser secuencia en la app, M3U, colección sincronizada de una cuenta, favoritos del servidor o relación de episodios: pregunta el tipo antes de moverla. Un export puede llevar solo títulos y rutas, sin audio; los identificadores remotos reimportan, pero un backend cambiado puede no resolverlos. Guarda el export fechado con la versión creadora, sin editar codificación ni separadores a ciegas; si exporta una carpeta, consérvala entera, e importa en perfil nuevo.

«Sin conexión» es ambiguo: caché temporal, descarga sujeta a cuenta, copia para modo avión o archivo normal. Revisa dónde se guarda, cómo se borra y en qué condiciones; la etiqueta no decide derechos ni garantiza que sobreviva a limpiar datos o reinstalar.

### Radio: reconocer una dirección temporal

Botón web, dirección de flujo y enlace de directorio pueden ser tres destinos: testigo temporal en el botón, flujo que cambia si la emisora migra de proveedor. Anota página oficial y fecha, sin publicar credenciales ni parámetros privados. Si el sitio no ofrece la dirección para reproductores externos, no inventes la ruta desde su estructura; si exige autenticación, respeta el acceso documentado, y una URL suelta sin origen ni permisos no es fuente oficial. Aquí no se revisaron flujos ni se recomiendan listas de terceros.

La emisión continua consume conexión y datos; el podcast descargado los ahorra solo si feed y productor permiten bajarlo. Guardar no es redistribuir: lo de pago o restringido se conserva según condiciones de su autor.

### Podcast: seguir, bajar y recuperar suscripciones

La suscripción apunta a un feed que describe episodios cambiantes. Exporta los feeds —OPML u otro formato de tu app— a una carpeta respaldada: reconstruyes qué seguías, no los archivos pasados ni el punto de escucha. Antes de cambiar importa pocas suscripciones de prueba y distingue «descargar automáticamente», «al suscribirse», «guardar una vez» y «mantener», con su retención. Si un episodio falla, anota si cambió el feed, si la descarga quedó incompleta o si Android retiró el almacenamiento; no borres datos antes de exportar y verificar rutas recuperables.

El historial revela intereses —a veces salud, trabajo o política—: si sincronizas, averigua servicio y cuenta. «Abierto» no dice la telemetría de una build: exige evidencia de esa build y sus dependencias.

### Tabla para registrar una prueba reversible

| Campo | Qué anotar | Ejemplo neutral |
|---|---|---|
| Fecha y hora | cuándo observaste | 31-dic-2026, 18:00 |
| App y canal | nombre y origen del instalador | release oficial |
| Versión | número que muestra la app | dato leído, no recordado |
| Dispositivo | modelo y Android, sin identificadores | teléfono de prueba |
| Fuente | local, servidor, feed o catálogo | carpeta temporal autorizada |
| Acción | pasos pequeños y repetibles | abrir carpeta, reproducir 30 s, pausar |
| Resultado | lo visto, separado de la causa | pista aparece; al pausar no retoma |
| Evidencia | captura recortada, log limpio o ruta de copia | imagen sin cuenta ni token |
| Reversión | cómo volver atrás | quitar carpeta de ensayo y borrar copias |

No publiques datos personales con esta tabla: busca `token`, `auth`, `cookie`, `email` e IP antes de adjuntar, y si no sabes qué contiene, no lo publiques entero.

### Diagnóstico por síntomas sin saltar a conclusiones

**Sin audio tras buscar.** Lista disponible y entrega fallida son cosas distintas: revisa aviso oficial del proyecto, conexión y estado del servicio, un ajuste por vez, sin concluir suspensión sin mensaje.

**Reproduce y luego no encuentra el archivo.** Revisa ubicación, permiso y si se movió; una URI temporal de Android puede perderse al cambiar de carpeta. Prueba una copia con el selector antes de ampliar permisos.

**La lista restaurada queda vacía.** Compara formato, rutas, identificadores y cuenta: pudo conservarse la estructura sin el contenido. Guarda el export y reintenta con pocos ítems.

**En casa sí, desde fuera no.** Separa DNS, TLS, cortafuegos, proxy, móvil y cuenta; no publiques el panel para probar, y no abras un acceso que no sepas cerrar.

**Radio en el navegador sí, en el reproductor no.** Suele ser dirección temporal, formato distinto o encabezados exigidos: vuelve a la página oficial.

**El episodio aparece pero da error.** Mira la fecha del feed y si el archivo responde en la página del productor; guardar uno con permiso y probar sin datos separa streaming de descarga.

**Android detiene la reproducción.** Anota versión, batería y acción: el segundo plano varía por fabricante. No desactives todas las protecciones: concede solo la excepción necesaria.

**La actualización no instala encima.** No borres datos aún: comprueba firma compatible, canal y guía de migración, y exporta tu base antes de desinstalar.

### Lectura del estado de un proyecto

Una release es un evento fechado; un commit, una modificación; un issue, una conversación; una respuesta automática, no necesariamente una decisión humana. «Activo» pide releases o mantenimiento contextual; «detenido», el anuncio con su fecha; sin anuncio, «no confirmado». En un fork coteja dueño, commits (fecha y naturaleza), ramas, releases reproducibles, licencia conservada y relación declarada con el original: nombre parecido o genérico no lo hace oficial salvo que el original lo diga, y que el README invite a descargar no prueba que el binario sea su fuente.

### Licencias: una lista de comprobación breve

Lee el `LICENSE` de la etiqueta o commit pertinente, no solo la insignia del README: dependencias con avisos separados, términos añadidos por el distribuidor y marca o logotipo fuera del código. La licencia del software no autoriza copiar catálogos, letras, portadas ni grabaciones de terceros. Al cambiar de organización, comprueba si la licencia se mantiene, quién retiene el repo original y qué suma o firma tienen las releases; no atribuyas la licencia del conjunto a cada componente sin lista de dependencias. Redistribuir exige la licencia exacta; esto no es asesoría jurídica.

Si no puedes asociar la licencia al artefacto, registra el hueco como «licencia no verificada para esta build»; y si el APK viene de otra fuente que un repo GPL, verifica el vínculo antes de llamarlo binario del proyecto.

### Lista de salida antes de confiar una biblioteca

- ¿Dónde viven los originales y hay copia independiente?
- ¿Puedo exportar listas, suscripciones o configuración sin abrir la app?
- ¿Probé restaurar en carpeta o perfil separado?
- ¿Identifiqué fuente y canal de la build?
- ¿La versión anotada es estable, beta o nightly?
- ¿El servidor recibe solo permisos y cuentas necesarios?
- ¿Puedo revocar accesos y cerrar conexiones externas?
- ¿Sé qué contiene un registro antes de publicarlo?
- ¿La licencia revisada es la del código/artefacto del que hablo?
- ¿Sé qué depende de una API externa cambiante?

Un «no» marca la pieza reversible que falta antes de confiar la única copia o una cuenta sensible; si la documentación no la resuelve, déjala abierta.

### Recomendación por situación, con límites

Para alguien que ya tiene una carpeta de audio, comienza con una app local y una copia pequeña. Revisa etiquetas y lista antes de importar toda la colección. Para alguien que usa una biblioteca de casa, primero comprueba si el servidor está administrado, actualizado y respaldado; después agrega el cliente móvil. Para quien quiere catálogo remoto, registra el backend y la fecha, y conserva una ruta alternativa que no dependa del mismo servicio.

Para podcasts, exportar feeds suele ser más importante que cambiar colores del reproductor. Para radio, guarda el sitio oficial de la emisora y la fecha de la URL si la publicación la ofrece. Para descubrir audio de servicios de vídeo, lee el estado del extractor en la versión actual, porque cambios remotos pueden romper flujos sin que el teléfono haya cambiado. Para una persona que solo necesita un archivo ocasional, el reproductor del sistema quizá sea suficiente.

No hay que instalar un paquete de apps para cubrir todo. Mantener menos cuentas, menos fuentes y menos componentes puede hacer más fácil saber qué falla. Si tienes una necesidad combinada, por ejemplo listas remotas y MP3 locales, comprueba explícitamente que el cliente soporta ambos modelos; que dos apps compartan nombre o linaje no asegura que tengan funciones equivalentes.

La pregunta práctica final es: “si mañana esta app desaparece, ¿qué pierdo?”. Si la respuesta es “solo la interfaz”, ya tienes archivos y listas exportadas. Si pierdes catálogo, historial o acceso a servidor, identifica cómo recuperarlos. Si no puedes saberlo, no guardes allí la única versión de algo importante.

## 📤 Compartir sin enlaces

Fuentes oficiales citadas por nombre: Metrolist (releases, README y licencia); SimpMusic (README, releases e información de licencia); YumaPlayer (README, releases, licencia y aviso de privacidad); OuterTune (repositorio, releases y aviso de mantenimiento del mantenedor); Auxio (releases y licencia); Finamp (repositorio actual, releases y licencia); Jellyfin (documentación del servidor); NewPipe (README, releases y preguntas de instalación); AntennaPod (repositorio, releases y documentación). Busca cada nombre desde el sitio oficial antes de descargar, y confirma fecha, canal, firma y licencia de la build exacta. Esta versión omite direcciones para que la plataforma no las convierta en enlaces automáticos.

— ¿La lista de reproducción se fue de paseo?
— Que vuelva con el recibo de exportación.

La Bandita informa a partir de fuentes fechadas.

La música puede cambiar de puerta; guarda clara la ruta que sí controlas.

**Nota del corte — 31-dic-2026:** fichas y estado se revisaron para esta fecha; las direcciones remotas requieren nueva comprobación antes de uso futuro.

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
