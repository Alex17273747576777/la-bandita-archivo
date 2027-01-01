# Publicación 20 — Procedencia de paquetes Android: tiendas, repositorios y extensiones · adaptación para Meta

La Bandita · 31 de diciembre de 2026

Adaptación para Meta: se conserva el mapa del flujo, los proyectos elegidos, las fechas y licencias verificadas, las decisiones, los límites, el veredicto y las 12 FAQ. Se acortan ejemplos y apéndices; se omiten los casos B a E («dos tiendas ofrecen el mismo nombre», «un plugin desaparece después de actualizar», «el módulo no inicia», «la release tiene un hash») y tres notas del apéndice («El índice que describe versiones», «El propietario que cambia», «La URL acortada»); las demás notas se conservan en una o dos frases por título. Se retiraron todas las URLs completas; busca cada proyecto por su nombre y confirma que el resultado sea su página oficial antes de usarlo.

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Del catálogo al archivo que llega al teléfono
├── Tiendas, repositorios y forjas: tres papeles distintos
├── Tiendas, F-Droid y repositorios añadidos por el usuario
├── Obtainium y Komi Store: seguir lanzamientos de una forja
├── Catálogos de extensiones: Keiyoushi, Yuzono, LNReader y CloudStream
├── Root: MMRL, Modules Manager y los carteleros
├── Comprobar identidad, integridad y firma
├── Decisión paso a paso antes de instalar
├── Veredicto, huecos y vigencia
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

Instalar una app desde Android puede empezar en una tienda, un repositorio de paquetes, la página de releases de una forja o un catálogo que otra aplicación consulta. Cada una de esas piezas hace un trabajo diferente. La tienda puede ordenar y servir archivos; el repositorio puede publicar un índice; la forja puede guardar código y releases; una app como Obtainium puede vigilar páginas de releases; un catálogo de extensiones puede describir complementos que luego otro programa descarga. Ver un nombre conocido en una pantalla no demuestra por sí solo quién produjo el archivo ni si ese archivo coincide con el código que se revisó.

El corte de esta guía es el 31 de diciembre de 2026. Se revisaron páginas oficiales de proyectos, repositorios, releases, documentación y licencias. Obtainium muestra v1.7.6 del 18 de diciembre bajo GPL-3.0; Komi Store marca v1.9.4 como Latest desde el 24 de octubre y declara Apache-2.0; MMRL marca v34412 como Latest desde el 13 de diciembre y declara GPL-3.0; Modules Manager marca v2.3.2 como Latest desde el 7 de diciembre. Keiyoushi publicó una actualización de artefactos el 27 de diciembre, mientras su repositorio fuente asociado declara Apache-2.0. LNReader v2.1.5 aparece como Latest desde el 6 de diciembre y su proyecto declara MIT; su repo de plugins publica un manifiesto y no se presenta como release independiente de la app. CloudStream declara que viene sin fuentes de video predeterminadas y que extensiones recomendadas por terceros no están moderadas ni avaladas oficialmente. Estos son estados publicados por sus proyectos, no pruebas independientes de los binarios.

La guía sirve para descubrir qué capa tienes delante, seguir una ruta de procedencia razonable y decidir qué comprobar antes de instalar o dar permiso a un paquete. No garantiza que un mirror esté disponible, que una extensión funcione con tu versión, que un catálogo sea exhaustivo, que una firma corresponda a la identidad que esperabas ni que el código sea seguro solo por estar publicado.

No instalamos APK, extensiones ni módulos; no ejecutamos código, no compilamos proyectos ni probamos firmas en un dispositivo. El análisis es documental y estático, basado en las páginas oficiales disponibles al corte. Los proyectos relacionados con fuentes de contenido se describen como software y estructura de distribución; no recomendamos catálogos de obras ni enlazamos contenido protegido.

## Del catálogo al archivo que llega al teléfono

Una instalación cruza varias fronteras. El proyecto escribe código; una persona o sistema produce un artefacto; un repositorio anuncia dónde está; una tienda o gestor lo muestra; Android verifica si la firma y el paquete pueden instalarse; después la app obtiene permisos y ejecuta operaciones. Si se salta una frontera, hay un dato que el lector debe verificar aparte.

Piensa en una botella de agua comprada en un mercado. El letrero del puesto indica quién la vende. La etiqueta indica quién dice haberla embotellado. El sello muestra si se abrió. Ninguna de esas señales demuestra por sí sola que el agua sea potable. En software ocurre algo parecido: el nombre del repositorio identifica una dirección; una release fija una etiqueta y una fecha; el hash detecta si dos archivos son idénticos; la firma ayuda a reconocer al firmante; la licencia explica permisos sobre el código. Son pruebas diferentes y ninguna responde todas las preguntas.

Un catálogo es una lista de cosas disponibles. Puede incluir enlaces y metadatos sin compilar ni revisar cada archivo. Un repositorio de paquetes agrega un índice firmado o versionado que ayuda al cliente a buscar artefactos. Una forja aloja repositorios Git, incidencias, tags y releases, pero que un archivo esté en una forja no convierte automáticamente a la forja en su fabricante. El autor del programa, quien ejecuta el build, quien firma el APK y quien mantiene el catálogo pueden ser entidades distintas.

Los complementos amplían otra aplicación. Su distribución depende de compatibilidad de API, formato de manifiesto, disponibilidad del servicio remoto y reglas del host. Actualizar el catálogo puede cambiar qué elementos aparecen; actualizar el host puede cambiar qué extensiones cargan. El archivo puede ser técnicamente válido y aun así quedar obsoleto porque la web que consulta cambió su estructura. “Descargó” y “funciona” son estados separados.

En root, la consecuencia puede ser mayor. Un módulo puede ejecutarse con permisos del sistema o cambiar archivos y comportamiento del dispositivo. Una tienda de módulos no es el acceso root, no es el mantenedor del módulo y no es una auditoría de sus efectos. Un listado de recomendaciones no reemplaza la lectura del código, los permisos, los scripts de instalación y las instrucciones de recuperación.

## Tiendas, repositorios y forjas: tres papeles distintos

La palabra “tienda” suena a un mostrador único, pero detrás puede haber modelos distintos. Una tienda curada establece un proceso para aceptar, construir y publicar software. Un cliente de repositorios permite añadir índices externos. Un instalador directo sigue páginas de releases de proyectos. Un directorio comunitario mantiene enlaces que alguien debe volver a comprobar. Un listado de módulos root puede reunir referencias sin descargar ni firmar sus paquetes.

La diferencia cambia la pregunta de confianza. En una tienda curada, pregunta qué verifica el equipo antes de publicar, quién firma los builds y cómo se manejan actualizaciones. En un cliente que permite repos externos, pregunta quién controla cada URL añadida y qué claves firma el índice. En un actualizador directo, pregunta cómo se identifica el repo oficial, cómo decide cuál artefacto es el APK y qué protege la descarga. En un catálogo comunitario, pregunta quién mantiene la entrada y si enlaza al upstream o a un mirror.

F-Droid es un cliente y un ecosistema de repositorios. La página oficial de tags del cliente f-droid/fdroidclient muestra v1.21.1, fechada el 21 de octubre de 2024, como la etiqueta más alta visible en la lectura del 31-dic-2026; metadatos oficiales declaran GPL-3.0-or-later. No se infiere una release posterior sin etiqueta visible. Ese dato no dice que todos los repositorios que una persona añada sean operados por F-Droid ni que cada paquete externo tenga el mismo proceso de construcción. El cliente, el repositorio principal y un repositorio de terceros son identidades separadas.

La firma de Android permite al sistema relacionar una actualización con la misma clave que una instalación previa. Si una aplicación aparece en dos tiendas con firmas distintas, Android puede impedir que una sustituya a la otra sin desinstalar. Quitar la instalación puede borrar datos si no hay copia. No resuelvas un conflicto de firmas desinstalando a ciegas: primero exporta datos, identifica el paquete y confirma cuál firma pertenece al canal que quieres conservar.

La tienda puede comprobar una firma y aun así no conocer el comportamiento de todas las dependencias. El autor puede publicar un APK de una release y luego cambiar el asset; el catálogo puede cachear datos viejos; un mirror puede servir una copia sin probar que sea idéntica al origen. La ruta completa debe quedar clara: dirección del repo, elemento del índice, artefacto descargado, hash o firma, instalador que aplicó el paquete.

## F-Droid y repositorios añadidos por el usuario

El proyecto F-Droid documenta sus procesos y sus herramientas de repositorios. Para evaluar un paquete concreto, la pregunta no se responde con “está en F-Droid” a secas. Hace falta saber cuál repositorio lo ofrece, qué build ofrece, quién conserva la clave de firma y si la ficha documenta el source code y el proceso de construcción. Cuando se instala un repositorio nuevo, el usuario también acepta depender de su operador, su infraestructura y sus decisiones de inclusión.

Una ruta de análisis estático puede empezar por el dominio escrito por el mantenedor, continuar con el README del repositorio y confirmar el archivo de licencia. Luego se compara la descripción de la app, el paquete, la versión y la huella del certificado con lo que publica el proyecto. Si los datos no coinciden, se marca el conflicto y no se inventa una explicación. El nombre visual “F-Droid” no es una licencia para copiar una app o hacerse pasar por un repo conocido.

También existen clientes alternativos del ecosistema F-Droid, cada uno con código y cadencia propios. Su disponibilidad no convierte automáticamente todos los repos configurados en equivalentes. Una persona que agrega una fuente nueva debe leer su URL en una fuente independiente, comprobar si el cliente valida firmas de índice y entender cómo quitar el repositorio si deja de confiar en él. El cliente no puede evaluar el propósito de cada paquete por el mero hecho de mostrarlo.

El inventario viejo de tiendas contaba repositorios, paquetes y sumas de comprobación en una fecha pasada. Esos números envejecen rápido y no se trasladan a esta pieza. La cantidad de archivos que un catálogo anuncia no es un criterio de autenticidad. Un repositorio pequeño puede estar bien mantenido; uno grande puede contener elementos sin información clara. Cada paquete requiere su propia procedencia.

Tampoco mezclamos el estado del repositorio con el estado de la app publicada. Si el proyecto fuente recibe commits hoy, eso no demuestra que el APK del canal seleccionado incluya esos commits. Si el APK tiene una fecha reciente, eso no prueba que se haya construido desde el commit esperado. La conexión entre source y artifact puede requerir un log de build reproducible, una attestación o una explicación oficial del proceso.

**F-Droid Client** ·  · tag/release v1.21.1, fechada 21-oct-2024; mayor etiqueta visible en la lectura oficial del 31-dic-2026 · estado: cliente oficial del proyecto F-Droid; la ficha del repo diferencia cliente y repositorios configurables · push: la fecha indicada es la release visible · licencia declarada en metadatos oficiales de F-Droid: GPL-3.0-or-later · descripción oficial: cliente F-Droid para Android · recursos nuevos: documentación oficial de F-Droid, guía para repositorios y página de releases · nota: no se añadió ningún repositorio ni se instaló un paquete durante esta revisión.

## Obtainium y Komi Store: seguir lanzamientos de una forja

Obtainium permite seguir páginas de releases y descargar aplicaciones directamente desde sus fuentes configuradas. Su v1.7.6 se publicó el 18 de diciembre de 2026 y el repositorio declara GPL-3.0. La nota de esa release menciona cambios de versionado real de APK, soporte de fechas de release y mejoras en fuentes de forjas. El README reconoce que parte de la información se obtiene mediante scraping y puede fallar si cambia el diseño de una página. Por tanto, “la app encontró una versión” no equivale a una auditoría del APK.

Para configurar una app en un actualizador, no pegues la primera URL que aparece en un comentario. Busca el repositorio citado por el sitio oficial del proyecto, confirma el nombre del dueño y revisa si la regla de extracción escoge el asset correcto. Algunos proyectos suben varios APK por arquitectura, variante de tienda, firma o conjunto de splits. Un selector automático que toma el primero puede obtener un archivo que no corresponde a tu teléfono o que se instala con otra clave.

Komi Store, antes GitHub Store, presenta proyectos y releases alojados en GitHub, Codeberg y Forgejo. Su versión 1.9.4 figura Latest, publicada el 24 de octubre de 2026; su repositorio declara Apache-2.0. Las notas oficiales hablan de errores corregidos al abrir páginas de apps y repositorios grandes. La función de explorar lanzamientos es una capa de descubrimiento: la ficha sigue apuntando a un proyecto de origen, y el proyecto de origen sigue siendo responsable de sus propios artefactos y avisos.

No trates a Komi Store como si fuera el dueño de todo lo que indexa. Al revisar una propuesta, abre la página del mantenedor, mira la release y comprueba su firma o checksum desde la fuente primaria. Si la ficha no da esos datos, esa ausencia debe quedar como límite. La cantidad de estrellas, el número de descargas o un distintivo visual son señales de popularidad, no pruebas criptográficas.

**Obtainium** ·  · release v1.7.6, publicada 18-dic-2026; corte 31-dic-2026 · estado: release estable visible; el README advierte que ciertos métodos de extracción dependen del HTML de sitios externos · push: fecha de release, no último commit del repo · licencia: GPL-3.0 · descripción oficial: obtiene actualizaciones Android desde páginas de releases de origen · recursos nuevos: README, wiki, release y guía de verificación de certificados publicada por el proyecto · hueco: no evaluamos una configuración ni comprobamos sus descargas en un teléfono.

**Komi Store** ·  · release v1.9.4, publicada 24-oct-2026 y marcada Latest al corte · estado: el proyecto la describe como corrección de la serie 1.9; las notas incluyen manejo de repos grandes · push: fecha de release oficial · licencia: Apache-2.0 · descripción oficial: tienda abierta para explorar releases de GitHub, Codeberg y Forgejo · recursos nuevos: README, releases y documentación del proyecto · hueco: no se inspeccionaron paquetes concretos ni se interpretó un resultado de búsqueda como aval del upstream.

## Catálogos de extensiones: Keiyoushi, Yuzono y LNReader

Un catálogo de extensiones no es una app lectora ni el sitio consultado por la extensión. Es una lista de complementos que el host puede descargar. El lector, la extensión, el catálogo y la página de origen tienen mantenedores y versiones distintas. Si falla una búsqueda, puede fallar la extensión; si no carga el catálogo, puede fallar su manifiesto o red; si una fuente se mudó, puede romperse el parser aunque los otros tres sistemas estén activos.

Keiyoushi separa el repositorio de artefactos `extensions` de `extensions-source`, donde publica el código. Al corte, el repo de artefactos muestra una actualización automatizada del 27 de diciembre, identificada por el commit de fuente c7833cf. El repositorio de código declara Apache-2.0. La licencia del source repo no debe atribuirse sin más a todo binario, contenido de terceros o servicio web que una extensión consulte. El proyecto documenta qué apps compatibles admite; por ejemplo, una extensión construida contra una API reciente puede no instalarse en un host viejo.

Yuzono mantiene un repositorio de extensiones de anime y publica instrucciones de contribución que requieren una versión compatible de Anikku o Animiru. El repositorio muestra licencia Apache-2.0. No se encontró una release estable numerada en la página de releases consultada; por eso no declaramos una “última versión” como si existiera. Un commit reciente y una etiqueta de release no son lo mismo. El número de API/lib que aparece en una extensión tampoco equivale a una versión de la app host.

LNReader publica v2.1.5 como Latest el 6 de diciembre de 2026 y declara MIT para el lector. Por separado, `lnreader-plugins` describe un proceso donde el branch principal contiene código de plugins y una acción automática publica los paquetes/manifiesto en un branch de distribución. La documentación también explica qué campos del manifiesto usa la app. Esa relación entre source y manifest es evidencia de proceso declarada por el proyecto, no una garantía de que cada sitio fuente esté disponible o de que cada plugin sea seguro.

Los plugins suelen consultar páginas externas y pueden procesar HTML remoto o credenciales de sesión. Leer su código ayuda, pero no vuelve inocua una petición de login ni prueba qué devuelve un servidor cambiante. No compartas credenciales con una extensión que no hayas investigado. No confundas un plugin que técnicamente funciona con autorización para acceder a contenido; esa cuestión depende de los derechos y términos aplicables, que esta guía no determina.

**Keiyoushi extensions-source** ·  · commit de fuente de7742e reflejado en actualización de artefactos 31-dic-2026; corte 31-dic-2026 · estado: repositorio de código activo; el repo separado `extensions` publica builds/artefactos y no presenta una release semántica equivalente · push: se cita la fecha de actualización visible del artefacto, no el último push de todos los repos · licencia del source repo: Apache-2.0 · descripción oficial: código fuente de las extensiones de `keiyoushi/extensions` · recursos nuevos: guía oficial de inicio y compatibilidad · hueco: no se reprodujo el build ni se inspeccionó cada APK.

**Yuzono anime-extensions** ·  · estado observado 31-dic-2026: rama master visible, sin release numerada que podamos declarar como última · versión: no aplicable como release; la compatibilidad se documenta por API/lib en cada extensión · push: no se fija una fecha de último push en esta ficha · licencia: Apache-2.0 · descripción del repo: GitHub no muestra descripción en su sección About · recursos nuevos: README y CONTRIBUTING del proyecto, que describen requisitos de app host/API · hueco: no se compiló ni instaló ninguna extensión.

**LNReader plugins** ·  · repo de plugins con publicación automatizada a branch `plugins`; actividad del proyecto visible en diciembre de 2026, sin release independiente de app · estado: el manifiesto que consume LNReader describe versión, URL e icono por plugin · licencia del repositorio: MIT · descripción oficial: repo para plugins, peticiones e incidencias de LNReader · recurso nuevo: README y documentación del manifiesto/install flow · hueco: no se probó ningún sitio, plugin, manifest descargado ni extracción de datos.

## CloudStream: la app y sus repositorios de proveedores

CloudStream separa la app principal de sus extensiones. El README oficial indica que, por defecto, la aplicación no incluye fuentes de video. También señala que la documentación no está mantenida como recomendación formal y que las extensiones de terceros no son moderadas ni avaladas oficialmente. Esto cambia la lectura de cualquier listado llamado “MegaRepo”: puede ser un repositorio externo que agrupa providers, no una lista revisada por el equipo del host.

La app principal declara GPL-3.0 y el repo de extensiones oficial describe una colección de plugins para CloudStream. Al consultar la página del repo de extensiones, su branch `master` y manifiesto `repo.json` estaban visibles, pero no vimos una licencia SPDX declarada en la ficha del repositorio. Por honestidad, no le asignamos la licencia del host a ese catálogo. Que los plugins usen una API común tampoco significa que cada plugin tenga el mismo origen, licencia o práctica de privacidad.

Un provider puede extraer enlaces desde páginas públicas, cambiar cada vez que el sitio cambia y depender de hosts externos. El índice podría continuar disponible mientras algunos plugins ya no funcionan. Ver una fila en la lista solo demuestra que el catálogo entregó metadatos a la app. No demuestra que el endpoint responda, que la fuente tenga derechos para distribuir el contenido ni que la extensión sea segura.

Si administras CloudStream, distingue el proyecto de la app, la URL del repo que agregas y el provider individual que instalas. Conserva la URL completa, el commit o tag del catálogo, el nombre de la extensión y la fecha de alta. Antes de actualizar, revisa cambios de host y notas del mantenedor. Si una fuente pide cuenta, no reutilices una contraseña importante y no subas tokens a issues. Esta guía no enlaza MegaRepos de terceros ni proveedores de material protegido.

**CloudStream** ·  · release estable v4.9.1, publicada 09-nov-2026 y marcada Latest; prerelease build publicado 25-dic-2026; corte 31-dic-2026 · estado: la última estable visible es v4.9.1; existe un build prerelease del 25-dic; el README aclara que la app no trae fuentes de video por defecto y que providers de terceros no son moderados/avalados · licencia: GPL-3.0 · descripción oficial: app Android para streaming/descargas de medios · recursos nuevos: README, releases y documentación de extensiones · hueco: no instalamos la app, no revisamos providers y no verificamos disponibilidad de sitios.

**CloudStream extensions** ·  · estado 31-dic-2026: repositorio oficial de extensiones con `repo.json` que apunta a su manifiesto de builds; no se ve release numerada · licencia: no declarada en la ficha del repositorio al corte; no heredamos GPL-3.0 de la app · descripción oficial en README: colección de extensiones para Cloudstream3 · recursos nuevos: README, `repo.json` y API oficial de extensiones del host · hueco: no se inspeccionó cada plugin ni se hizo verificación de firma de paquetes.

## Root: MMRL, Modules Manager y los carteleros

MMRL permite explorar y administrar módulos desde varios repositorios. El proyecto declara soporte para gestores root distintos y describe indicadores que dependen de lo que diga el dueño de cada repo. Su v34412 aparece Latest desde el 13 de diciembre de 2026; declara GPL-3.0. Ese número de versión identifica la app MMRL, no certifica cada ZIP que indexe ni los efectos del módulo después de reiniciar.

Modules Manager es otro cliente de catálogos de módulos. La release v2.3.2, publicada el 7 de diciembre, figura como Latest. El repositorio declara GPL-3.0. Sus notas describen búsqueda por palabras, enlaces compartidos y controles sobre retención de APK. Son funciones declaradas por sus autores. El catálogo consultado puede ser de un tercero y puede incluir entradas sin relación con el cliente.

Un cartelero como awesome-android-root ayuda a descubrir proyectos, pero una lista no es una tienda. Su versión 6.1 fue publicada el 26 de octubre de 2026; el repo declara MIT y se describe como una colección de apps, módulos y guías. Una entrada solo demuestra que alguien añadió un enlace al listado. Para instalar, sigue el enlace hasta el upstream, confirma propietario y estado, revisa licencia, código y artefacto, y evalúa si el cambio de sistema se puede deshacer.

Los módulos con acceso root pueden alterar el arranque, ocultar o cambiar servicios, afectar compatibilidad de apps y dificultar recuperación. Lee qué hace el instalador y qué rutas toca. Comprueba el método de desinstalación antes de habilitarlo. Haz una copia de datos fuera del teléfono y conserva un camino conocido para recuperar el dispositivo. Una ficha que dice “compatible” no describe tu modelo, ROM, kernel ni combinación concreta de módulos.

**MMRL** ·  · release v34412, publicada 13-dic-2026 y marcada Latest; corte 31-dic-2026 · estado: app de gestión y descubrimiento de módulos; el repo enumera gestores root compatibles · push: fecha de release oficial · licencia: GPL-3.0 · descripción oficial: app para administrar, compartir y explorar módulos desde repositorios · recursos nuevos: README, releases y guía oficial de repos · hueco: no se agregó una fuente ni se instaló módulo alguno.

**Modules Manager** ·  · release v2.3.2, publicada 07-dic-2026 y marcada Latest · estado: cliente/catálogo para módulos LSPosed; las notas describen su búsqueda y su carpeta de descargas · push: fecha de release oficial · licencia: GPL-3.0 · descripción oficial: cliente Android para módulos Xposed · recursos nuevos: README, releases y repo separado de índices `xposed-modules` · hueco: no se comprobó la seguridad ni compatibilidad de módulos listados.

**awesome-android-root** ·  · release 7.2, publicada 26-dic-2026; corte 31-dic-2026 · estado: directorio curado por comunidad, no instalador ni firma de paquetes · push: fecha de release · licencia: MIT · descripción oficial: guía/lista de apps root, Magisk, KernelSU, LSPosed y recursos · recursos nuevos: README, releases y política de contribución del repositorio · hueco: no se verificó cada enlace que la lista agrupa.

## Comprobar identidad, integridad y firma

La URL responde “dónde estoy mirando”. Debe coincidir con la que publica el proyecto en su web, documentación o perfil oficial. Una página que copia icono, nombre y texto puede engañar a simple vista. Antes de descargar, confirma el nombre completo de la organización y el historial del repositorio. Si el proyecto anuncia una mudanza, usa el destino nuevo que el equipo documentó; no asumas que un fork de nombre parecido es sucesor.

El tag o release responde “qué versión dice ser”. Revisa la fecha, si está marcada pre-release, los archivos adjuntos y las notas del autor. El commit responde “qué revisión del código señala esta etiqueta”. El hash de un archivo responde “¿este archivo es idéntico al que comparé?”. Un hash sin una fuente confiable que lo publique no autentica al autor: quien modifica el archivo también puede publicar otro hash en la misma página.

La firma del APK sirve para verificar continuidad con la clave firmante que Android ve. La firma no prueba que el software sea seguro ni que el autor sea honesto. Una firma válida de un tercero sigue siendo una firma válida, pero no la que quizá buscabas. Para comprobar identidad hace falta comparar la huella contra una fuente del proyecto o una distribución que documente su proceso. Si una tienda reempaqueta o vuelve a firmar, el cambio debe estar explicado y puede impedir instalar una actualización encima de otra.

Una compilación reproducible busca que distintas personas obtengan el mismo artefacto desde el mismo código y las mismas instrucciones. Un sello o etiqueta de “reproducible” debe tener documentación que explique qué se comparó, con qué commit y qué margen de variación se admite. Ver un icono verde en una tienda no basta para conocer el alcance. Si no se puede comprobar el vínculo entre código y archivo, la ficha debe decirlo.

Una licencia del repositorio regula permisos sobre sus archivos cubiertos. No demuestra que un artefacto carezca de componentes con términos distintos; no autoriza marcas, logos, servicios externos o contenido consultado por plugins. Los índices y manifests pueden tener términos propios. Cuando falta un archivo LICENSE o una declaración clara, el estado correcto es “no identificada en la fuente revisada”, no “libre porque el código se ve”.

## Señales que no alcanzan para confiar

Las estrellas y las descargas cuentan acciones en una plataforma, no revisiones técnicas. Pueden crecer por popularidad, automatización o curiosidad. Un proyecto con pocos usuarios puede ser legítimo; uno popular puede publicar un archivo comprometido. Úsalas para medir interés, no como sello de seguridad.

Un candado HTTPS protege la conexión entre el navegador y el servidor contra ciertas modificaciones en tránsito. No garantiza que el servidor pertenezca al desarrollador original ni que el archivo sea bueno. Un dominio parecido puede usar HTTPS perfectamente. Verifica la identidad por enlaces cruzados desde las páginas oficiales.

Una release reciente es evidencia de que el proyecto publicó algo en una fecha. No demuestra calidad, soporte activo a largo plazo, revisión del código ni compatibilidad con todos los dispositivos. Un repositorio que recibe commits tampoco necesariamente produce una release instalada. Mantén separados el historial de source y la fecha del APK.

Un antivirus que no detecta problemas no prueba ausencia de código dañino. Una lectura manual tampoco permite asegurar que todas las rutas, librerías y dependencias estén libres de vulnerabilidades. Si no se hizo análisis estático profundo, sandbox, build reproducible o revisión de seguridad, no uses verbos que impliquen esos resultados.

Un repositorio comunitario puede tener reglas de contribución y checks automáticos. Eso ayuda a estandarizar cambios, pero no necesariamente valida derechos, privacidad o continuidad de cada servicio. Un parser puede ser técnicamente correcto y consultar una web que cambia o contenido no autorizado. La guía describe procedencia y estructura; no dicta una conclusión jurídica sobre una fuente.

## Decisión paso a paso antes de instalar

1. **Identifica qué quieres instalar.** Anota nombre, función, paquete Android o identificador de extensión, y versión de host requerida. “El módulo de la captura” no alcanza para reconocer un artefacto.
2. **Llega al repo desde una página del proyecto.** Evita buscar el archivo por nombre genérico y descargar el primer resultado. Si el destino es una forja, compara dueño, nombre, descripción y enlaces oficiales.
3. **Lee el estado actual.** Distingue release estable, pre-release, nightly, commit de desarrollo y catálogo sin versión. Registra fecha de la página observada. No llames “Latest” a un tag que el proyecto marca como prerelease.
4. **Comprueba licencia y mantenimiento.** Lee LICENSE/README, mira si hay avisos de archivado, mudanza o mantenimiento discontinuado. Una fecha de actividad no sustituye una política de soporte.
5. **Sigue el archivo hasta el origen.** Identifica quién compiló, quién firmó y qué fichero exacto se descarga. Si hay varias arquitecturas, sabores o splits, no asumas que todas son intercambiables.
6. **Verifica checksum y certificado cuando el proyecto lo documente.** Compara el valor desde otra ruta oficial si existe. No conviertas la presencia de un SHA en prueba de identidad si el origen de ese SHA es el mismo archivo no verificado.
7. **Revisa permisos y alcance.** Una app de lectura puede necesitar acceso a archivos; un módulo root puede requerir privilegios amplios. Si el permiso no se explica, detén la instalación hasta aclararlo.
8. **Prepara salida y copia.** Exporta datos, conoce el método oficial de desinstalación y mantén una copia que no dependa de la app. Para módulos, lee instrucciones de recuperación antes de activar.
9. **Instala una sola cosa cada vez.** Si añades varios repos o módulos juntos, luego no sabrás cuál originó un cambio. Guarda fecha, versión, fuente y el resultado observado.
10. **Vuelve a revisar antes de actualizar.** Una app que instalaste desde un repositorio puede recibir actualizaciones desde otro si añades un canal nuevo. Compara la firma y evita sobrescribir una clave con otra sin un plan.

Este método no requiere herramientas de pago ni experiencia de auditoría para ser útil. Requiere separar afirmaciones: la página oficial dice que X; el índice ofrece Y; Android muestra Z; nosotros observamos W. Si solo se conoce una parte, la ficha se limita a esa parte. Es preferible dejar una casilla vacía a llamar seguro a un archivo que nadie comprobó.

## Qué hacer cuando el repositorio cambia

Un proyecto puede cambiar de organización, dominio, canal o modelo de publicación. Guarda el enlace de la mudanza oficial y el commit que la anuncia. No cambies la URL en una lista compartida sin anotar cuándo y por qué. Una sustitución silenciosa hace difícil saber si el nuevo destino es oficial o si alguien se apropió del nombre.

Si el repositorio antiguo queda archivado, conserva su URL como registro y agrega la ruta nueva por separado. Comprueba si la última versión del antiguo y la primera del nuevo comparten paquete y clave de firma. Si el equipo no explica compatibilidad, no deduzcas que se actualizarán encima. Antes de retirar la app existente, exporta datos y confirma cómo volver atrás.

Para extensiones, la migración también puede afectar identificadores, formato de manifest, API del host y rutas de plugins. Un cambio de índice puede hacer que la app vea duplicados o pierda la actualización. Anota el host y su versión junto con el plugin; un repo con nombre correcto puede no ser compatible con esa build.

Para módulos, el riesgo de una fuente abandonada no se limita a que deje de descargar. El módulo instalado puede seguir ejecutándose incluso si su catálogo desaparece. Ten anotado qué cambió en el sistema, cómo desactivar el módulo y qué respaldo permite restaurar. No mantengas un módulo solo porque el nombre aún aparezca en una tienda.

## Privacidad al consultar catálogos

Al abrir una tienda, el servicio puede recibir dirección IP, navegador, hora, consultas y telemetría definida por su política. Al añadir un repo, el cliente puede consultarlo automáticamente para mostrar cambios. La app actualizadora puede revisar páginas de releases en segundo plano. El repositorio puede ver solicitudes al índice o al artefacto. Cada participante tiene un registro de datos distinto.

Lee qué permisos pide el cliente y qué dominios consulta; el permiso de red no revela por sí solo qué contenido se transmite. Si existe una política de privacidad, busca quién la publica, qué datos enumera, cuánto tiempo conserva la información y cómo se elimina. Una política no es una verificación independiente de la práctica real. En esta revisión no interceptamos tráfico ni auditamos telemetría.

No compartas capturas de configuración que incluyan tokens, enlaces de invitación, cookies, claves de API o URL privadas. Si solicitas ayuda, reemplaza esos valores por marcadores y conserva el dato técnico que sí importa: repo, app y versión, mensaje de error y paso reproducible. Nunca publiques una contraseña reutilizada para que otra persona “pruebe el plugin”.

Una extensión de origen desconocido puede recibir los datos que su host le proporcione o hacer peticiones a sus propios servidores, dependiendo de su diseño. Antes de instalar, revisa la documentación del host sobre permisos y aislamiento. Si el sandbox del host no está explicado, trata el alcance como no verificado, no como inexistente.

## Lo que se probó

Se comprobó la existencia de las tres variantes de pieza 20 antes de crearlas, se leyó el mapa de equivalencias, se extrajo el corpus histórico a un directorio temporal fuera del repositorio y se consultaron repositorios, releases, README, manifests y licencias oficiales el 31-dic-2026. Se contrastaron por separado los datos de versiones/fechas, estado de mantenimiento, nombre del propietario y licencia. El chequeo de texto y el validador de publicación se ejecutan sobre archivos locales.

No se instaló software, no se ejecutó código, no se descargaron APK ni ZIP, no se validó una firma criptográfica, no se probó un manifest en la app host, no se construyó ningún proyecto y no se midió tráfico. Por tanto, las conclusiones sobre integridad y seguridad son método documental, no veredicto técnico de artefactos.

## Veredicto

**Se puede afirmar:** hay capas distintas entre proyecto, catálogo, artefacto, firma e instalador; las páginas oficiales citadas describen sus versiones, licencias y límites al corte.

**Queda como hipótesis:** que un paquete concreto conserve la procedencia declarada cuando viaja por un mirror o un catálogo no inspeccionado.

**No se sabe:** si una extensión, app o módulo funcionará o será seguro en un modelo, ROM, cuenta, región o versión de host particular.

## Huecos declarados

No verificamos por inspección binaria que cada APK corresponda al source anunciado. No construimos versiones reproducibles. No leímos en profundidad cada archivo de cada catálogo y no medimos firmas, permisos efectivos, telemetría o comportamiento de red. Para CloudStream y algunos repositorios de artefactos no se encontró licencia propia declarada en la página consultada; ese hueco se mantiene, sin importar términos del host por asociación. Las releases pueden cambiar después del corte y una página accesible no prueba disponibilidad futura.

## Actualización y vigencia

La información dinámica queda fechada al 31-dic-2026. Antes de instalar, volver a comprobar release, estado, propietario, licencia, paquete, firma, asset exacto y compatibilidad con el host. Para repositorios de plugins, revisar el manifest y cambios de API en cada actualización. Para módulos root, repetir la evaluación antes de cada instalación y preparar recuperación. Esta guía no ofrece vigilancia automática ni avisos futuros.

## Elegir el nivel de confianza con evidencia

No hace falta prometer certeza total para tomar una decisión responsable. Se puede clasificar una ruta en dimensiones concretas: identidad del repo documentada, licencia visible, release fechada, hash publicado, firma comprobada, relación source/artefact explicada, compatibilidad documentada, permisos entendidos, recuperación preparada. Una dimensión ausente no invalida automáticamente todo proyecto, pero sí limita lo que podemos decir. Si la firma no se verificó, no se escribe “firma comprobada”. Si el código no se leyó, no se escribe “auditado”.

Hay un orden práctico para anotar los hallazgos. Primero registra el hecho observable, como “la página oficial etiqueta v1.7.6 como release y la fecha visible es 18 de diciembre”. Luego registra la interpretación limitada: “hay un artefacto con esa etiqueta publicado por este repo”. Después expresa el hueco: “no comprobamos que el archivo instalado en un dispositivo coincida con el asset”. Separar esas tres frases evita que una inferencia se disfrace de prueba.

En una tabla de inventario, cada fila debe conservar el enlace exacto que se inspeccionó, el día de lectura y el tipo de evidencia. Una URL a la portada de un proyecto puede sustentar que el README existe, pero para una versión se necesita la página de releases o un tag. Para una licencia se necesita el archivo LICENSE o una declaración oficial. Para una compatibilidad, se necesita la tabla de compatibilidad o documentación del mantenedor. No es necesario reunir muchos enlaces si cada uno responde con precisión a su afirmación.

Cuando una página no carga o se contradice, anota ambas cosas. No cambies el dato viejo por el nuevo sin una nota fechada si el registro ya se había publicado. Los proyectos pueden corregir su release, mover un repositorio o cambiar su license file. Una revisión trazable explica cuál página se leyó y cuándo. Si la fuente primaria no aclara el conflicto, declara que la pieza no pudo resolverlo y deja la decisión sin recomendar.

La publicación evita sumar rankings de estrellas, descargas o paquetes porque el corte y la forma de contar cambian. Un catálogo puede contar cada variante de arquitectura como un artefacto; otro presenta un solo producto con varias descargas. Comparar esos números como si midieran la misma cosa sería engañoso. Esta guía explica criterios de comprobación, no un podio de tiendas.

También se evita afirmar que una app concreta “protege la privacidad” solo porque su código tenga licencia libre. El software puede ser estudiable, pero una persona necesita revisar la versión que usa, sus dependencias, configuración, red y servidor. Un proyecto de código abierto puede tener builds firmadas por terceros; un binario publicado por el autor puede contener errores; una compilación reproducible puede reducir una clase de duda sin resolver todas. Las palabras deben seguir a la evidencia.

Las recomendaciones de seguridad se mantienen en nivel de procedimiento: usar fuentes oficiales, conservar copias, revisar permisos, cambiar una cosa a la vez y no entregar credenciales a extensiones desconocidas. No se da un veredicto sobre la legalidad de fuentes de contenido, no se recomiendan repositorios de streams ni se enseña a saltar restricciones de servicio. Si el lector necesita una decisión legal o una evaluación de seguridad profesional, este análisis documental no la sustituye.

## Casos de lectura: cómo no confundir una señal con otra

### Caso A: el catálogo muestra una app

La app aparece en una lista y el botón abre una descarga. Eso prueba que el catálogo tiene una entrada y que el botón conduce a algún recurso. El siguiente paso es seguir el enlace hasta identificar el repositorio de origen. Si el vínculo termina en un mirror o URL abreviada, busca documentación oficial que explique esa ruta. La entrada del catálogo no responde quién firmó el archivo.

Después compara el nombre de paquete y la versión indicados por el repositorio con lo que el instalador presenta. Si el catálogo no publica la fecha del artefacto, no inventes una. Si hay una página de releases, registra el tag exacto. Si el proyecto cambió de dueño, confirma el anuncio desde una fuente del proyecto y verifica el dominio nuevo de forma independiente.

### Caso F: la página dice “Latest”

“Latest” es una etiqueta del sistema de releases de la forja o del proyecto. Puede existir una prerelease más nueva o una nightly posterior. Lee si la página distingue “Latest” y “Pre-release”. Para una app concreta, verifica el canal que el mantenedor recomienda. En esta pieza, cuando la página no expone una release numerada, decimos “sin release visible” en vez de asignar una versión al último commit.

## Preguntas frecuentes

**¿Una tienda conocida garantiza que cada paquete sea seguro?**
No. La tienda puede tener políticas, verificación de índice y controles de firma, pero hay que revisar qué cubre cada proceso. Una fuente externa, mirror o build de terceros añade responsables nuevos.

**¿Qué diferencia hay entre una forja y una tienda?**
La forja aloja código y herramientas de colaboración. Una tienda presenta y distribuye apps. Algunas tiendas leen releases de forjas, pero la forja no valida automáticamente cada archivo que un proyecto sube.

**¿Si la app es de código abierto, el APK está comprobado?**
No necesariamente. El código visible y el APK son objetos distintos. Para enlazarlos se necesita conocer quién compiló y firmó, y qué proceso usó. Esta revisión no hizo builds reproducibles.

**¿Un checksum sustituye la firma?**
No. El checksum compara contenido; la firma ayuda a asociar un paquete con una clave. Ninguno, por sí solo, demuestra que el programa sea seguro.

**¿Puedo añadir cualquier URL de repositorio a una tienda?**
La app puede permitirlo técnicamente, pero antes hay que verificar quién controla esa URL, qué publica, cómo firma sus índices y cómo quitarla. No copies URLs de comentarios al azar.

**¿Qué hago si dos canales tienen firmas distintas?**
No desinstales antes de exportar los datos. Confirma qué canal quieres conservar, revisa la clave y las instrucciones del proyecto. Android puede no permitir que una firma sustituya a otra.

**¿Un catálogo de plugins garantiza que los plugins funcionen?**
No. Puede publicar un manifest válido mientras una página remota cambia o un plugin deja de ser compatible con el host. El estado del catálogo y el estado de cada plugin deben medirse aparte.

**¿CloudStream revisa sus repositorios de providers?**
El README oficial de la app dice que extensiones de terceros no están moderadas ni avaladas por el proyecto. No tomes una lista externa como lista oficial revisada.

**¿Una licencia MIT o GPL autoriza el contenido que busca una extensión?**
No. La licencia del código no concede derechos sobre páginas, marcas o medios que el software consulte. La pieza no determina si un uso concreto está autorizado.

**¿Qué dato guardo para poder revisar una instalación después?**
Nombre y URL del repo, fecha, release/tag, versión del host, identificador del paquete, canal de descarga y resultado de la comprobación de firma o hash. No guardes tokens ni claves privadas en notas compartidas.

**¿Se probó alguna instalación o firma en un Android?**
No. Se revisaron documentos, repositorios y páginas de releases. No se instaló, ejecutó, compiló ni inspeccionó binariamente ningún artefacto.

**¿Cada cuánto se debe revisar esta guía?**
Antes de instalar o actualizar. Los repositorios pueden cambiar de dueño, versión, licencia, forma de firmar o compatibilidad después del corte. Esta publicación no vigila esos cambios automáticamente.

## 🔗 Enlaces

— ¿De dónde vino ese APK? pregunta el teléfono.
— Del enlace, responde la persona. Y abre el recibo.

La Bandita informa a partir de fuentes fechadas.

Una app se puede instalar en un toque; la confianza se arma revisando cada mano que la pasó.

**Nota del corte — 31-dic-2026:** estados y versiones reflejan las páginas oficiales consultadas en esa fecha; vuelve a comprobar antes de instalar o actualizar.

### La fuente que anuncia un APK

Una página de release puede enlazar un APK, un comprimido, un bundle o paquetes divididos: anota el asset exacto y su commit; si falta la conexión documental con el código, registra el límite y no conviertas la fecha del asset en fecha del último cambio.

### La firma que Android recuerda

Android usa el certificado de firma para decidir si un paquete puede actualizar una instalación existente; si la firma cambia, la actualización puede fallar o exigir migración, y ese aviso es una protección, no un obstáculo que esquivar.

### La extensión que apunta a una web

Un parser depende de la web que consulta: comprueba por separado manifiesto, plugin, versión del host y sitio, y no uses una sesión personal para probar una fuente cuyo operador no conoces.

### La versión de API y el host

El número de API describe la interfaz host–complemento: guarda ambos números y consulta la tabla de compatibilidad del equipo; si falta, dilo en vez de prometer compatibilidad por parecido de nombre.

### La licencia de un índice

La licencia del lector no se traslada a su repo de plugins ni resuelve derechos de scripts, iconos, marcas o contenidos: revisa el archivo del repositorio concreto y su alcance declarado.

### La tienda que agrega fuentes

Con repos configurables, cada URL añadida tiene un operador: anota la fuente por separado del nombre del cliente y, para quitarla, usa los controles del propio cliente comprobando si los paquetes ya instalados permanecen.

### El cartelero que recomienda

Un directorio tipo awesome es editorial, no una tienda: una entrada antigua no demuestra que el proyecto siga vivo; abre el upstream y verifica su release antes de descargar desde otro sitio.

### El gestor de módulos

El gestor muestra y descarga el ZIP, pero el módulo tiene su propio instalador y efectos: busca scripts, archivos que modifica, compatibilidad, dependencias y método de desactivación.

### El changelog como evidencia

Las notas de release dicen qué declara el proyecto que cambió, no que funcione en todos los teléfonos: formula «la nota indica X» y separa «no se probó aquí».

### El repositorio sin release

Si un repo publica por ramas y acciones, sin tags: registra rama, commit o actualización observable, manifiesto y fecha de lectura; no inventes una versión mirando el conteo de commits.

### El asset que no se puede confirmar

Sin checksum firmado, certificado publicado o build documentado, la identidad del archivo queda menos verificable: describe lo que sí se ve y deja constancia de la ausencia, sin usar un detector de malware como sustituto de la procedencia.

### El permiso amplio

Un permiso de todos los archivos o de sistema debe explicarse en función de la tarea; si el efecto no está explicado, no lo adivines por la descripción del catálogo.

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
