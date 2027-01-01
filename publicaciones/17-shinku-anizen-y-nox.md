# Publicación 17 — ShinKu, AniZen y Project Nox: manga, anime y catálogo

La Bandita · 31 de diciembre de 2026

🗺️ Mapa de esta guía
├── ⚡ En una página
├── ShinKu: lector de manga y cómic
├── AniZen: cliente de anime en video
├── Project Nox: catálogo publicado
├── Comparativa: elegir, combinar o parar
├── Licencias, procedencia y cuidado
├── Tutorial de evaluación en casa
├── 🧾 Lo que se probó
├── ⚖️ Veredicto
├── 🕳️ Huecos declarados
├── 🔁 Actualización y vigencia
└── ❓ Preguntas frecuentes

## ⚡ En una página

Esta guía mira tres piezas que suelen aparecer juntas en conversaciones del hobby geek, pero que resuelven trabajos distintos. ShinKu es un lector Android enfocado en manga, cómic e imagen; AniZen es un cliente Android para anime y video; Project Nox, en el alcance de esta nota, es el catálogo publicado en el repositorio de extensiones de anime de su organización. Un catálogo enumera fuentes para clientes compatibles: no es por sí solo un reproductor ni una biblioteca de capítulos.

El corte documental es el 31 de diciembre de 2026. Revisamos repositorios, licencias declaradas, README y páginas de releases públicas. El método fue análisis documental y estático en un entorno sin builds de aplicaciones; no instalamos estas apps ni probamos reproducción, lectura, descargas, extensiones o rendimiento en dispositivo. Las recomendaciones que siguen son hipótesis de encaje basadas en lo publicado, con ese límite a la vista.

La pregunta práctica no es cuál gana una competencia imaginaria: es qué tarea tienes. Para leer páginas, evalúa ShinKu. Para ver video, evalúa AniZen con medios cuya procedencia y autorización puedas establecer. Si ya elegiste un cliente compatible y necesitas un catálogo de anime, estudia Project Nox como una fuente de índices. Si no puedes verificar de dónde viene el contenido, quién mantiene el componente o qué licencia tiene, la decisión responsable es detener la instalación y buscar información primaria.

## ShinKu: lector de manga y cómic

### Qué es y a quién puede servir

ShinKu se presenta como un fork Android de la familia Mihon/TachiyomiSY centrado en lectura de manga. Para quien organiza series en el teléfono, alterna lectura local y fuentes conectadas, o quiere ajustar la experiencia del lector, un fork de esta clase puede reunir biblioteca, páginas, seguimiento y configuración en una sola app. Eso describe el tipo de problema que intenta resolver; no demuestra que cada función anunciada trabaje bien en cada teléfono o versión.

El alcance de esta ficha se queda en manga, cómic e imagen. No incluimos novelas ligeras, visuales, películas ni anime en la evaluación de ShinKu. Tampoco suponemos que tener un lector permita acceder legalmente a cualquier obra. La aplicación, sus extensiones y los sitios a los que una extensión se conecta son capas distintas y pueden tener responsables y condiciones diferentes.

### Ficha documental al corte

**ShinKu** · https://github.com/Harrys-HQ/ShinKu · ★64 (GitHub, corte 31-dic-2026) · versión pública observada: 2.8.12 (21-dic); 2.8.13-preview.1 preliminar (22-dic) · push: fecha del último commit no visible en la página consultada (comprobado 31-dic-2026) · licencia declarada: Apache-2.0 · descripción del repo: “a modern, rebranded, and enhanced fork of TachiyomiSY/Mihon, designed for a immersive and intelligent manga-reading experience.” · nota de casa: se consultaron página del repo y releases el 31 de diciembre de 2026; el README anuncia funciones, no una prueba nuestra de funcionamiento. Enlace de releases y licencia: https://github.com/Harrys-HQ/ShinKu/releases y https://github.com/Harrys-HQ/ShinKu/blob/main/LICENSE.

El dossier local de diciembre habla de `Alex17273747576777/ShinKu`; las páginas públicas consultadas para esta pieza están en `Harrys-HQ/ShinKu`. No tratamos ambos nombres como prueba de continuidad, propiedad o identidad. El dato de la ficha corresponde solo a la página pública abierta en la fecha del corte. Si el lector tiene una instalación procedente de otro repo, debe revisar la URL exacta que esa instalación usa antes de actualizar o restaurar datos.

### Lectura honesta: fortalezas, límites y riesgos

Como lector, la propuesta puede interesar a quien quiere personalizar la lectura y mantener una biblioteca local organizada. El historial público de releases muestra cambios concretos relacionados con manejo de páginas, estabilidad del lector, recomendaciones en pantalla de manga y exportación de capítulos descargados a PDF. Eso hace más verificable la dirección del proyecto que una descripción puramente aspiracional. Aun así, un changelog es una declaración del mantenedor: no equivale a benchmark, auditoría ni prueba independiente.

El límite más importante es la dependencia de fuentes externas cuando se navega en línea. La app no puede garantizar que un sitio permanezca disponible, que una traducción tenga autorización, que los metadatos sean correctos o que una extensión no cambie de comportamiento. La compatibilidad con una extensión tampoco certifica el sitio al que apunta. Para archivos propios o autorizados, una lectura local reduce esa dependencia, aunque sigue siendo necesario cuidar copias, almacenamiento y permisos del teléfono.

Los dossiers de análisis estático del checkout local de diciembre encontraron áreas por medir en biblioteca grande, duplicados y operaciones de backup. Esos hallazgos se refieren al árbol y commit citados en esos informes, no se trasladan automáticamente a otra rama o al repo público actual. Sirven como preguntas de evaluación —¿se sostiene la biblioteca con tus datos?, ¿puedes exportar y restaurar sin pérdida?—, no como sentencia de que la versión actual falla. No hemos ejecutado Gradle ni reproducido escenarios.

Riesgos prácticos: elegir un APK de un espejo desconocido, confundir una pre-release con la versión estable, restaurar una copia sin verificar compatibilidad, otorgar permisos que no hacen falta para tu uso, o instalar una extensión solo porque aparece en un índice. En cualquier fork Android, la firma del paquete, el canal de distribución, los permisos, la política de actualización y la procedencia de extensiones merecen revisión propia. Un código abierto ayuda a inspeccionar; no significa que cada usuario haya auditado cada cambio.

### Primeros pasos responsables

1. Abre el repositorio oficial que quieres evaluar y confirma que el nombre de la organización coincide con el canal que te recomendaron. Anota la URL completa y fecha. Si no puedes establecer la procedencia, no instales todavía.
2. En releases, distingue la etiqueta estable de una marcada como pre-release. Al corte, la página mostraba 2.8.12 y una 2.8.13-preview.1. Esa observación puede quedar desactualizada; vuelve a mirar antes de descargar.
3. Lee licencia, instrucciones y notas de versión. Comprueba arquitectura del dispositivo y firma o sumas cuando el proyecto las publique. No instales APK de anuncios, mirrors, paquetes modificados ni enlaces reenviados sin origen demostrable.
4. Empieza con contenido local propio o autorizado. Crea una biblioteca de prueba pequeña, abre páginas, cambia orientación y tamaño de texto, y comprueba el comportamiento de pantalla sin entregar permisos innecesarios.
5. Antes de migrar una biblioteca, guarda una copia y prueba la restauración con unos pocos elementos no críticos. Anota versión de origen, versión destino y qué se recuperó. No des por compatible un backup solo porque dos apps comparten ancestros.
6. Si una función depende de extensiones, evalúa cada capa por separado: quién publica el catálogo, quién mantiene el paquete, a qué sitio se conecta y qué permiso o dato requiere. Si una pieza no se puede identificar, pausa.

El orden importa porque una app de lectura no reemplaza una licencia de obra ni una copia de seguridad comprobada. Una instalación limpia con una prueba pequeña cuesta menos que descubrir tarde que el archivo importante quedó inaccesible o que el origen del paquete no era el esperado.

### Reseña y veredicto condicionado

Nuestra reseña documental es favorable a probar ShinKu si tu necesidad concreta es leer manga, cómic o imágenes en Android y aceptas evaluar un fork con cambios propios. El repositorio ofrece señales útiles para comenzar una revisión —licencia declarada, releases fechados, descripción clara del campo— y el historial público enumera trabajo en el lector. La parte no resuelta es la experiencia real en tu dispositivo y la procedencia de cualquier fuente externa que decidas añadir.

Recomendación condicionada: considéralo cuando quieras un lector configurable, estés dispuesto a mantener tus archivos y copias bajo tu control, y puedas instalarlo desde el canal oficial verificado. Evítalo como primera opción si necesitas soporte garantizado, no puedes identificar el APK, quieres que una app te asegure derechos de una obra, o dependes de funciones cuya prueba no has hecho. No recomendamos habilitar fuentes por impulso ni basar una migración importante en una descripción de release.

## AniZen: cliente de anime en video

### Qué es y a quién puede servir

AniZen se describe como un cliente personal para anime y películas en Android. En este análisis lo tratamos solo como cliente de anime/video: biblioteca, reproducción y manejo de episodios cuando el proyecto los documenta. No es un catálogo de derechos ni una autorización para acceder a material. Según el origen del video, pueden intervenir servicios y sitios de terceros, y la disponibilidad puede variar o desaparecer.

Puede interesar a alguien que quiere organizar seguimiento y reproducción en una app, comparar controles del reproductor o gestionar descargas de una fuente legítima. La documentación pública y los releases recientes mencionan controles de concurrencia de descarga por fuente y cambios al flujo de reproducción. Son elementos publicados por el propio proyecto, no comprobaciones de fluidez, calidad, seguridad, compatibilidad con todos los videos ni funcionamiento de sitios externos.

### Ficha documental al corte

**AniZen** · https://github.com/salmanbappi/AniZen · ★215 (GitHub, corte 31-dic-2026) · versión pública observada: v1.2.1 (26-dic) · push: fecha del último commit no visible en la página consultada (comprobado 31-dic-2026) · licencia declarada: Apache-2.0 · descripción del repo: “A personal anime & movie client for Android.” · nota de casa: página de releases y licencia revisadas el 31 de diciembre de 2026; no se probó APK, streaming ni descarga. Enlaces de release y licencia: https://github.com/salmanbappi/AniZen/releases y https://github.com/salmanbappi/AniZen/blob/master/LICENSE.

La licencia del cliente cubre el código del repositorio según su archivo LICENSE. No extiende automáticamente derechos sobre series, películas, subtítulos, imágenes, servidores o plugins de terceros. Una release firmada o publicada oficialmente permite estudiar su origen, pero no confirma que una fuente audiovisual sea legal, segura o estable.

### Lectura honesta: fortalezas, límites y riesgos

La ficha técnica pública identifica a AniZen como aplicación Android para anime y video, y su historial muestra iteración frecuente. La release v1.2.1 fechada el 26 de diciembre describe cambios de controles de concurrencia, reproductor y descargas. Para una persona que ya tiene una fuente autorizada y necesita una interfaz de cliente, esa amplitud publicada puede justificar una evaluación práctica. No alcanza para afirmar que cada función corresponde a la plataforma o a la fuente que usas.

El costo de esa flexibilidad es que el cliente no controla necesariamente los servidores, enlaces, subtítulos ni disponibilidad de medios. Si una reproducción abre una página externa, si un plugin pide acceso adicional o si un enlace redirige, cada salto cambia quién procesa los datos. Un nombre visible en la app no sustituye la comprobación del dominio y del responsable real. Evita poner credenciales, códigos de sesión o información personal en un origen que no hayas verificado.

Una página de releases puede destacar correcciones y cambios, pero el lenguaje promocional del changelog no es una medición independiente. No afirmamos «sin anuncios», «seguro», «siempre disponible» ni compatibilidad universal. La app puede requerir una versión de Android concreta, una arquitectura adecuada, conexión suficiente, códecs compatibles y permisos coherentes con tu uso. Estos requisitos deben leerse en la documentación del build que vayas a instalar; no inferimos los detalles que no comprobamos.

En el informe local de AniZen se anotan reglas de integración y ausencia de builds locales en el entorno de auditoría. Ese antecedente no prueba el comportamiento del APK público de diciembre. Por eso esta reseña no usa las observaciones del checkout anterior como puntuación actual. La evaluación correcta separa repositorio, artefacto, reproductor, sitio fuente y licencia del contenido.

### Primeros pasos responsables

1. Comprueba el repo `salmanbappi/AniZen`, su release más reciente y la fecha visible. Al corte se observó v1.2.1 del 26 de diciembre de 2026; revisa de nuevo antes de descargar.
2. Lee la licencia del cliente, el README y los requisitos de Android publicados. Elige un paquete que corresponda a tu arquitectura únicamente cuando la página oficial lo explique. No uses enlaces de APK repostados en chats.
3. Antes de añadir fuentes, identifica al operador del sitio, su aviso legal y el tipo de contenido. Si no encuentras una licencia o autorización clara, no concluyas que el acceso es legítimo por estar dentro de la app.
4. Haz una prueba con un video local o una fuente cuya autorización ya conozcas. Evalúa controles, subtítulos, audio, rotación, consumo de datos y salida del reproductor; una prueba no demuestra seguridad general.
5. Revisa los permisos del sistema y desactiva los que no sean necesarios para la función que estás probando. No concedas accesibilidad, administración, archivos completos o credenciales por una instrucción genérica de un tercero.
6. Si un componente propone descargar, instalar o actualizar otro paquete, detente y revisa el origen, firma, licencia y motivo. No aceptes una actualización que no puedas atribuir al responsable esperado.

La guía aquí es un protocolo de evaluación, no una receta para localizar contenido no autorizado. Puedes comparar interfaz y controles sin añadir fuentes dudosas ni compartir enlaces a obras. Si una fuente deja de responder, eso es una limitación de disponibilidad; no se resuelve rebajando la comprobación de procedencia.

### Reseña y veredicto condicionado

La reseña documental de AniZen queda en «candidato para probar con una fuente legítima conocida». El repo y su release reciente permiten inspeccionar una versión concreta y sus notas. En nuestra mesa no se construyó ni instaló la app, así que no ponemos nota al reproductor, autonomía, calidad de imagen, estabilidad ni privacidad efectiva.

Recomendamos considerarlo si buscas un cliente de anime/video para Android, puedes verificar el artefacto y tienes contenido o fuente autorizada que usar en la prueba. No lo recomendamos como atajo para obtener obras, como prueba de legalidad, ni para una persona que no puede distinguir un APK del proyecto de una copia. Si solo quieres mantener una lista de títulos, quizá una herramienta de seguimiento o un catálogo de referencia baste; no necesitas habilitar reproducción.

## Project Nox: catálogo publicado

### Qué es y qué queda fuera

Project Nox aquí significa únicamente `ProjectNox-org/anime-extensoes`, el catálogo publicado en su branch `repo`, tal como aparece en el README revisado. Su función declarada es ofrecer índices de extensiones de anime para Aniyomi, Anikku y apps compatibles. Añadir un catálogo deja que una app compatible consulte un índice; no instala automáticamente una extensión y no convierte al catálogo en reproductor.

El README enumera tres formatos: `index.pb`, `index.json` e `index.min.json`. El mismo README describe `index.pb` como formato principal Protobuf v2, menciona JSON completo y JSON mínimo como alternativas y explica rutas manuales distintas. También documenta la sincronización para ese repositorio: el estado publicado de extensiones y actualizaciones se refleja al actualizar la lista en la app; el README describe CI y actualizaciones del catálogo. Eso no demuestra que cada elemento individual esté actualizado, funcione o tenga una licencia concreta. No hacemos inventario ni evaluación de extensiones individuales en esta pieza.

### Ficha documental al corte

**Project Nox · anime-extensoes** · https://github.com/ProjectNox-org/anime-extensoes · ★12 (GitHub, corte 31-dic-2026) · versión: catálogo en branch `repo` (31-dic), sin número único de release verificado; archivos `index.pb`, `index.json` e `index.min.json` observados en la documentación y árbol el 31 de diciembre de 2026 · push: ProjectNox-org/anime-extensoes figura actualizado el 21-dic-2026 en GitHub Topics; no se recuperó la fecha del commit de la branch `repo` · licencia declarada: AGPL-3.0 · descripción del repo: “Catálogo oficial e gratuito de extensões de anime do Project Nox para Aniyomi, Anikku e aplicativos compatíveis.” · nota de casa: la licencia del repo no asigna por sí sola licencia uniforme a cada obra, sitio o componente indexado. README, licencia y branch se comprobaron el 31 de diciembre de 2026. Enlaces: https://github.com/ProjectNox-org/anime-extensoes/blob/repo/README.md y https://github.com/ProjectNox-org/anime-extensoes/blob/repo/LICENSE.

### Lectura honesta y evaluación

El beneficio funcional de un catálogo separado es que una app compatible puede recibir una lista de extensiones sin que el usuario tenga que copiar cada paquete individualmente. Tener formatos alternos puede mejorar compatibilidad con clientes que esperan esquemas distintos. Esas son funciones del catálogo y del cliente que lo consume; el README no autoriza a atribuirle reproducción, recomendaciones de anime, respaldo de biblioteca ni una garantía de disponibilidad.

El riesgo está en confundir tres afirmaciones: «el repositorio está publicado por esta organización», «el cliente pudo leer el índice» y «cada extensión es segura y legal». La primera se verifica por URL y titularidad visible del repo; la segunda requiere probar el cliente; la tercera exige revisar paquete, mantenedor, permisos, código y sitio de destino uno por uno. Esta guía solo sostiene la primera y describe lo que declara el README sobre formatos y actualización. No comprobamos la sincronización mediante una app ni inspeccionamos paquetes individuales.

Hay además una diferencia entre licencia de software y permiso para distribuir una obra. AGPL-3.0 es la licencia declarada para el repositorio/código conforme al archivo de licencia; no debe leerse como licencia de todos los videos o páginas a los que una extensión pueda dirigir. Las piezas heredadas pueden conservar licencias o avisos propios. Antes de instalar o contribuir, lee los avisos pertinentes y no redistribuyas material audiovisual sin autorización.

### Primeros pasos, sin instalar a ciegas

1. Confirma que el repositorio sea exactamente `ProjectNox-org/anime-extensoes` y lee el README de la branch `repo`; no sigas una URL abreviada de procedencia desconocida.
2. Comprueba qué formato admite el cliente que ya tienes. El README publica `index.pb`, `index.json` y `index.min.json`; son representaciones de índice, no tres aplicaciones ni garantía de que cualquier fork las acepte.
3. Si decides añadir el catálogo, copia la URL desde el README oficial, verifica que el cliente muestre el repositorio esperado y revisa el nombre y la ficha de cada extensión antes de instalarla.
4. No tomes el rótulo «oficial» como auditoría técnica de cada paquete. Si el cliente expone permisos, origen, versión o firma, revísalos. Si no puedes hacerlo, limita la prueba o no instales.
5. Comprueba de forma manual si el catálogo se actualiza en tu cliente y anota fecha/resultado. El README describe sincronización al refrescar, pero el comportamiento real depende del cliente y de red.
6. Revisa por separado la fuente web a la que te conecte una extensión. El catálogo no otorga una licencia del contenido ni hace desaparecer cookies, redirecciones o datos que maneje el sitio externo.

### Reseña y veredicto condicionado

Como índice publicado, Project Nox puede tener sentido para quien ya usa una aplicación compatible y necesita consultar ese catálogo concreto. La recomendación queda condicionada a verificar URL, compatibilidad y extensiones individualmente. Si no tienes cliente compatible, buscas un reproductor o no puedes investigar el destino de una extensión, el catálogo no resuelve tu necesidad por sí solo.

No evaluamos el estado de ninguna extensión individual, no afirmamos que esté disponible hoy y no publicamos enlaces directos a paquetes. La lista del repo puede cambiar después del corte. El criterio responsable es hacer una prueba pequeña, observar lo que la app solicita y detenerse si el origen o el permiso no queda claro.

## Comparativa: elegir, combinar o parar

| Necesidad observable | Pieza que puede encajar | Qué verificar antes de decidir |
|---|---|---|
| Leer capítulos, cómic o páginas de imagen en Android | ShinKu | Origen del APK, licencia del cliente, versión, copia de biblioteca y procedencia de cada fuente |
| Reproducir anime en video con una fuente autorizada | AniZen | Requisitos, origen del paquete, permisos, responsable del servidor y licencia del contenido |
| Añadir un índice de extensiones a un cliente compatible | Project Nox | URL oficial, formato aceptado por el cliente y cada extensión por separado |
| Guardar una lista de títulos sin leer ni reproducir | Ninguno necesariamente | Si una lista local o un catálogo de metadatos basta, evita instalar capas que no usarás |
| No poder averiguar quién publica el paquete o qué sitio recibe tus datos | Ninguno por ahora | Pausa; no conviertas la falta de evidencia en permiso |

Pueden coexistir en un teléfono porque sus tareas son diferentes: ShinKu para leer páginas, AniZen para una experiencia de video y Project Nox como catálogo para un cliente compatible. Coexistir no significa que estén integrados entre sí, que compartan cuentas, que se recomienden contenido mutuamente o que todos deban instalarse. No encontramos evidencia suficiente para afirmar una integración directa entre los tres, así que la guía no la presupone.

La comparación justa usa la misma pregunta para todos: ¿qué tarea resuelve, qué datos o permisos introduce, quién mantiene cada capa y qué pasa si deja de funcionar? Un lector puede ser excelente para archivos locales y aun así depender de una extensión para una fuente remota. Un cliente de video puede abrir una reproducción y aun así no determinar si el sitio tiene permiso para distribuirla. Un índice puede estar disponible y aun así incluir componentes que cada usuario debe investigar. Las etiquetas de proyecto no borran esas diferencias.

También puede ser razonable elegir ninguno. Si tu teléfono no soporta la versión requerida, si no quieres instalar APK fuera de un canal que controles, si no tienes permiso para el contenido o si no entiendes qué hace un complemento, esperar es una decisión completa. Una guía útil debe reducir pérdida de tiempo y riesgo de equivocarse; no debe convertir cada curiosidad en una instalación.

## Licencias, procedencia y cuidado

El código abierto y la licencia no responden todas las preguntas. Apache-2.0 en un cliente describe condiciones para usar/modificar ese código; AGPL-3.0 en un catálogo describe condiciones del proyecto cubierto por esa licencia. Ninguna otorga automáticamente derecho sobre series, scans, subtítulos, carátulas o páginas alojadas en otra parte. Lee avisos de terceros y respeta la legislación aplicable en tu lugar.

Una cadena de procedencia puede tener varias manos: organización que publica una app, servicio de releases que aloja el APK, mantenedor de una extensión, operador del sitio web y titular del contenido. Verifica cada salto que importe para tu caso. Comprueba dominio, fecha, licencia, firma y permisos cuando haya evidencia disponible. No pegues contraseñas ni tokens en un sitio sugerido por un mensaje; no instales un certificado o perfil de configuración sin comprender qué cambia.

Seguridad razonable significa limitar permisos al uso previsto, mantener copias de datos locales, instalar actualizaciones desde el canal identificado y revisar cambios antes de automatizar. No significa que esta publicación pueda certificar la app ni prometer protección. Un análisis estático de código ayuda a formular preguntas, pero tampoco reemplaza una revisión de artefacto, pruebas dinámicas y auditoría de servicios externos.

Para una comunidad, reportar una fuente caída no es lo mismo que reportar una vulnerabilidad. Comparte el nombre del proyecto, versión, fecha, comportamiento y pasos inocuos de reproducción; oculta credenciales, datos personales y enlaces que puedan difundir material no autorizado. Usa los canales oficiales de incidencias que mantiene cada proyecto y respeta sus reglas. No se promete aquí que alguien responderá ni que el informe se atenderá.

## Tutorial de evaluación en casa

Este recorrido sirve para comparar sin convertir una lectura en recomendación automática. Separa la evaluación en cuatro capas: aplicación, artefacto, servicio externo y contenido. Escribe una nota breve por capa. Si una capa no se puede comprobar, márcala como pendiente en vez de trasladar su confianza a las demás.

**Paso A: define la tarea.** Escribe una frase concreta: «quiero leer mis archivos de cómic», «quiero reproducir un video autorizado» o «mi cliente necesita un índice». Si la frase mezcla lectura, video y descarga, sepárala en tareas. Esa separación evita instalar un catálogo cuando solo necesitas una biblioteca local o dar permisos de archivos a una app que no los requiere.

**Paso B: fija la fuente.** Abre el repositorio oficial desde una URL que puedas volver a escribir. Confirma propietario, rama, release, etiqueta y licencia. Anota el día. Una etiqueta que dice preview es candidata a pruebas, no sustituto silencioso de estable. Si las páginas se contradicen, conserva el dato como no resuelto y no elijas la interpretación más conveniente.

**Paso C: prepara una prueba pequeña.** Usa archivos propios o un recurso cuya autorización conoces. No pongas tu colección principal, una cuenta sensible ni una copia única en la primera prueba. Anota versión de Android, arquitectura, versión de app y permisos concedidos. Haz una sola modificación a la vez para saber qué cambió el resultado.

**Paso D: mira el efecto observable.** Para lector: abre una imagen, cambia página y orientación, cierra y vuelve a abrir. Para video: reproduce un medio local o autorizado, prueba pausa, audio, subtítulos y salida. Para catálogo: comprueba si el índice se añade y si la app muestra una fecha o versión; no instales extensiones durante la primera comprobación. El resultado solo describe ese escenario.

**Paso E: revisa la frontera de datos.** Mira qué se guarda localmente, qué conexión aparece y qué permiso pide Android. Si no entiendes un permiso, busca su explicación en documentación primaria antes de concederlo. Si un componente solicita iniciar sesión en un sitio desconocido o redirige a otro dominio, detén la prueba y registra el dominio sin compartir credenciales.

**Paso F: decide con un umbral propio.** Puedes seguir, repetir con más casos, dejarlo para después o descartar la herramienta. Anota qué evidencia te haría cambiar de opinión. No uses una sola prueba exitosa como garantía; tampoco conviertas un error aislado en prueba concluyente de que todo el proyecto está roto.

Ejemplo: una persona quiere guardar cómics propios y ver una serie que ya tiene autorizada. Primero prueba ShinKu con tres archivos no críticos; luego evalúa AniZen con un video local, sin configurar fuentes externas; no instala Project Nox porque no necesita un índice. Si más adelante elige un cliente compatible y quiere comparar catálogos, revisa Project Nox por separado. La secuencia reduce variables y conserva una decisión reversible.

### Cuaderno práctico: diez decisiones pequeñas antes de recomendar

#### Caso de evaluación: Lector de archivos locales

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. No hay catálogo obligatorio para abrir una imagen local. Antes de mover una colección, prueba una copia pequeña, confirma orden de páginas y conserva el original. La pregunta clave es si la biblioteca importa tus nombres y carpetas de manera comprensible.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Lector de fuentes remotas

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. El lector y la fuente son dos responsables distintos. Una página disponible hoy puede cambiar mañana; documenta dominio y condiciones de uso, limita datos y evita considerar la extensión como permiso sobre la obra.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Colección con respaldo

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. Un botón de exportar no demuestra una restauración correcta. Prepara una copia secundaria, confirma que el archivo abre y ensaya una restauración no crítica antes de depender de ella.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Lectura accesible

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. Observa tamaño de página, contraste, orientación, lectura vertical u horizontal y controles de navegación. Una descripción de funciones no responde si el gesto o la pantalla sirve a tus necesidades concretas.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Video local

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **AniZen**, pero la semejanza no sustituye una prueba. Prueba primero un archivo propio para separar calidad del reproductor y estabilidad de una página web. Registra subtítulos, pistas de audio, pausa, rotación y salida; no generalices de un códec a todos.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Video desde fuente autorizada

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **AniZen**, pero la semejanza no sustituye una prueba. Revisa quién sirve el medio, qué datos recibe y bajo qué términos se ofrece. Si el servidor redirige, el dominio final importa. No entregues cuenta o cookies por una instrucción que no puedas atribuir.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Cliente con catálogo

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Project Nox**, pero la semejanza no sustituye una prueba. El índice ayuda a descubrir paquetes en una app compatible, pero la app debe interpretar el formato. Verifica el endpoint que copiaste y distingue que el índice cargue de que una extensión funcione.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Cliente sin soporte claro

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Ninguno todavía**, pero la semejanza no sustituye una prueba. No adivines el formato ni instales varios paquetes para ver qué ocurre. Busca la documentación de compatibilidad del cliente y limita la prueba a un entorno sin datos sensibles.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Teléfono con poco espacio

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Ninguno automáticamente**, pero la semejanza no sustituye una prueba. Mide almacenamiento y caché con tu propio caso. Una app puede descargar o guardar medios de manera distinta según ajustes; configura límites y limpia solo después de entender qué es temporal.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Caso de evaluación: Uso comunitario

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Ninguno como autoridad**, pero la semejanza no sustituye una prueba. Comparte fecha, versión, modelo y escenario; distingue error observado de causa supuesta. No publiques APK, credenciales, copias ni enlaces a material no autorizado para ilustrar una incidencia.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

#### Lente de decisión: Necesidad

Escribe una sola acción que quieres completar. «Leer imágenes propias» es concreta; «quiero todo el anime» mezcla tareas y expectativas. Si no sabes describir la acción, aún no sabes qué capa necesitas.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

#### Lente de decisión: Confianza de origen

Traza desde la página oficial hasta el archivo instalado y desde el cliente hasta el sitio externo. Las etiquetas, iconos y resultados de búsqueda no son verificación de identidad.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

#### Lente de decisión: Permisos y datos

Compara lo que pide el sistema con la acción elegida. Si vas a abrir un archivo local, pregunta por qué sería necesario un acceso no relacionado. En video remoto, distingue tráfico al cliente de tráfico al servidor.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

#### Lente de decisión: Mantenimiento

Busca releases y notas fechadas. Un repositorio activo puede cambiar rápido; uno quieto puede seguir funcionando o quedar abandonado. El calendario por sí solo no predice calidad.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

#### Lente de decisión: Reversibilidad

Antes de cambiar tu biblioteca o agregar una extensión, averigua cómo volver atrás. Guarda copias y evita operaciones sobre lo único que tienes.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

#### Lente de decisión: Contenido y derechos

Identifica obra, titular o permiso. Ninguna licencia de software resuelve la licencia de una obra. Si esa información falta, el resultado correcto es «no sé».

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

#### Lente de decisión: Compatibilidad

Comprueba la versión de Android, arquitectura y formato soportado para tu teléfono/cliente. No extrapoles compatibilidad de otro modelo ni de un fork con nombre parecido.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

#### Lente de decisión: Evidencia

Separa README, changelog, revisión de código, build y prueba en dispositivo. Cada escalón responde una pregunta distinta; ninguno debe anunciarse como si fuera el siguiente.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.


## Criterios para que la comunidad pruebe con criterio

Cuando compartas una experiencia, incluye modelo de dispositivo, versión Android, versión exacta de la app, canal de instalación, fecha y tarea probada. Di si el caso usa archivo local o una fuente remota. Describe lo que ocurrió en términos observables: «el índice no cargó después de refrescar» es más útil que «el proyecto murió». No publiques información privada ni material con derechos sin permiso.

Distingue entre reporte y recomendación. Un reporte cuenta un caso reproducible; una recomendación explica por qué ese caso se parece al tuyo y qué límites tiene. Una prueba en un equipo no habla por todos. Un README no equivale a prueba. Un número de estrellas no mide calidad, seguridad ni ajuste personal. Las cifras ★ son el conteo que mostraba la cabecera de cada repo al corte del 31-dic-2026; pueden variar y no miden calidad, seguridad ni ajuste personal.

Para una evaluación más fuerte, conviene repetir el mismo escenario en versiones estables consecutivas, conservar datos de prueba no sensibles y anotar cambios. En una app de lectura, compara apertura, navegación y restauración de una copia chica. En un cliente de video, compara reproducción local o autorizada y respuesta a interrupciones. En un catálogo, compara formatos admitidos y actualización del índice, sin inferir que cada extensión esté aprobada. Estos criterios orientan futuras pruebas, no se presentan como resultados de hoy.

El criterio de parada es tan importante como el criterio de éxito. Si no puedes nombrar a quien mantiene el paquete, si la licencia no cubre lo que quieres reutilizar, si la app pide datos que no necesitas o si la procedencia del contenido es dudosa, no sigas. Ninguna pantalla de «instalado correctamente» resuelve esas preguntas.

## 🧾 Lo que se probó

- Se consultaron el 31 de diciembre de 2026 el repositorio y releases públicos de ShinKu, AniZen y el catálogo `anime-extensoes` de Project Nox, además de las páginas de licencia enlazadas en sus fichas.
- En ShinKu se observó la release 2.8.12 con fecha 21 de diciembre y la pre-release 2.8.13-preview.1 con fecha 22 de diciembre de 2026. Se citan como estado de la página consultada, no como prueba de instalación.
- En AniZen se observó v1.2.1 publicada el 26 de diciembre de 2026 y su página de licencia.
- En Project Nox se revisaron README, licencia declarada y nombres de los tres índices `index.pb`, `index.json` e `index.min.json`; el README describe su sincronización al actualizar lista en un cliente.
- Se leyeron los dossiers locales de ShinKu y AniZen, el brief de límites de proyectos, los informes del entorno de herramientas sobre ShinKu y la matriz de cimientos por funcionalidad. Las observaciones de checkouts antiguos se mantuvieron ligadas a sus commits y no se presentaron como pruebas del estado público actual.
- Método: análisis documental y estático. No se ejecutaron builds, apps, descargas, reproducciones, instalaciones, extensiones ni pruebas en teléfono. No se inspeccionó ni calificó ninguna extensión individual.
- La comprobación de URL sirve para rastrear las afirmaciones de esta pieza; no es certificación de legalidad, seguridad o disponibilidad.

## ⚖️ Veredicto

- **Afirmable al corte:** son tres categorías distintas; los repositorios y licencias declarados se identifican en sus páginas oficiales y los estados de release descritos llevan fecha.
- **Recomendación condicionada:** evalúa ShinKu para páginas de manga/cómic, AniZen para video autorizado y Project Nox solo si un cliente compatible necesita ese catálogo.
- **Hipótesis y no sabido:** no probamos uso real, seguridad efectiva, rendimiento, acceso legal de fuentes externas, disponibilidad futura ni estado de extensiones individuales.

## 🕳️ Huecos declarados

No hay prueba en dispositivo ni build de app. No se consultó asesoría legal y no se determina si un sitio concreto está autorizado a distribuir una obra. No se verificó cada permiso, firma o dependencia de los APK. No se enumeran, enlazan, recomiendan ni califican extensiones individuales. No se probó que un cliente concreto sincronice correctamente los tres formatos del catálogo. Tampoco se demuestra relación de integración entre ShinKu, AniZen y Project Nox.

Se deja fuera cualquier instrucción para acceder a copias no autorizadas, instalar paquetes modificados, evadir restricciones, usar cuentas de terceros o redistribuir contenido. Esas acciones no son necesarias para evaluar las funciones descritas y agregarían riesgo sin aportar evidencia útil a la decisión.

## 🔁 Actualización y vigencia

Corte documental: 31 de diciembre de 2026. Las versiones, licencias declaradas, ramas, fechas de releases y formatos publicados pueden cambiar. Antes de instalar, actualizar o compartir una recomendación, vuelve a abrir la ficha oficial y registra la nueva fecha. La próxima revisión debe ocurrir antes de una recomendación pública concreta o cuando cambie un repo, licencia o release relevante; esta pieza no promete avisos automáticos.

## ❓ Preguntas frecuentes

**1. ¿ShinKu y AniZen hacen lo mismo?**
No según el alcance de esta guía: ShinKu se evalúa como lector de manga/cómic/imagen; AniZen como cliente de anime/video. Revisa el repo y la versión de tu caso antes de instalar.

**2. ¿Project Nox es una app reproductora?**
En esta pieza no. Se estudia solo el catálogo de extensiones de anime publicado en `ProjectNox-org/anime-extensoes`.

**3. ¿El catálogo instala extensiones por sí solo?**
El README indica que añadir el catálogo permite al cliente consultar la lista; la instalación se elige dentro de una app compatible. No probamos el flujo en un dispositivo.

**4. ¿Qué formatos publica Project Nox?**
Al corte el README y el árbol muestran `index.pb`, `index.json` e `index.min.json`. Cuál acepta depende del cliente; el nombre del archivo no acredita el estado de cada entrada.

**5. ¿Puedo concluir que todo lo que abra una app es legal?**
No. La licencia del cliente, la del catálogo, la del componente y la autorización del contenido son preguntas separadas. Si no puedes establecer el origen, pausa.

**6. ¿La licencia Apache-2.0 de una app cubre sus fuentes o videos?**
No se debe inferir eso. La licencia del código del cliente no concede automáticamente derechos sobre sitios, obras, subtítulos o paquetes de terceros.

**7. ¿La ficha prueba que ShinKu 2.8.12 sea la última versión?**
Solo registra la página pública observada en la fecha indicada. Puede cambiar, así que confirma la release actual antes de descargar.

**8. ¿La v1.2.1 de AniZen garantiza que mi teléfono reproduce bien?**
No. Es la versión observada en una página de releases; no ejecutamos la app ni medimos reproducción en tu equipo.

**9. ¿Se probaron las extensiones de Project Nox?**
No. No se inspeccionó ni se asignó estado a extensiones individuales. El alcance fue el repositorio de catálogo y sus formatos documentados.

**10. ¿Pueden coexistir los tres?**
Pueden cumplir tareas diferentes en el mismo entorno, pero no se verificó integración entre ellos ni es necesario instalar los tres. Elige solo lo que resuelve una necesidad concreta.

**11. ¿Qué hago si no encuentro una procedencia clara?**
No instales el paquete ni concedas credenciales. Busca la página oficial, compara URL y licencia, y deja la evaluación en pausa si la duda persiste.

**12. ¿Qué prueba pequeña sirve para empezar?**
Usa pocos archivos propios o una fuente autorizada, registra app/versión/permisos y observa una tarea concreta. Ese resultado vale para ese escenario, no para toda la comunidad.

## 🔗 Enlaces

- https://github.com/Harrys-HQ/ShinKu
- https://github.com/Harrys-HQ/ShinKu/releases
- https://github.com/Harrys-HQ/ShinKu/blob/main/LICENSE
- https://github.com/salmanbappi/AniZen
- https://github.com/salmanbappi/AniZen/releases
- https://github.com/salmanbappi/AniZen/blob/master/LICENSE
- https://github.com/ProjectNox-org/anime-extensoes
- https://github.com/ProjectNox-org/anime-extensoes/blob/repo/README.md
- https://github.com/ProjectNox-org/anime-extensoes/blob/repo/LICENSE

😄 **Meme de la casa**

—Vine por una app que leyera mis cómics.
—Terminaste revisando tres licencias y una URL. Progreso de personaje.

La Bandita informa a partir de fuentes fechadas.

Remate propio: cuando cada pieza tiene tarea, origen y límite, elegir deja de ser una apuesta a ciegas.

**Nota de verificación (31-dic-2026):** estado, versiones, formatos y licencias se revisaron en las páginas enlazadas; la fecha no certifica vigencia posterior.

### Caso de evaluación: Lector de archivos locales

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. No hay catálogo obligatorio para abrir una imagen local. Antes de mover una colección, prueba una copia pequeña, confirma orden de páginas y conserva el original. La pregunta clave es si la biblioteca importa tus nombres y carpetas de manera comprensible.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Lector de fuentes remotas

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. El lector y la fuente son dos responsables distintos. Una página disponible hoy puede cambiar mañana; documenta dominio y condiciones de uso, limita datos y evita considerar la extensión como permiso sobre la obra.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Colección con respaldo

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. Un botón de exportar no demuestra una restauración correcta. Prepara una copia secundaria, confirma que el archivo abre y ensaya una restauración no crítica antes de depender de ella.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Lectura accesible

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **ShinKu**, pero la semejanza no sustituye una prueba. Observa tamaño de página, contraste, orientación, lectura vertical u horizontal y controles de navegación. Una descripción de funciones no responde si el gesto o la pantalla sirve a tus necesidades concretas.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Video local

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **AniZen**, pero la semejanza no sustituye una prueba. Prueba primero un archivo propio para separar calidad del reproductor y estabilidad de una página web. Registra subtítulos, pistas de audio, pausa, rotación y salida; no generalices de un códec a todos.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Video desde fuente autorizada

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **AniZen**, pero la semejanza no sustituye una prueba. Revisa quién sirve el medio, qué datos recibe y bajo qué términos se ofrece. Si el servidor redirige, el dominio final importa. No entregues cuenta o cookies por una instrucción que no puedas atribuir.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Cliente con catálogo

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Project Nox**, pero la semejanza no sustituye una prueba. El índice ayuda a descubrir paquetes en una app compatible, pero la app debe interpretar el formato. Verifica el endpoint que copiaste y distingue que el índice cargue de que una extensión funcione.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Cliente sin soporte claro

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Ninguno todavía**, pero la semejanza no sustituye una prueba. No adivines el formato ni instales varios paquetes para ver qué ocurre. Busca la documentación de compatibilidad del cliente y limita la prueba a un entorno sin datos sensibles.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Teléfono con poco espacio

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Ninguno automáticamente**, pero la semejanza no sustituye una prueba. Mide almacenamiento y caché con tu propio caso. Una app puede descargar o guardar medios de manera distinta según ajustes; configura límites y limpia solo después de entender qué es temporal.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Uso comunitario

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Ninguno como autoridad**, pero la semejanza no sustituye una prueba. Comparte fecha, versión, modelo y escenario; distingue error observado de causa supuesta. No publiques APK, credenciales, copias ni enlaces a material no autorizado para ilustrar una incidencia.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Actualización de cliente

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **La app que realmente usas**, pero la semejanza no sustituye una prueba. Anota origen, firma y versión antes de reemplazar. Conserva respaldo. Una actualización desde un canal distinto puede no ser intercambiable aunque el nombre de pantalla coincida.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Caso de evaluación: Prueba de licencia

Si tu situación se parece a este caso, la pieza que conviene mirar primero es **Pausa si no está clara**, pero la semejanza no sustituye una prueba. Lee el archivo LICENSE del repo y los avisos de terceros. Si la licencia no describe el componente que quieres reutilizar, pregunta por evidencia al mantenedor antes de redistribuir código o contenido.

Antes de marcar «sirve», registra cuatro hechos: cuál fue el archivo o recurso de prueba, qué versión exacta usaste, qué resultado viste y qué dato quedó fuera. Si no anotaste la versión, tu recuerdo puede mezclar una sesión con otra. Si el resultado dependió de internet, anota que la red fue parte de la condición; si usaste un archivo local, no lo presentes como validación de una fuente externa.

Un resultado negativo también necesita contexto. «No cargó» puede significar formato no compatible, red ausente, fuente caída, configuración incorrecta o error del cliente. Repite una vez con un caso controlado antes de asignar causa. No repitas con credenciales, medios ajenos ni permisos más amplios solo para forzar un éxito.

La salida práctica tiene tres opciones válidas: seguir con la evaluación acotada, buscar una alternativa con procedencia más clara o dejarlo para después. El objetivo no es alcanzar una instalación; es conservar una decisión que puedas explicar y revertir.

### Lente de decisión: Necesidad

Escribe una sola acción que quieres completar. «Leer imágenes propias» es concreta; «quiero todo el anime» mezcla tareas y expectativas. Si no sabes describir la acción, aún no sabes qué capa necesitas.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

### Lente de decisión: Confianza de origen

Traza desde la página oficial hasta el archivo instalado y desde el cliente hasta el sitio externo. Las etiquetas, iconos y resultados de búsqueda no son verificación de identidad.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

### Lente de decisión: Permisos y datos

Compara lo que pide el sistema con la acción elegida. Si vas a abrir un archivo local, pregunta por qué sería necesario un acceso no relacionado. En video remoto, distingue tráfico al cliente de tráfico al servidor.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

### Lente de decisión: Mantenimiento

Busca releases y notas fechadas. Un repositorio activo puede cambiar rápido; uno quieto puede seguir funcionando o quedar abandonado. El calendario por sí solo no predice calidad.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

### Lente de decisión: Reversibilidad

Antes de cambiar tu biblioteca o agregar una extensión, averigua cómo volver atrás. Guarda copias y evita operaciones sobre lo único que tienes.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

### Lente de decisión: Contenido y derechos

Identifica obra, titular o permiso. Ninguna licencia de software resuelve la licencia de una obra. Si esa información falta, el resultado correcto es «no sé».

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

### Lente de decisión: Compatibilidad

Comprueba la versión de Android, arquitectura y formato soportado para tu teléfono/cliente. No extrapoles compatibilidad de otro modelo ni de un fork con nombre parecido.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

### Lente de decisión: Evidencia

Separa README, changelog, revisión de código, build y prueba en dispositivo. Cada escalón responde una pregunta distinta; ninguno debe anunciarse como si fuera el siguiente.

Para comparar sin sesgo, escribe la misma pregunta frente a ShinKu, AniZen y Project Nox, y permite la respuesta «no aplica». No fuerces una puntuación numérica cuando no tienes medición. Si dos elementos resuelven capas diferentes, el resultado no es una carrera; quizá encajen juntos, quizá uno baste, quizá ninguno.

Anota también el costo que no se ve en la primera pantalla: tiempo para mantener, datos móviles, espacio, recuperación de fallos, riesgo de perder una copia y responsabilidad de revisar origen. Una recomendación útil incluye ese costo porque lo paga quien instala, no quien escribió la descripción.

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
