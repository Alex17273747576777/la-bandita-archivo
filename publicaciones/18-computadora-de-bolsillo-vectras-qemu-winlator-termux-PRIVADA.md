# Publicación 18 — Archivo privado · Computadora de bolsillo: Vectras, QEMU, Winlator y Termux

La Bandita · 31 de diciembre de 2026

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Vectras: dos ediciones y una máquina virtual
├── QEMU: emulación y virtualización
├── Winlator: compatibilidad de programas Windows
├── Termux: terminal y paquetes para Android
├── Comparativa: elegir, combinar o parar
├── Licencias, riesgos y cuidado del teléfono
├── Primeros pasos para evaluar sin engañarse
├── ⚖️ Veredicto
├── 🕳️ Huecos declarados
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces y fichas

## ⚡ En una página

Una computadora de bolsillo no es una promesa de convertir cualquier teléfono en una laptop. Es una manera de explorar cuatro tipos de software que llevan tareas distintas al Android: Vectras organiza máquinas virtuales; QEMU es un motor de emulación y virtualización que otros proyectos pueden integrar; Winlator busca ejecutar ciertos programas de Windows mediante capas de compatibilidad y traducción; Termux ofrece una terminal y paquetes de herramientas para trabajar en el entorno de Android. No son cuatro nombres intercambiables ni una carrera de velocidad.

El corte documental de esta guía es el 31 de diciembre de 2026. Se revisaron páginas oficiales de proyectos, documentación, releases y licencias disponibles públicamente. La orientación se limita a lo que esas fuentes dicen. No se compilaron aplicaciones, no se instalaron APK ni sistemas invitados, y no se midieron rendimiento, temperatura, batería, compatibilidad de programas ni estabilidad en un dispositivo. Una versión publicada no equivale a una prueba nuestra.

La decisión mejora si primero nombras el trabajo: ¿necesitas un sistema invitado completo, una aplicación Windows concreta, una consola de comandos o solo abrir archivos y navegar? Si ninguna herramienta tiene procedencia clara, requisitos compatibles y una licencia entendible, parar es una decisión válida. Para reducir pérdidas, empieza con archivos de prueba, conserva originales y no entregues permisos o credenciales para “hacer que funcione”.

La vieja pieza sobre este tema figura en el mapa de reconstrucción como “18 — EL BOLSILLO QUE SE VOLVIÓ COMPUTADORA” y está clasificada “SIN EQUIVALENTE”. Esta publicación retoma únicamente la temática general. Sus datos, consejos y evaluaciones se escribieron de nuevo con el corte de hoy; los números de aquella publicación no se trasladan.

## Vectras: dos ediciones y una máquina virtual

### Qué es

Vectras se debe leer por edición. El producto que hoy presenta el sitio oficial para Play Store es una aplicación de máquinas virtuales para Android, con runtime invitado QEMU x86_64 y opciones de pantalla SPICE/VNC. Su página declara Android 11 o superior y dispositivo ARM64, muestra la versión 1.1.1 y explica que ofrece descarga gratuita con compras integradas. También separa funciones gratuitas de funciones Premium: entre los ejemplos documentados, crear máquinas desde una imagen propia aparece como capacidad Premium. Esto describe la ficha y el producto ofrecido; no certifica compatibilidad en todos los teléfonos que cumplen esos dos requisitos.

Existe además una edición comunitaria con repositorio público propio en GitHub. Ese repositorio la identifica como Community Edition, describe el proyecto como aplicación Android basada en QEMU y ofrece una licencia GPL-2.0. La licencia de ese repositorio no se debe presentar como licencia universal del producto de Play Store: son ediciones distintas, con canales, código y condiciones que el lector debe identificar por separado. Si una página comercial no expone una licencia de aplicación completa, se registra como “no declarada en la ficha consultada” y se revisan sus términos oficiales; no se infiere una licencia abierta por el motor incorporado.

### Para qué puede servir en un teléfono

Una máquina virtual crea un invitado con memoria, procesadores y disco virtual asignados. Vectras puede interesar a quien quiere estudiar el arranque de un sistema, probar una imagen autorizada o abrir una máquina ya preparada, dentro de las opciones de la edición elegida. La documentación describe administración, perfiles de hardware virtual, medios de instalación y exportación. Eso permite formular un plan de evaluación; no prueba que un invitado específico vaya a iniciar ni que la interfaz resulte cómoda en una pantalla pequeña.

La máquina invitada consume recursos del anfitrión. El teléfono sigue administrando memoria, almacenamiento, calor y energía, y Android puede limitar procesos en segundo plano. El disco virtual también ocupa espacio real. Una imagen grande puede tardar en descargarse y puede llenar el almacenamiento incluso si el sistema invitado parece pequeño. No hay una regla universal de “la mitad de la RAM” o “funciona en gama baja”: la documentación debe leerse junto a los requisitos del invitado y las características concretas del equipo.

### Límites y evaluación responsable

Antes de pagar o instalar, identifica la edición, canal, versión, coste que se muestra, permisos, términos, política de privacidad y método de actualización. En el producto Play Store, la presencia de una entrada en una tienda ayuda a identificar el canal, pero no demuestra que una imagen de sistema tenga licencia ni que una máquina sea segura. En Community Edition, que el código fuente esté publicado tampoco significa que cada compilación distribuida por terceros corresponda a ese código.

La primera evaluación sensata es pequeña: leer requisitos, confirmar que tu dispositivo coincide con lo documentado, revisar el tamaño del invitado, comprobar de dónde sale la imagen y anotar cuánto espacio libre requiere. Si decides instalar, usa el canal oficial, configura una máquina de prueba con datos desechables, no conectes carpetas personales y guarda un respaldo de cualquier disco virtual antes de cambiarlo. Si el invitado no arranca, anota el error y detén la sesión; no aumentes memoria o permisos al azar.

### Ficha documental al corte

**Vectras VM, producto Play Store** · https://getvectras.com/ · versión mostrada: 1.1.1, corte 31-dic-2026 · requisitos publicados: Android 11+ y ARM64 · última fecha de publicación/push: no visible en la ficha consultada · licencia del producto: no declarada como licencia de software en la ficha; términos comerciales y compras integradas se consultan por separado · descripción oficial: “QEMU-powered virtual machines for Android” · nota: sitio oficial consultado 31-dic-2026; la ficha ofrece acceso gratuito y compras integradas y separa capacidades gratuitas/Premium. No se infiere la licencia del producto a partir de QEMU.

**Vectras VM Community Edition** · https://github.com/xoureldeen/Vectras-VM-Android · versión/release: no se afirma aquí una versión distinta sin una release oficial visible verificada en el corte · push: página de actividad consultada 31-dic-2026; no se fija fecha de último commit cuando la página no la muestra de forma verificable · licencia del repositorio: GPL-2.0, según archivo LICENSE y etiqueta oficial · descripción citada: “It's a Virtual Machine App for Android Which is Based on QEMU, Community Edition.” · nota: esta ficha describe el repositorio comunitario, no el producto de Play Store.

## QEMU: emulación y virtualización

### Qué es

QEMU es un proyecto de software libre que ofrece emulación genérica de máquinas y virtualización. Su documentación distingue ejecución de sistemas completos, emulación en modo usuario y virtualización apoyada en tecnologías disponibles en el anfitrión. La forma útil de entenderlo es como un conjunto de motores y herramientas: puede simular una arquitectura o máquina y, bajo condiciones compatibles, acelerar ciertas cargas usando virtualización. El modo concreto depende del sistema anfitrión, la arquitectura, las opciones compiladas y el hardware; una descripción general no significa que todo modo esté disponible dentro de Android.

QEMU no es por sí mismo una app Android sencilla con asistentes, catálogo o tienda de imágenes. Vectras puede integrar componentes QEMU y ponerles una interfaz; otras distribuciones también pueden empaquetarlos. Al evaluar una app derivada, hay que distinguir el código del motor, los cambios del empaquetador, la interfaz, los servicios remotos y las imágenes invitadas. La licencia de QEMU no convierte automáticamente el producto que lo integra en software abierto: cada parte conserva su licencia y sus obligaciones.

### Release y licencias

El portal oficial de QEMU muestra la versión 11.2.0 con fecha 16 de diciembre de 2026 como release más reciente en el corte consultado. El proyecto distribuye el código bajo GPL-2.0-or-later en las partes que identifica, con archivos y componentes que pueden usar licencias distintas; su documentación de licencia y los avisos del código son la fuente para determinar obligaciones por componente. Para una redistribución no basta con repetir “QEMU GPL”: hay que revisar los avisos de la versión concreta, las dependencias, los cambios y la forma de distribución.

**QEMU** · https://www.qemu.org/ · release más reciente observada: 11.2.0, publicada 16-dic-2026 · push: no aplica como fecha única a una release; la página oficial ofrece la versión y el enlace a cambios · licencia: GPL-2.0 para el proyecto; partes de QEMU tienen licencias específicas según LICENSE · descripción oficial: “A generic and open source machine emulator and virtualizer” · nota: el portal y el índice oficial se revisaron el 31-dic-2026. El hecho de que una app use QEMU no determina la licencia completa de esa app.

### Cuándo mirar QEMU en un teléfono

En Android suele ser más razonable comenzar por una app que documente cómo integra el motor que intentar tratar QEMU de escritorio como si fuera una aplicación móvil lista para usar. QEMU puede ser pertinente si estudias virtualización, arquitectura de invitados o un front-end móvil que lo incorpore. Para ejecutar solo una herramienta de línea de comandos, quizá Termux cubra mejor la tarea, aunque no por eso provee una máquina x86 completa. Para ejecutar un programa de Windows, Winlator puede ser una ruta diferente, con límites distintos.

La compatibilidad depende de la arquitectura invitada y del anfitrión. Emular una arquitectura diferente puede exigir mucho trabajo al procesador; virtualizar no es lo mismo que emular y requiere soporte específico. No prometemos que una imagen de Windows, Linux o cualquier otro sistema arranque en un teléfono dado. La prueba debe empezar por una imagen pequeña, legal y documentada, y terminar si el calor, el consumo, el espacio o la estabilidad dejan de ser razonables.

## Winlator: compatibilidad de programas Windows

### Qué es

Winlator se presenta como aplicación Android para ejecutar programas de Windows con Wine y Box86/Box64. Wine es una capa de compatibilidad que traduce interfaces de Windows a servicios disponibles en sistemas tipo Unix; Box86 y Box64 permiten ejecutar ciertos programas x86/x86_64 sobre procesadores ARM mediante traducción. El conjunto no equivale a arrancar una instalación completa de Windows. La app combina varios componentes, cada uno con alcance y licencia propios, y el resultado depende del programa, sus bibliotecas, gráficos, controlador y dispositivo.

La release oficial consultada muestra Winlator 11.3.0, publicada el 10 de diciembre de 2026. En el repositorio principal aparece LGPL-2.1 en su licencia, pero la distribución incorpora dependencias y componentes con sus propios avisos. No se debe extender una licencia única a Wine, Box86/Box64, controladores, bibliotecas o contenido que el usuario agregue. La descripción de un changelog señala cambios que el proyecto declara; no constituye una medición independiente de rendimiento ni una garantía de que un programa concreto funcione.

**Winlator** · https://github.com/brunodev85/winlator · release 11.3.0, 10-dic-2026 · push: no se afirma fecha única de último commit sin valor verificable en la página de actividad consultada · licencia declarada del repositorio: LGPL-2.1; dependencias y componentes se rigen por sus licencias propias · descripción oficial: “Android application for running Windows applications with Wine and Box86/Box64” · nota: página de releases y licencia consultadas 31-dic-2026; el repositorio enumera correcciones y cambios de componentes, no pruebas nuestras.

### Para qué puede servir y cuáles son sus límites

Winlator puede ser candidato si tienes un programa Windows específico, legal y de requisitos modestos, y quieres estudiar si la combinación de compatibilidad y traducción es suficiente en tu Android. No es una respuesta general a “quiero Windows en el teléfono”. Cada aplicación puede depender de versiones de DirectX, bibliotecas, instaladores, servicios, controladores o arquitecturas que no estén disponibles. Incluso cuando inicia, podría fallar una función secundaria o comportarse distinto al equipo de escritorio.

No recomendamos descargar ejecutables de procedencia desconocida para probar la app. Usa software propio o autorizado, conserva instaladores y datos originales, y evalúa primero con un programa no crítico. No conectes cuentas sensibles durante una primera prueba, no des permisos amplios para sortear un bloqueo y no interpretes un resultado parcial como soporte oficial. Los perfiles y opciones gráficas cambian variables; modifica una por vez y apunta qué cambió.

### Primeros pasos responsables

1. Define el programa concreto y revisa sus requisitos oficiales. Confirma arquitectura y dependencias antes de instalar Winlator.
2. Abre el repositorio y la release oficiales; distingue versión publicada de etiqueta preliminar, verifica nombre de paquete y canal de descarga y lee cambios.
3. Comprueba espacio libre, temperatura y batería disponibles. No uses una sesión larga como primera prueba.
4. Instala solo desde el canal oficial documentado. Si la procedencia del APK no se puede establecer, detén la evaluación.
5. Prepara un contenedor vacío y una copia no crítica del instalador. No compartas carpetas personales ni credenciales.
6. Prueba una función pequeña y registra versión, Android, arquitectura, configuración y resultado. Si falla, no concluyas una causa sin evidencia.
7. Cierra la sesión, observa temperatura y almacenamiento, y elimina solo los datos de prueba que ya respaldaste.

## Termux: terminal y paquetes para Android

### Qué es

Termux ofrece una terminal Android y un entorno de paquetes. Puede servir para aprender comandos, editar archivos, usar intérpretes y herramientas disponibles en sus repositorios, automatizar tareas locales o conectarse a servicios que el usuario administra. No es por sí solo una distribución Linux completa con acceso irrestricto al sistema Android. La app opera dentro de los límites de Android y sus permisos; algunas herramientas requieren condiciones que el teléfono o la versión del sistema pueden no ofrecer.

La página oficial de releases presenta 0.118.3 como release estable y 0.119.0-beta.3 como prerelease en el corte consultado del 31 de diciembre de 2026. “Más nueva” y “estable” no son sinónimos. El canal beta sirve para evaluación de cambios y puede tener fallos; si el objetivo es un entorno de trabajo cotidiano, revisa la recomendación de instalación oficial y evita mezclar fuentes de APK. Termux y sus complementos deben instalarse desde una fuente coherente, porque Android puede rechazar firmas incompatibles.

**Termux: terminal emulator application for Android OS** · https://github.com/termux/termux-app · estable observada: 0.118.3 (22-may-2025); preliminar observada: 0.119.0-beta.3 (22-may-2025), marcada Pre-release · push: la página de actividad/release no aporta aquí una fecha única de último commit confirmada; se omite antes que inventarla · licencia del repositorio de la app: GPL-3.0-or-later, según LICENSE · descripción oficial: “Termux - a terminal emulator application for Android OS extendible by variety of packages.” · nota: página oficial de releases y licencia consultadas 31-dic-2026; los paquetes individuales pueden tener licencias distintas.

### Para qué puede servir, límites y primer uso

Termux puede ser la opción más ligera de estas cuatro para trabajar con texto, código y utilidades de línea de comandos. No necesita simular un escritorio completo para editar un archivo o ejecutar un script disponible en sus paquetes. Aun así, un terminal no vuelve compatible cualquier software Linux: disponibilidad de paquetes, arquitectura, kernel, permisos y restricciones de Android importan. No se debe prometer que un servidor pueda quedar corriendo permanentemente en segundo plano ni que una app externa tenga acceso automático a los archivos de Termux.

Primeros pasos prudentes: instala desde un canal oficial, lee la ayuda de configuración, actualiza la lista de paquetes según las instrucciones vigentes, instala una herramienta conocida por nombre y revisa su documentación. Antes de copiar archivos, distingue el almacenamiento privado de Termux y el almacenamiento compartido de Android. Concede acceso de almacenamiento solo si lo necesitas y comprendes qué habilita. No pegues comandos de internet sin leerlos: una línea puede borrar datos, descargar código o enviar información.

## Comparativa: elegir, combinar o parar

| Necesidad real | Primera opción para evaluar | Qué no concluye esa elección |
|---|---|---|
| Estudiar una máquina invitada completa | Vectras, identificando edición; QEMU como motor | No demuestra que un invitado arranque ni que el producto comercial sea abierto |
| Entender el motor de emulación/virtualización | Documentación y releases de QEMU | No demuestra soporte Android universal ni una experiencia de usuario móvil |
| Probar un programa Windows concreto | Winlator con software propio/autorizado | No convierte Winlator en Windows completo ni garantiza compatibilidad |
| Usar shell, paquetes y herramientas de texto | Termux | No equivale a Linux de escritorio ni elimina límites Android |
| Solo editar texto, leer archivos o navegar | Ninguna de estas cuatro hasta justificarlo | Una app adicional puede añadir consumo, permisos y mantenimiento |

Un usuario puede combinar herramientas, pero cada capa suma una pregunta. Por ejemplo, una VM creada en Vectras puede usar QEMU por debajo; eso no significa que el usuario deba instalar además Winlator y Termux. Si quieres probar un programa Windows, empieza con Winlator de forma independiente. Si quieres una shell, Termux puede ser suficiente. Evita montar una cadena de capas antes de saber qué problema resuelve cada una.

Cuando la respuesta es “no sé qué quiero ejecutar”, la mejor primera acción no es instalar todas las opciones. Es escribir el nombre del programa o tarea, revisar requisitos, determinar si existe versión Android o web oficial y preguntar si un archivo local basta. Una alternativa más simple reduce puntos de fallo. Si una tarea necesita datos personales, credenciales o un entorno de producción, no experimentes con el teléfono principal sin respaldo y evaluación de seguridad apropiada.

## Licencias, riesgos y cuidado del teléfono

Las licencias se aplican a componentes concretos. En esta guía distinguimos el producto de Play Store de Vectras Community Edition; el código QEMU de una aplicación que lo empaqueta; la licencia del repositorio Winlator de los componentes que incorpora; y la app Termux de cada paquete que el usuario instala. Las tiendas, marcas, páginas web, firmware, imágenes de sistemas y programas invitados pueden tener términos propios. Una licencia abierta del motor no concede derecho a descargar cualquier imagen de Windows ni convierte un producto comercial en código abierto.

Hay cuatro riesgos cotidianos que se pueden controlar. Primero, procedencia: usa páginas oficiales y registra URL, versión y fecha; un anuncio o espejo no es evidencia del proyecto. Segundo, datos: prueba con contenido que puedas perder y mantén copia fuera del entorno experimental. Tercero, recursos: máquinas invitadas y traducción pueden calentar el dispositivo, agotar batería o ocupar almacenamiento; detén la prueba si el teléfono se vuelve incómodo o inestable. Cuarto, permisos y comandos: comprende qué acceso concedes y qué hace cada instrucción antes de ejecutarla.

No hay un nivel de aislamiento que autorice decir “el invitado no puede afectar al anfitrión”. Una app puede tener fallos, el sistema invitado puede compartir carpetas o red, y la seguridad depende de configuración y vulnerabilidades. Mantén Android actualizado, limita integración con carpetas y dispositivos, no abras archivos dudosos y no uses el invitado como caja fuerte. Si un uso requiere aislamiento fuerte o protección profesional, busca una plataforma diseñada y evaluada para ese nivel.

## Primeros pasos para evaluar sin engañarse

Empieza con una ficha de objetivo de una oración: “quiero aprender comandos”, “quiero abrir esta imagen autorizada” o “quiero comprobar este programa concreto”. Anota qué resultado observable sería suficiente. Si no puedes describir el resultado, todavía no hay una prueba que ejecutar.

Después confirma identidad. Escribe la URL oficial, propietario del repositorio, edición, etiqueta o versión, fecha de release y licencia aplicable. En Vectras, apunta explícitamente Play Store o Community Edition. En QEMU, señala si miras el proyecto fuente o una app empaquetada. En Winlator, separa el repositorio principal de sus dependencias. En Termux, diferencia release estable de beta y mantén un solo canal de instalación para app y complementos.

Prepara condiciones controladas. Anota modelo, versión de Android, arquitectura, espacio libre y conexión, sin publicar números de serie ni datos privados. Usa un archivo de prueba o invitado pequeño y autorizado. No pongas en juego la única copia de fotos, documentos o bases de datos. Antes de tocar un disco virtual, verifica que la copia existe y puede abrirse. Antes de instalar un programa, confirma su procedencia y sus requisitos.

Durante la prueba cambia una variable por vez. Si el invitado no arranca, no aumentes simultáneamente memoria, núcleos, vídeo y permisos: después no sabrás qué influyó. Si una app Windows abre pero no reproduce sonido, anota exactamente ese resultado; no escribas “compatible”. Si un comando falla, guarda el mensaje de error sin incluir secretos. Si el teléfono se calienta, pausa; no conviertas el calor en una competencia.

Cierra con una de tres conclusiones: sirve para esta tarea y bajo estas condiciones; no sirve en esta configuración y falta aislar la causa; o no se puede concluir porque falta documentación o prueba. La tercera conclusión es información útil. Repite la evaluación solo si puedes cambiar algo de manera controlada y reversible.

## 🧪 Lo que se probó

Se hizo revisión documental y estática de páginas oficiales de QEMU, Winlator, Termux y Vectras, incluyendo releases visibles, descripciones y licencias consultables. La fecha de corte de esta lectura es 31-dic-2026. Se comparó la distinción entre edición comercial de Vectras y Community Edition. No se ejecutaron builds, no se instalaron APK, no se usaron máquinas virtuales, no se lanzaron programas Windows y no se instalaron paquetes Termux. Por tanto, no tenemos resultados propios de compatibilidad, consumo, seguridad dinámica, estabilidad, facilidad de uso ni rendimiento.

La fecha de publicación de una versión es verificable en la página del proyecto; el comportamiento real en un teléfono queda fuera de lo probado. Si un lector quiere convertir esta orientación en una prueba práctica, debe anotar su propio dispositivo, versión, canal, configuración y resultado, y no atribuir esa observación a todos los usuarios.

## ⚖️ Veredicto

**Se puede afirmar:** las cuatro herramientas cubren tareas diferentes; las releases y licencias declaradas se citan según las páginas oficiales consultadas; Vectras tiene edición Play Store y Community Edition separadas.

**Queda como hipótesis:** cuál opción será cómoda o suficientemente rápida para una persona concreta; depende del dispositivo, configuración, invitado o programa.

**No se sabe aquí:** compatibilidad práctica, autonomía, temperatura, estabilidad y seguridad dinámica porque no se probó en un teléfono.

## 🕳️ Huecos declarados

No se inspeccionaron binarios ni se verificaron firmas criptográficas de APK. No se hicieron pruebas con dispositivos, invitados o software real. La licencia y términos del producto de Play Store se describen solo hasta lo que expone la ficha consultada; el lector debe revisar los términos oficiales vigentes antes de una compra o uso. Las licencias de dependencias individuales de Winlator, QEMU y paquetes Termux requieren revisar cada aviso de la versión y configuración concreta. El estado de un último commit no se afirma cuando no fue visible y comprobable en las páginas consultadas. No se ofrecen instrucciones para obtener sistemas operativos, juegos o aplicaciones sin autorización.

## 🔁 Actualización y vigencia

Corte documental: 31 de diciembre de 2026. Las releases, requisitos, precios, términos, licencias y páginas de descarga pueden cambiar. Antes de instalar, pagar, actualizar o redistribuir, vuelve a abrir las fuentes oficiales y registra la fecha. Una release posterior no corrige automáticamente esta guía; requiere revisar el componente afectado y publicar la corrección con fecha. La ficha de Termux debe revisarse de nuevo si la beta pasa a estable. La ficha de Vectras debe conservar separadas ambas ediciones mientras el sitio y el repositorio las presenten como productos distintos.

## ❓ Preguntas frecuentes

**¿Vectras es completamente open source?**

No se puede afirmar eso del producto Play Store a partir de que use QEMU. El repositorio comunitario sí publica una edición Community Edition con GPL-2.0. Revisa la edición, código, términos y canal exactos.

**¿QEMU es lo mismo que Vectras?**

No. QEMU es el proyecto de emulación y virtualización; Vectras es una aplicación que usa QEMU y añade interfaz y funciones de administración. La licencia del motor no define automáticamente la aplicación completa.

**¿Winlator instala Windows en el teléfono?**

No es la descripción correcta. Winlator combina Wine y Box86/Box64 para intentar ejecutar ciertos programas Windows en Android. No equivale a iniciar una instalación general de Windows ni asegura que cada programa funcione.

**¿Termux es una computadora Linux completa?**

Es una terminal y entorno de paquetes para Android. Puede brindar herramientas potentes, pero está sujeto a Android, arquitectura, paquetes disponibles y permisos. No se debe describir como acceso irrestricto al sistema.

**¿Cuál versión de Termux debo elegir?**

La release page consultada marca 0.118.3 como estable y 0.119.0-beta.3 como preliminar. Elige según el uso y las instrucciones oficiales actuales, y no mezcles APK de canales con firmas distintas.

**¿QEMU 11.2.0 funciona en mi teléfono?**

La release existe y está fechada el 16-dic-2026. Eso no prueba que una compilación concreta corra en Android ni que tenga aceleración. Revisa el front-end, arquitectura y documentación específica.

**¿Winlator 11.3.0 soporta mi juego o programa?**

La versión no basta para responder. Hay que revisar el programa, arquitectura, bibliotecas y controladores, y probar una copia legal en una configuración controlada. Esta guía no hizo esa prueba.

**¿Una máquina virtual protege mis archivos Android?**

No se debe asumir aislamiento total. Carpetas compartidas, red, permisos y fallos de software pueden crear puentes. Mantén la integración mínima y usa datos de prueba.

**¿Puedo descargar una ISO desde cualquier catálogo que aparezca en la app?**

No. Comprueba el origen, licencia y autorización de cada imagen. La existencia de una lista o botón de descarga no demuestra que tengas derecho de uso.

**¿Qué hago si el teléfono se calienta o se queda sin espacio?**

Detén la sesión, cierra la app y deja enfriar el equipo. Revisa cuánto ocupa el disco virtual y conserva copias antes de borrar. No hay obligación de seguir una prueba que incomoda o pone datos en riesgo.

**¿Cuál opción conviene si solo quiero aprender programación?**

Empieza por la tarea. Si quieres comandos y herramientas disponibles en Android, evalúa Termux; si quieres una app móvil nativa, quizá ninguna de estas cuatro sea necesaria. QEMU y Winlator agregan complejidad que no hace falta para todos los ejercicios.

**¿Se probaron estas herramientas en un teléfono?**

No. Este es análisis documental y estático. No se compilaron ni instalaron; no se prometen resultados observados en dispositivo.

## 🔗 Enlaces y fichas

- **Vectras Play Store y documentación oficial:** https://getvectras.com/ — versión mostrada 1.1.1, requisitos Android 11+ y ARM64; términos https://getvectras.com/terms y privacidad https://getvectras.com/privacy. La ficha oficial no declara licencia de software; sus términos dicen “All rights reserved”.
- **Vectras Community Edition:** https://github.com/xoureldeen/Vectras-VM-Android — repositorio comunitario y LICENSE GPL-2.0.
- **QEMU:** https://www.qemu.org/ — release 11.2.0 (16-dic-2026); https://download.qemu.org/ — fuentes oficiales; documentación de licencias en https://www.qemu.org/docs/master/about/license.html.
- **Winlator releases:** https://github.com/brunodev85/winlator/releases — 11.3.0 (10-dic-2026); repositorio y licencia: https://github.com/brunodev85/winlator y https://github.com/brunodev85/winlator/blob/main/LICENSE.
- **Termux releases:** https://github.com/termux/termux-app/releases — 0.118.3 estable y 0.119.0-beta.3 preliminar; repositorio y licencia: https://github.com/termux/termux-app y https://github.com/termux/termux-app/blob/master/LICENSE.

**Meme original**

—¿Cuánta RAM le doy a la máquina invitada?
—Primero pregúntale al anfitrión si ya terminó de respirar.

La Bandita informa a partir de fuentes fechadas.

Una prueba pequeña y anotada enseña más que cuatro instalaciones hechas a ciegas.

### Nota al pie · verificación final · 31 de diciembre de 2026

Cifras de release y estado revisadas en las páginas oficiales enlazadas en esta sección. Si el dato cambia después del corte, esta ficha queda fechada y necesita una actualización nueva; no se corrige en silencio.

## Cuaderno de decisiones: casos que cambian la respuesta

### Caso: el teléfono tiene poco espacio libre

Una máquina virtual no cabe “dentro de la nube” por arte de magia. La descarga, el instalador, el disco virtual y los archivos temporales compiten por almacenamiento real. Si tu espacio libre es limitado, primero calcula lo que ocupa el recurso invitado y cuánto margen exige Android para funcionar. Una tarjeta externa no siempre puede alojar una imagen o servir como disco de trabajo; depende de la app, formato y permisos. Empieza con Termux si la necesidad es un ejercicio de consola, o busca una aplicación Android ligera para una tarea cotidiana. Si la tarea sí exige un invitado, no borres archivos importantes para forzar la instalación. Decide después de respaldar, medir y confirmar que el invitado se puede quitar limpiamente.

### Caso: quieres aprender cómo arranca otro sistema

Aquí QEMU como concepto y Vectras como interfaz móvil pueden ser relevantes. La pregunta inicial no es “¿corre Windows?”, sino qué arquitectura y sistema puedes estudiar con una imagen autorizada y qué documentación acompaña ese invitado. Un sistema que arranca no significa que red, audio, vídeo, periféricos y apagado funcionen. Registra cada parte por separado. El primer objetivo didáctico puede ser observar el proceso de arranque y apagar correctamente; no hace falta instalar paquetes ni conectar carpetas. Si el ejercicio no necesita el teléfono, el mismo estudio quizá sea más fácil en una computadora de escritorio ya disponible.

### Caso: tienes un programa Windows que usas a diario

Antes de instalar Winlator, revisa si el fabricante ofrece versión Android o web oficial. Si existe, esa puede ser una ruta de menor complejidad. Si no existe, anota versión del programa, arquitectura, dependencias, tipo de licencia y datos que requiere. Prueba una copia autorizada sin iniciar sesión en una cuenta crítica. Distingue “instalador completó”, “ventana abrió”, “función principal completó” y “archivo guardado correctamente”: son resultados separados. Un éxito de instalación no prueba que la tarea diaria sea fiable. No pongas la única copia de un proyecto en un entorno que apenas estás evaluando.

### Caso: una guía en internet ofrece un contenedor listo

“Listo” describe conveniencia, no procedencia. Confirma quién preparó el contenedor, qué sistema incluye, qué cambios le hizo, qué licencia tiene y qué datos recopila. Una imagen puede traer programas, usuarios, contraseñas de ejemplo o scripts de arranque que no esperas. Si no puedes reconstruir su origen, busca una fuente mantenida por el titular del sistema o no la uses. No des por bueno un archivo porque un vídeo muestre una pantalla conocida. Comprueba sumas solo cuando la fuente oficial publica el valor y el mecanismo; una suma descargada junto al archivo desde el mismo espejo no acredita por sí sola la identidad.

### Caso: quieres llevar una máquina de un teléfono a otro

La portabilidad depende de formato, edición y compatibilidad, no del nombre “VM”. Antes de exportar, apaga correctamente la máquina, conserva copia del disco original y lee qué metadatos incluye el paquete. No supongas que una exportación contiene la licencia del sistema invitado, contraseñas, configuraciones de red o controladores necesarios. En el segundo teléfono importa una copia y compara el comportamiento sin borrar la primera. Registra origen, versión, formato y fecha. Si una herramienta necesita una conversión, trabaja sobre una copia y verifica que el original sigue intacto. Un archivo exportado no constituye respaldo si no has probado que puede importarse.

### Caso: necesitas usar periféricos externos

Teclado, ratón, monitor, almacenamiento extraíble y USB dependen de Android, el teléfono, el adaptador, el controlador y la app. Una página que menciona soporte general no garantiza que la combinación concreta funcione. Anota cada elemento y prueba uno a la vez con datos no críticos. Observa también permisos y consumo. Si conectar un dispositivo requiere conceder acceso a todos los archivos, entiende el alcance antes de aceptar. En una VM, el invitado puede ver el periférico de forma distinta al anfitrión. En Winlator, una entrada de teclado no convierte un programa en una interfaz táctil cómoda. El límite práctico puede ser ergonomía, no potencia.

### Caso: quieres usarlo sin conexión

La descarga de la app, paquetes, imagen y dependencias puede requerir internet aunque luego el invitado se ejecute localmente. Comprueba qué recursos hacen llamadas de red al abrirse y qué funciones dependen de servicios. No desconectes una máquina importante como prueba inicial: puede afectar activaciones, sincronización o archivos. Termux puede ejecutar muchas herramientas locales, pero instalar o actualizar paquetes normalmente necesita sus repositorios. Winlator puede abrir un programa local, aunque un programa particular podría requerir servicios de autenticación. Documenta exactamente qué significa “offline” para tu tarea: sin Wi-Fi, sin datos móviles o sin ninguna interfaz de red.

### Caso: la batería es prioridad

No hay una cifra de autonomía universal que podamos dar. La carga cambia con CPU, pantalla, brillo, radio, estado de batería, proceso invitado y configuración. El número publicado por otra persona corresponde a su dispositivo y sesión. Si quieres medir, parte con el teléfono cargado, registra duración, brillo, conectividad, temperatura ambiental aproximada y tarea, y detén la prueba si aparece calor incómodo. Repite con una sola variable distinta. No uses un resultado para prometer horas de trabajo a otra persona. A veces la alternativa más sensata es ejecutar la tarea en otro equipo y usar el teléfono como terminal de acceso.

### Caso: te preocupa la temperatura

Una sesión exigente puede calentar un teléfono, y Android puede reducir velocidad o cerrar procesos. Eso no permite inferir por sí solo una avería, pero sí es una razón suficiente para pausar. No recomendamos ignorar avisos del sistema, cargar rápidamente mientras se exige el procesador ni mantener el dispositivo bajo una almohada. Si la carcasa quema, la batería se hincha o aparece un aviso, termina la sesión y sigue la guía del fabricante del equipo. En esta revisión no se midieron temperaturas; el criterio es prudencia y la información del propio teléfono, no una promesa de que una herramienta sea fría.

### Caso: una app pide permisos que parecen excesivos

Pregunta qué función requiere cada permiso. Acceso a archivos puede ser necesario para importar una imagen, pero eso no explica automáticamente acceso a contactos o ubicación. Revisa la documentación oficial y el panel de permisos de Android. Si la explicación no está disponible, no concedas el permiso por presión. Puedes probar una ruta local más limitada o abandonar la herramienta. El permiso del sistema no es una certificación de seguridad de la app. También revisa qué carpetas quedan expuestas al invitado y qué conexiones de red se abren. La decisión debe basarse en la tarea concreta, no en la promesa de que “todos le dan aceptar”.

### Caso: la documentación y la pantalla no coinciden

Las interfaces cambian entre versiones y ediciones. Si una guía muestra un botón que tu versión no tiene, detén la secuencia y comprueba si se refiere al mismo canal y versión. No descargues una compilación más antigua de un sitio aleatorio para imitarla. Busca notas de release o documentación oficial actual. Registra el texto de la pantalla y la versión para que el reporte sea útil. Una diferencia puede ser un cambio de interfaz, una opción Premium, un idioma distinto o una edición separada. Sin evidencia no elijas una explicación. Evita capturas que expongan cuentas, identificadores o archivos personales.

### Caso: debes decidir si pagar por una función Premium

El pago debe responder a una necesidad que ya puedas describir. Revisa qué función incluye, precio actual, periodo, cancelación, reembolso y términos de compra en la ficha oficial de Play Store. Esta guía no publica un precio porque puede variar por región, impuestos o cambio posterior. Antes de pagar por crear un invitado, comprueba que los requisitos del sistema invitado y el espacio del teléfono son razonables. Una compra no garantiza compatibilidad de software ajeno. Si la función solo resuelve una curiosidad de una tarde, compara con alternativas que ya tienes. Conserva el recibo y no compartas credenciales con quien te ofrezca “activar Premium”.

### Caso: te ofrecen un APK por mensajería

Un archivo enviado por un conocido puede ser auténtico, obsoleto, modificado o malicioso; el nombre visible no permite distinguirlo. Pide el enlace a la página oficial y descarga desde ahí. Comprueba que la ficha, versión y editor coincidan. No instales certificados, perfiles o herramientas de “activación” por una promesa. Si ya instalaste algo y te preocupa, deja de introducir credenciales, desinstala según las indicaciones de Android, revisa sesiones de tus cuentas desde un dispositivo confiable y consulta soporte del fabricante. No afirmamos que un APK concreto sea dañino sin analizarlo; el consejo es no basar confianza en un adjunto sin cadena verificable.

### Caso: el sistema invitado solicita activar o iniciar sesión

Una pantalla de activación no demuestra que la aplicación anfitriona sea defectuosa ni que exista una clave gratis. Revisa los términos del sistema invitado y usa solo una licencia que te autorice. No publiques claves ni descargues activadores. Si la licencia exige conexión, esa condición forma parte de tu evaluación. No pruebes credenciales personales dentro de un invitado cuya configuración y red no entiendes. Cuando no tienes autorización para usar el sistema, cambia a una imagen libre con su fuente y licencia verificadas o detén la prueba. El software libre del motor no cambia las condiciones de la imagen instalada.

### Caso: quieres compartir la máquina con otra persona

Compartir un archivo de disco puede exponer documentos, cuentas abiertas y configuraciones. Antes de entregarlo, cierra sesiones, elimina datos personales, revisa licencias y explica qué software contiene. Si la finalidad es enseñar, quizá una imagen limpia y una cuenta temporal sean más apropiadas. No compartas una contraseña de administrador en un documento público. Una licencia que permite redistribuir código no necesariamente permite compartir el sistema operativo o contenido instalado. Revisa por componente. Para trabajo institucional, consulta las reglas del responsable de datos en vez de mover archivos a una VM personal.

### Caso: trabajas con documentos importantes

No uses la primera prueba para editar el original. Haz una copia y verifica que puedas abrirla fuera del contenedor antes y después. Observa si el programa guarda en el disco invitado, carpeta compartida o almacenamiento de Android. Prueba guardar, cerrar, reabrir y comparar; no basta con ver el botón “Guardar”. Lleva un registro de formato y versión del programa. Si el documento contiene información sensible, el análisis documental de esta guía no sustituye una evaluación de privacidad y seguridad. Evita sincronizar carpetas personales hasta comprender dónde quedan los datos y qué proceso puede leerlos.

### Caso: el objetivo es jugar

Un juego añade requisitos de gráficos, controles, sonido, DRM y servicios en línea. Que una app arranque el instalador no predice si el juego será jugable. Verifica derechos y requisitos, y no uses copias modificadas o archivos pirateados. Prueba una demo o recurso autorizado si existe. Observa controles táctiles, latencia, estabilidad y calor durante una sesión corta. No des por universal un vídeo de otro teléfono. Si el fabricante del juego no admite esa plataforma, conserva esa condición como límite. Una máquina virtual y una capa de compatibilidad pueden tener rutas muy distintas; no mezcles consejos de una con la otra.

### Caso: quieres montar un servidor

Termux puede ser adecuado para aprender una utilidad local, pero un teléfono no garantiza disponibilidad continua. Android puede suspender procesos, cambiar red, aplicar ahorro de energía o desconectar el equipo. Evalúa exposición de puertos, autenticación, actualizaciones y datos antes de poner un servicio accesible desde internet. No compartas claves privadas ni abras el router siguiendo una receta anónima. Para producción, usa una plataforma y un responsable que puedan mantener seguridad y disponibilidad. Una prueba local sin conexión externa no valida que el servicio sea seguro en internet.

### Caso: piensas conectar una carpeta compartida

La carpeta compartida es un puente deliberado entre el anfitrión y el invitado. Puede facilitar intercambio, pero también permitir que un invitado modifique archivos que querías conservar. Empieza con una carpeta vacía que puedas borrar, permisos mínimos y copias guardadas fuera. No compartas todo el almacenamiento. Después verifica qué archivos creó o cambió el invitado y si el anfitrión puede leerlos. La forma de conceder acceso cambia entre aplicaciones y versiones, así que sigue documentación de la edición exacta. Si no puedes identificar la ruta, no habilites la integración.

### Caso: se corta una descarga grande

No asumas que un archivo incompleto se puede reanudar sin daño. Consulta si la app verifica el recurso y si la fuente publica sumas o firmas. Borra una descarga fallida solo cuando comprendas dónde está almacenada y no sea tu única copia. Reintenta desde el sitio oficial y una conexión confiable; no uses un espejo recomendado en un comentario. Comprueba espacio antes de empezar. En el producto de Vectras, los catálogos y la disponibilidad pueden variar por edición y momento, según su propia página. La presencia de un botón no certifica el contenido invitado ni su licencia.

### Caso: la app desaparece de una tienda o cambia de nombre

Una desaparición puede tener muchas causas y esta guía no adivina cuál. Guarda la URL de origen y las notas de versión que ya verificaste. No instales una app homónima como reemplazo. Busca anuncio del desarrollador y documentación que explique continuidad, migración y firma. Si no existe una explicación verificable, pausa actualizaciones y conserva respaldo de datos críticos. Una app comunitaria y un producto comercial con nombres parecidos no son necesariamente intercambiables. La etiqueta “oficial” debe anclarse a un dominio y responsable identificables.

### Caso: quieres contribuir código o reportar un fallo

Para la edición comunitaria de Vectras, QEMU, Winlator o Termux, abre el repositorio correcto y lee reglas de contribución y seguridad antes de subir un reporte. Un issue público no debe incluir claves, números de serie, volcados con datos personales ni imágenes de cuentas. Describe versiones, pasos reproducibles y resultado esperado sin dramatizar. Si el fallo parece una vulnerabilidad, sigue el canal privado de divulgación que publique el proyecto, cuando exista. En el producto de Play Store, el canal de soporte puede diferir del repositorio comunitario. No presupongas que el mismo mantenedor recibe todos los reportes.

### Caso: la tarea se volvió más compleja que el aprendizaje

A veces el ensayo enseña que la herramienta no conviene. Si para abrir un documento debes montar una VM, resolver controladores, compartir carpetas y ajustar cuatro capas, compara con una aplicación Android o una computadora disponible. La alternativa simple no es una derrota: evita mantenimiento que no aporta a tu objetivo. Conserva tus notas para aprender qué requisito faltó. Si continúas, separa los cambios y establece un límite de tiempo, espacio y permisos. Una prueba sin final definido se convierte en una instalación permanente que quizá nadie mantiene.

### Caso: el teléfono es compartido o prestado

No instales sistemas invitados ni almacenes imágenes de gran tamaño sin acordarlo con la persona responsable del equipo. Respeta perfiles de usuario, políticas escolares o laborales y controles parentales. No uses cuentas ajenas ni eludas restricciones administrativas. Una máquina virtual sigue consumiendo almacenamiento y puede afectar el rendimiento del dispositivo compartido. Si la persona propietaria autoriza una evaluación, delimita duración, carpeta y datos, y revierte la prueba al terminar. En un teléfono administrado, consulta al administrador antes de instalar terminales, emuladores o software de ejecución.

### Caso: una actualización rompe tu configuración

Antes de actualizar, lee las notas oficiales y crea una copia que sepas localizar. Anota versión anterior, versión nueva, edición y canal. Si el cambio altera formato de disco, motor, dependencias o permisos, considera probar sobre una copia no crítica. No rebajes a una versión de un sitio externo como primera reacción; podrías perder datos o instalar un paquete alterado. Si hay una incidencia confirmada, revisa el canal oficial de soporte y espera evidencia. Un problema tras actualizar no demuestra de inmediato que la release sea universalmente defectuosa.

### Caso: necesitas una decisión para un aula

Para enseñar, la prioridad es que el objetivo pedagógico pueda alcanzarse con equipos disponibles y licencias claras. No entregues a cada estudiante una imagen de sistema cuyo uso no hayas autorizado. Prepara un ejercicio de bajo riesgo con datos ficticios y una ruta de salida. Mide cuánto tiempo toma iniciar, cerrar y recuperar el entorno en los equipos reales antes de prometer una sesión. Si dependes de la red de la escuela o de permisos administrados, consulta al responsable. Esta guía no valida infraestructura escolar ni requisitos de accesibilidad.

### Caso: te preguntan cuál es “la mejor”

Pide una tarea específica. Para terminal y utilidades, Termux puede ser candidato; para una máquina invitada administrada en Android, mira qué edición de Vectras satisface requisitos; para estudiar el motor, lee QEMU; para un programa Windows concreto, evalúa Winlator. Si la necesidad es escribir una nota o abrir un PDF, probablemente ninguna sea necesaria. Las estrellas, popularidad, edad del proyecto o cantidad de opciones no sustituyen los requisitos. Una recomendación responsable incluye condiciones, versión y aquello que no se ha probado.

## Hoja de registro para una prueba propia

| Dato | Anotación sugerida |
|---|---|
| Objetivo | Una tarea concreta, no “probar todo” |
| Herramienta y edición | Vectras Play Store o Community Edition; QEMU; Winlator; Termux |
| Versión y canal | Etiqueta exacta y si figura estable o preliminar |
| Fuente | URL oficial y fecha en que se consultó |
| Equipo | Modelo general, versión Android y arquitectura; sin identificadores privados |
| Recurso de prueba | Archivo propio/autorizado y copia conservada |
| Permisos | Qué se concedió y qué función lo necesitaba |
| Resultado | Acción observada, mensaje y condición de la prueba |
| Coste práctico | Espacio, duración, calor o batería observados por ti |
| Pendiente | Qué faltó comprobar y por qué |

Esta hoja no crea una certificación ni una puntuación comparable entre teléfonos. Sirve para recordar qué ocurrió en una configuración concreta. Si repites con otra versión, conserva una fila nueva para no mezclar resultados. Publica solo la información que no exponga datos del dispositivo, cuentas, contenido o ubicación. Un registro sencillo ayuda a distinguir evidencia de impresión: “se cerró al cargar este archivo” es más útil que “la app es mala”, siempre que no presentes esa observación como una verdad general.

## Glosario breve para leer documentación

**Anfitrión:** el sistema que ejecuta la herramienta; aquí, Android en el teléfono. **Invitado:** el sistema que corre dentro de una máquina virtual. **Emulación:** reproducción por software del comportamiento de una máquina o arquitectura; puede ser costosa y no promete velocidad nativa. **Virtualización:** uso de soporte del anfitrión para ejecutar invitados con ciertas condiciones; no es equivalente a emulación de cualquier arquitectura. **Capa de compatibilidad:** traducción o adaptación de interfaces para ejecutar ciertos programas sin arrancar el sistema para el que fueron escritos. **Release:** versión publicada por el proyecto con etiqueta y fecha; no equivale a que una distribución de terceros sea idéntica. **Pre-release:** versión preliminar que el proyecto marca como tal. **Dependencia:** componente del que otro software necesita para funcionar; puede tener autor y licencia separados. **Disco virtual:** archivo o recurso donde el invitado guarda datos; ocupa almacenamiento del anfitrión. **Permiso:** acceso que Android permite a una app; no es una señal de que ese acceso sea seguro o necesario.

Cuando una página usa estas palabras de forma amplia, consulta su documentación. “Emulador” puede ser una etiqueta general de tienda y no una descripción técnica precisa. “Compatible” puede referirse a iniciar, no a completar la tarea. “Open source” puede aplicar al repositorio comunitario y no a una edición comercial. El vocabulario ayuda solo cuando se ancla a una versión y a una fuente.

## Cómo leer las fichas sin confundir señales

Una versión tiene nombre y fecha; una etiqueta sin fecha dificulta verificar si corresponde al corte. Un push registra movimiento en un repositorio, pero no demuestra una release estable ni seguridad. Una licencia declara condiciones jurídicas sobre el código que cubre, no calidad, soporte o permiso sobre datos ajenos. Una descripción citada explica cómo el proyecto se presenta; no es una prueba funcional. La nota de la casa identifica qué se revisó y qué queda sin comprobar.

Por esa razón algunas fichas omiten la fecha del último commit: la interfaz consultada no ofrecía un valor que pudiéramos atribuir con confianza al corte. Es preferible registrar “no visible” a transformar una fecha parcial en certeza. Las releases de Termux se publican en la página oficial, pero su fecha antigua no cambia que el estado de la versión más nueva se etiquete como preliminar. Un release estable puede ser anterior a una beta; el estado y la fecha son campos distintos.

La ficha de Vectras necesita dos filas porque el nombre cubre dos ofertas observadas: producto Play Store y edición comunitaria. La primera se documenta desde el sitio del producto, que indica requisitos, versión y compras integradas. La segunda se documenta desde el repositorio que publica fuente y licencia GPL-2.0. No inferimos que ambas tengan idéntico código, distribución, precio o términos. Antes de elegir una, verifica qué instalas y qué condiciones aceptas.

## Resumen de rutas de evaluación

Si tienes claro un programa Windows y una copia autorizada, revisa sus requisitos y evalúa Winlator en una prueba no crítica. Si quieres aprender comandos y paquetes, comienza leyendo la documentación de Termux. Si te interesa una máquina invitada, revisa con atención cuál edición de Vectras estás mirando y qué sistema invitado tienes derecho a usar; lee QEMU para entender el motor. Si solo quieres completar una tarea ligera, compara primero con una aplicación Android. Ninguna de estas rutas obliga a instalar algo.

Después de escoger, registra una sola pregunta: “¿puedo completar esta acción con este recurso en esta versión y este teléfono?”. Define cómo reconocerás éxito, cuánto tiempo dedicarás y qué dato no compartirás. Si aparece una dependencia desconocida, detén la prueba para investigarla. Si necesitas más permisos de los que entiendes, no avances. Si el resultado es negativo, conserva la observación sin adjudicar una causa que no probaste. Así la curiosidad sigue siendo útil y reversible.


## Anexo de trabajo privado: control de procedencia y revisión

Esta copia conserva el texto público completo y añade controles editoriales para revisión interna. No representa pruebas de laboratorio. El objetivo es mantener claras las cadenas de evidencia: una página oficial puede confirmar que el proyecto presenta una versión, pero el sitio por sí solo no demuestra el origen criptográfico de cada archivo descargado. Para eso haría falta revisar firmas o sumas publicadas por el responsable y comprobarlas sobre el artefacto exacto. En esta corrida no se descargaron ni verificaron binarios.

### Registro por componente

- Vectras Play Store: capturar ficha, versión visible, requisitos, compras integradas, documentación de privacidad y términos vigentes. La licencia de software no se infiere del motor QEMU. Mantener cualquier versión comercial separada de la comunidad.
- Vectras Community Edition: verificar el repo, rama, archivo LICENSE, releases y canal de distribución. La licencia GPL-2.0 se atribuye al repositorio señalado, no a todo producto de nombre parecido.
- QEMU: conservar el portal de releases, la fecha 16-dic-2026 de 11.2.0, documentación de licencias y notices de componentes. La licencia efectiva para una redistribución exige revisar los archivos concretos.
- Winlator: conservar release 11.3.0 del 10-dic-2026, LICENSE y avisos de dependencias. No sumar licencias de dependencias en una sola etiqueta.
- Termux: conservar página de releases con stable 0.118.3 y pre-release 0.119.0-beta.3, LICENSE de la app y licencias de paquetes por separado.

### Procedimiento de corrección visible

Si aparece un cambio posterior al corte, guardar primero la versión revisada de la fuente y la hora/fecha de revisión. Corregir el párrafo correspondiente, anotar qué afirmaba la versión anterior, cuál es el dato nuevo, qué fuente lo respalda y cuándo se corrigió. Repetir el barrido del cuerpo y de la lista de enlaces; cambiar una ficha sin actualizar su enlace rompe la correspondencia. Si dos fuentes oficiales se contradicen, describir ambas y mantener el punto como pendiente en vez de escoger sin explicar.

Una nota de versión no demuestra la estabilidad de todas las funciones. Una etiqueta de licencia no equivale a auditoría jurídica de la distribución. Una página comercial no sustituye las condiciones completas de compra. Estas diferencias quedan explícitas para que quien continúe la revisión no use una evidencia como si probara una afirmación distinta.

### Matriz de límites

| Pregunta | Evidencia disponible en esta corrida | Evidencia pendiente |
|---|---|---|
| ¿Qué versión se declara? | Página de release o ficha oficial consultada al corte | Confirmar el paquete instalado por cualquier lector |
| ¿Qué licencia figura? | LICENSE/repositorio o ausencia de licencia declarada en ficha | Avisos de cada componente empaquetado y términos de producto |
| ¿Arranca en Android? | Descripción y requisitos publicados | Ejecución en dispositivo concreto |
| ¿Qué rendimiento tiene? | Ninguna medición propia | Prueba reproducible por modelo, versión y tarea |
| ¿Qué datos recopila? | Documentación disponible | Análisis de tráfico y revisión completa de privacidad |
| ¿Es seguro? | No hay auditoría dinámica en esta corrida | Análisis del binario, dependencias, permisos y comportamiento |

### Cierre para continuidad editorial

La próxima revisión debe volver a comprobar releases, estados estable/preliminar, requisitos comerciales, licencia de la edición comunitaria y notas de dependencias. No hace falta reescribir la guía entera si una sola versión cambia, pero sí comprobar cada sección que depende de ese dato y corregir la fecha en todos sus lugares. Conservar este anexo junto a las tres variantes permite que el siguiente editor sepa qué verificamos y qué no.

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
