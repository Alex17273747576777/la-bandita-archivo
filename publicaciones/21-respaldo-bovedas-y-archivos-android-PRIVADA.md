# Publicación 21 — Archivo privado · Respaldo, bóvedas de claves, 2FA y archivos propios en Android

La Bandita · 31 de diciembre de 2026

🗺️ Mapa de esta guía
├── ⚡ En una página
├── Por qué guardar no es lo mismo que poder recuperar
├── Bóvedas de contraseñas: KeePassDX, KeePass2Android, Bitwarden y Vaultwarden
├── Códigos de dos pasos (2FA): Aegis, Stratum y el archivo de andOTP
├── Copias del teléfono: Seedvault, Neo-Backup y Android-DataBackup
├── Sincronización y copias cifradas: Syncthing, Syncthing-Fork, restic y Kopia
├── Mover y revisar archivos: LocalSend, App Manager y la familia de gestores
├── Galerías y respaldo de fotos: Fossify Gallery, Immich y PhotoPrism
├── Plan práctico paso a paso y simulacro de restauración
├── 🧪 Lo que se probó, ⚖️ Veredicto, 🕳️ Huecos y 🔁 Vigencia
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

Perder un teléfono, romper la pantalla o restablecerlo de fábrica no duele por el plástico ni por el vidrio: duele por lo que solo vivía ahí dentro. Contraseñas que no recuerdas, códigos de dos pasos (2FA) que nadie más tiene, ajustes de aplicaciones, carpetas de trabajo, documentos escaneados y fotos de años enteros forman una cadena donde cada eslabón necesita un cuidado distinto. Esta guía reúne en un solo mapa las piezas de software abierto que cumplen esos papeles en Android —desde las bóvedas de claves y los autenticadores hasta las copias de seguridad, la sincronización entre equipos, los gestores de archivos y las galerías propias— y muestra cómo seguir cada cambio de mantenedor o de estado antes de confiarle tus datos.

El corte de esta publicación es el 31 de diciembre de 2026. Todos los repositorios citados se consultaron ese mismo día contra su página oficial en GitHub (metadatos de API pública, README, etiquetas de release, estado de archivado y archivos de licencia o COPYING cuando la detección automática devolvía ambigüedad). Entre los relevos y estados más visibles al corte están tres señales claras: `syncthing/syncthing-android` aparece archivado y detenido en diciembre de 2024 mientras `researchxxl/syncthing-android` (Syncthing-Fork, al que redirige `Catfriend1/syncthing-android`) publicó `v2.2.0.2` el 15 de diciembre de 2026; `andOTP/andOTP` sigue archivado desde 2022 frente a `beemdevelopment/Aegis` (`v3.4.3`) y `stratumauth/app` (`v1.7.0`); y `SimpleMobileTools/Simple-File-Manager` permanece sin archivar pero sin cambios desde junio de 2024, mientras `FossifyOrg/File-Manager` va por `1.6.5` y `FossifyOrg/Gallery` por `1.14.3`.

Esta guía sirve para responder una pregunta concreta antes de que ocurra un accidente: **qué ayuda esto a decidir mejor y qué le evita perder a quien lee**. Ayuda a elegir la capa adecuada para cada tipo de dato —bóveda, 2FA, copia de sistema, sincronización, gestor de archivos o galería— y a comprobar que exista una ruta real de exportación y restauración. Evita dos pérdidas frecuentes: creer que sincronizar equivale a respaldar, y descubrir demasiado tarde que una copia dependía de una clave olvidada o de una app abandonada.

Lo que NO encontrarás aquí son tutoriales de root paso a paso, listas de servidores ajenos, comparativas de precios en la nube, promesas de seguridad absoluta ni pruebas en un teléfono real. El trabajo es documental y estático: no instalamos APKs, no desciframos bóvedas, no restauramos copias en dispositivo, no auditamos código criptográfico y no prometemos vigilar estos repositorios después del corte. Cuando un dato no está visible en la fuente primaria —por ejemplo, una licencia ambigua en la cabecera de GitHub o la ausencia de releases formales en Seedvault— se declara de frente y se explica cómo se comprobó.

Esta pieza también recoge y reemplaza con datos fechados al corte doce entradas históricas de archivo sobre bóvedas de bolsillo, copias, archivos de oficio, cambio de dueño de gestores y respaldo de fotos. Ninguna cifra vieja de estrellas, versiones o días de inactividad se arrastra desde aquellos borradores: cada número, fecha y licencia que lees aquí salió de la fuente primaria consultada el 31 de diciembre de 2026.

## Por qué guardar no es lo mismo que poder recuperar

Imagina que tienes una caja fuerte en casa, un álbum de fotos en la repisa y las escrituras en una carpeta. Hacerle una foto al manojo de llaves no te deja abrir la puerta si pierdes las llaves. Copiar la caja fuerte a otra habitación del mismo cuarto tampoco te protege si se inunda ese cuarto. Y guardar las copias dentro de una maleta con un candado cuya combinación solo anotaste dentro de la misma maleta es un chiste caro que solo da gracia cuando le pasa a otro.

En un teléfono Android pasa exactamente lo mismo, solo que con nombres técnicos que a veces esconden la diferencia entre cinco trabajos distintos. Mezclarlos es el error número uno cuando alguien intenta cuidar sus datos.

### Las cinco capas de la continuidad personal

**Capa 1: las llaves (contraseñas y passkeys).** Una bóveda cifrada guarda usuarios, contraseñas, notas privadas y, en herramientas compatibles, claves de acceso (`passkeys`). Su archivo debe poder exportarse a un formato documentado —como `.kdbx` en la familia KeePass o exportaciones cifradas/estándar en Bitwarden— y la contraseña maestra tiene que vivir también fuera del teléfono, por ejemplo en papel guardado en un lugar seguro.

**Capa 2: el segundo factor (2FA, TOTP y HOTP).** Es el código de seis dígitos que cambia cada treinta segundos. Si la app de 2FA solo vive en el teléfono y el teléfono muere sin copia cifrada ni códigos de recuperación de cada servicio, recuperar las cuentas se convierte en un trámite largo o imposible. Un detalle crítico que la gente olvida: **guardar el respaldo de la app de 2FA dentro de una cuenta que pide ese mismo 2FA para abrirse** crea un círculo cerrado.

**Capa 3: la copia del sistema y de las aplicaciones.** Android separa los archivos visibles en el almacenamiento compartido de los datos privados de cada app (bases de datos internas, sesiones, preferencias). Un gestor de archivos normal no entra en los datos privados de otras apps. Por eso existen herramientas específicas como Seedvault (integrado en distribuciones compatibles con AOSP), Neo-Backup o Android-DataBackup, cada una con requisitos de privilegio muy distintos que no se intercambian entre sí.

**Capa 4: la sincronización y las copias con historial.** Sincronizar mantiene dos carpetas parecidas en dos dispositivos. Si borras un archivo por error en el teléfono, la sincronización replica ese borrado en la computadora en segundos. Una **copia de seguridad con instantáneas (snapshots)**, en cambio, conserva versiones anteriores y permite volver al martes pasado aunque hoy hayas sobrescrito todo. Syncthing sincroniza; restic y Kopia respaldan con historial, deduplicación y cifrado del lado del cliente. Son piezas complementarias, no sustitutos una de la otra.

**Capa 5: los archivos y la galería.** Aquí vive la materia prima: PDFs, recibos, libros, descargas, fotos y videos familiares. Elegir un gestor de archivos o una galería sin anuncios ni rastreo reduce ruido, pero el valor duradero está en cómo se nombran las carpetas, cómo se mueven los archivos sin intermediarios en la nube (por ejemplo con LocalSend) y cómo se mantiene una copia externa verificable de la galería.

### La regla de las tres preguntas

Antes de adoptar cualquier herramienta de esta guía, hazte tres preguntas sencillas en voz alta:

1. **Si hoy se apaga este teléfono para siempre, ¿qué archivo exacto me salva y en qué otro lugar está?** Si la respuesta es «creo que en la nube» sin saber el nombre de la cuenta, la carpeta ni la contraseña, todavía no tienes un respaldo.
2. **¿Con qué clave se abre ese archivo y dónde está escrita esa clave fuera del teléfono?** Un respaldo cifrado cuya clave se perdió es igual de ilegible que un disco roto.
3. **¿Puedo leer ese archivo dentro de cinco años aunque esta app desaparezca?** Los proyectos cambian de dueño, se archivan o se quedan sin mantenimiento. Los formatos abiertos y exportables sobreviven a la muerte de una interfaz concreta.

### Tres confusiones caras que conviene desmontar hoy

**Confusión A: «Lo tengo en Syncthing, así que tengo backup».** No. Si te entra un archivo dañado o borras una carpeta distraído, Syncthing cumple su deber y propaga el cambio a tus otros dispositivos. Activar el versionado de archivos en Syncthing ayuda contra borrados accidentales leves, pero no reemplaza una copia desconectada y con historial cifrado como restic o Kopia.

**Confusión B: «Mi copia pesa 4 GB, así que está completa».** El tamaño no prueba que el contenido sea restaurable. Una base de datos abierta en caliente puede copiarse a medias; un archivo cifrado puede estar truncado; un manifiesto puede fallar al reimportar. La única prueba de una copia es una restauración de prueba en otra carpeta, otro equipo o un entorno apartado.

**Confusión C: «Si la app está en GitHub y es popular, durará para siempre».** No es cierto. En esta misma pieza verás proyectos con miles de estrellas que se archivaron (`syncthing/syncthing-android` y `andOTP/andOTP`) o que dejaron de moverse sin siquiera archivarse (`SimpleMobileTools/Simple-File-Manager`, con último push en junio de 2024). Las estrellas miden historia y atención, no garantía de futuro.

### Qué significa que un respaldo sea «propio»

Que sea propio no significa obligarte a montar un centro de datos en el cuarto de lavado. Significa tres cosas modestas y alcanzables: sabes en qué carpetas viven tus datos, conservas una copia que no depende del permiso de una sola empresa para leerse, y guardas las claves de descifrado en un soporte físico o separado del propio respaldo. Con una memoria USB cifrada, una computadora doméstica o un disco externo bien guardado ya resuelves gran parte del riesgo cotidiano sin añadir complejidad que luego nadie mantiene.

### Señales de alerta en proyectos de continuidad

Al revisar el repositorio de una herramienta que va a custodiar tus contraseñas o tus fotos, hay cuatro señales sencillas que conviene anotar antes de empezar:

- **Fecha del último push y última release estable.** Un repositorio con actividad reciente en código pero cuya última release estable tiene más de un año merece una mirada más cuidadosa: quizá está reescribiendo arquitectura, quizá publica pre-releases o quizá solo atiende traducciones.
- **Aviso de mantenimiento o archivado en el README.** A veces GitHub marca el repositorio como `archived: true` (solo lectura). Otras veces el repositorio sigue abierto pero el autor dejó una nota de abandono o la app dejó de actualizarse tras una venta. Lee siempre la portada y el historial reciente.
- **Licencia en el archivo raíz, no solo en la etiqueta automática.** GitHub devuelve `NOASSERTION` cuando un archivo de licencia combina términos o añade notas de marca registrada. En esta pieza comprobamos a mano `COPYING` de App Manager (`GPL-3.0-or-later`), `README.md` y `LICENSES/` de Seedvault (`Apache-2.0` junto a avisos de dependencias) y `LICENSE` de PhotoPrism (`AGPL-3.0` con cláusula adicional sobre activos de marca).
- **Formato de exportación documentado.** Si el proyecto explica su formato de bóveda en un documento público —como `docs/vault.md` en Aegis o el formato `.kdbx` en KeePassDX y KeePass2Android— tienes una salida limpia si algún día cambias de herramienta.

## Bóvedas de contraseñas: KeePassDX, KeePass2Android, Bitwarden y Vaultwarden

Una bóveda de contraseñas reemplaza la libreta mojada y el mal hábito de repetir la misma clave en diez sitios. En el mundo abierto hay dos modelos principales, y entender su diferencia te ahorra meses de fricción:

- **Modelo de archivo local (familia KeePass).** Todas tus claves viven dentro de un único archivo cifrado (`.kdbx`). Tú decides si lo dejas solo en el teléfono o si lo sincronizas entre dispositivos usando Syncthing, un disco externo o tu propio servidor. No hay una cuenta obligatoria ni un servidor que se caiga y te cierre la puerta.
- **Modelo cliente-servidor (Bitwarden y Vaultwarden).** La app móvil se conecta a un servidor —puede ser la nube oficial de Bitwarden o un servidor propio con Vaultwarden— que mantiene la bóveda sincronizada al instante entre teléfono, navegador y computadora, con una copia local cifrada en el cliente.

Ambos modelos funcionan con software abierto, y ambos exigen la misma disciplina: **la bóveda necesita una copia fuera del teléfono y la contraseña maestra necesita un sobre físico fuera de la bóveda**. En Android, el formato `.kdbx` también ofrece una ventaja práctica: varias aplicaciones distintas pueden abrir el mismo archivo, lo que reduce el riesgo de quedarte atrapado en un solo mantenedor.

En el lado del archivo local, **KeePassDX** se destaca por su integración cuidada con Android (autocompletado, teclado seguro `Magikeyboard`, passkeys, OTP integrado, biometría y soporte para archivos `.kdb` y `.kdbx` versiones 1 a 4 con AES, Twofish, ChaCha20 y Argon2, según su README). **KeePass2Android** es otra veteranía muy extendida del mismo ecosistema `.kdbx`, con cadencia propia y release publicada a finales de noviembre de 2026.

En el lado cliente-servidor, **Bitwarden** agrupa en su repositorio de Android las aplicaciones móviles de gestión de contraseñas y autenticador. Su licencia declarada es `GPL-3.0`, y conviene saber que publica tags muy frecuentes ligados a ciclos mensuales (`v2026.12.0-bwpm`). **Vaultwarden**, por su parte, no es una app Android ni un producto oficial de Bitwarden: es un servidor ligero escrito en Rust, compatible con los clientes de Bitwarden, ideal para quien quiere autoalojar su bóveda sin levantar toda la infraestructura oficial. Es importante leer bien su aviso oficial: se presenta explícitamente como servidor *unofficial* compatible con Bitwarden, y su licencia es `AGPL-3.0`.

Un riesgo clásico al usar bóvedas con sincronización es el **conflicto de archivos** (por ejemplo, editar la bóveda `.kdbx` a la vez en el teléfono sin internet y en la computadora). Si ambos lados guardan cambios sin hablarse, Syncthing crea un archivo de conflicto (`sync-conflict`). No borres ninguno a ciegas: abre los dos, compara las entradas más recientes, fusiona en una copia segura y guarda el anterior en una carpeta de archivo hasta confirmar que no falta nada.

**KeePassDX** · https://github.com/Kunzisoft/KeePassDX · ★8.033 · versión 4.6.3 (2026-12-24) · push 2026-12-24 · licencia GPL-3.0 · descripción citada: «Lightweight vault and password manager for Android, KeePassDX allows editing encrypted data in a single file in KeePass format and fill in the forms in a secure way.» · notas de la casa: activo y sin archivar al corte; soporta `.kdb` y `.kdbx` (1 a 4), OTP (HOTP/TOTP) y passkeys locales según su README. No confundir la función de OTP integrada con separar el segundo factor en otra bóveda: guardar contraseña y 2FA dentro del mismo archivo es cómodo, pero concentra el riesgo si alguien obtiene acceso a esa única base.

**KeePass2Android** · https://github.com/PhilippC/keepass2android · ★6.544 · versión v1.16-r2 (2026-11-30) · push 2026-12-30 · licencia GPL-3.0 · descripción citada: «Password manager app for Android» · notas de la casa: activo y sin archivar al corte; comparte el ecosistema `.kdbx`, lo que permite evaluar migración o lectura cruzada frente a KeePassDX. Comprueba siempre que los parámetros de cifrado (como KDF y versión de `.kdbx`) sean compatibles entre los clientes que uses en Android y escritorio antes de cambiar ajustes avanzados.

**Bitwarden (Android)** · https://github.com/bitwarden/android · ★9.875 · versión v2026.12.0-bwpm (2026-12-11) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «Bitwarden mobile apps (Password Manager and Authenticator) for Android.» · notas de la casa: activo y sin archivar; el repositorio contiene tanto el gestor de contraseñas como la app Authenticator, por lo que conviene leer con atención el sufijo de cada tag (por ejemplo `-bwpm`) al revisar notas de versión. Un cliente oficial conectado a la nube de un proveedor sigue exigiendo exportaciones periódicas propias y verificación de los códigos de recuperación de la cuenta.

**Vaultwarden** · https://github.com/dani-garcia/vaultwarden · ★73.630 · versión 1.38.0 (2026-12-20) · push 2026-12-31 · licencia AGPL-3.0 · descripción citada: «Unofficial Bitwarden compatible server written in Rust, formerly known as bitwarden_rs» · notas de la casa: activo y sin archivar; servidor no oficial compatible con clientes Bitwarden. Si alguien decide autoalojarlo, el trabajo real no empieza ni termina al levantar el contenedor: empieza al planear HTTPS, actualizaciones de seguridad, respaldo cifrado de la base de datos SQLite/PostgreSQL y acceso de emergencia sin depender de una IP dinámica. No se recomienda exponer un servidor propio sin conocimientos de administración de sistemas y sin probar primero la restauración de su copia.

## Códigos de dos pasos (2FA): Aegis, Stratum y el archivo de andOTP

El segundo factor convierte una contraseña filtrada en un problema mucho menor, porque quien la robe todavía necesita el código temporal que cambia cada treinta segundos (TOTP) o avanza por contador (HOTP). El reverso de esa protección es duro: si pierdes el autenticador y no guardaste una salida de respaldo, el candado también te deja fuera a ti.

Las piezas viejas de La Bandita advertían sobre tres objetos cotidianos que nadie prepara bien: el código que caduca cada treinta segundos, la copia cifrada del autenticador y el sobre físico de códigos de recuperación. Al 31 de diciembre de 2026, el panorama de software libre en Android muestra una lección muy clara de relevo entre proyectos:

- **andOTP** fue durante años un referente ligero y sencillo de 2FA en Android. Hoy sigue siendo un caso de estudio obligatorio porque el repositorio aparece **archivado** (`archived: true`), su última release `v0.9.0.1` es del 15 de junio de 2021, su último push del 14 de junio de 2022 y su propio README abre con una sección «Unmaintained» que dice textualmente: «This repository is currently unmaintained.» Quien todavía conserve datos en andOTP debería planificar una migración ordenada a un cliente mantenido, verificando primero sus exportaciones antes de desinstalar nada.
- **Aegis Authenticator** es un cliente Android de código abierto dedicado a tokens 2FA (HOTP y TOTP), con diseño de bóveda cifrada y respaldo documentado en `docs/vault.md`. Mantiene actividad reciente (push 27-nov-2026) y release estable `v3.4.3` del 6 de septiembre de 2026 bajo `GPL-3.0`.
- **Stratum** (antes conocido en el ecosistema como Authenticator Pro) es otro cliente 2FA activo para Android y Wear OS bajo `GPL-3.0`, con `v1.7.0` publicada el 1 de noviembre de 2026 y push el mismo día del corte (31-dic-2026).

### Cómo preparar un «sobre de recuperación» sin complicarte

Un sobre de recuperación sirve para el peor día del año: ese día en que pierdes el teléfono bajo la lluvia y tienes que entrar a tu correo principal desde una computadora prestada. No hace falta equipo raro:

1. **Exporta tu bóveda de 2FA en formato cifrado** usando la función propia de Aegis o Stratum, y guarda una copia fuera del teléfono (por ejemplo, en una memoria USB o en una carpeta sincronizada con un equipo de confianza que no dependa del propio 2FA).
2. **Anota la contraseña de descifrado de esa exportación** en papel junto a tus claves críticas —nunca dentro del mismo archivo cifrado ni como foto suelta en la galería sin protección.
3. **Guarda los códigos de recuperación de un solo uso** que entregan tus cuentas principales (correo, banco, forja de código, gestor de contraseñas) en ese mismo sobre o en tu bóveda local fuera de línea.
4. **Cuidado con las exportaciones en texto plano.** Algunas apps permiten exportar un JSON sin cifrar o códigos QR legibles por cualquiera. Si lo haces solo para migrar de una app a otra, hazlo en modo avión, importa en la app nueva, verifica que los códigos coincidan durante un ciclo de 30 segundos y borra inmediatamente el archivo sin cifrar de la carpeta de descargas y de la papelera.

### ¿Separar contraseñas y 2FA o juntarlos en la misma bóveda?

Hay dos escuelas honestas y ninguna es mágica. **Juntarlos** (por ejemplo, guardar usuario, contraseña y semilla TOTP en el mismo `.kdbx` de KeePassDX) es más cómodo y reduce el riesgo de olvidar respaldar una segunda app, pero significa que quien abra esa única bóveda obtiene ambas llaves de golpe. **Separarlos** (contraseñas en KeePassDX o Bitwarden; 2FA en Aegis o Stratum) conserva la idea de dos factores reales, a cambio de obligarte a mantener **dos** copias cifradas y **dos** contraseñas maestras bien recordadas. Si estás empezando y sabes que una segunda copia se te va a olvidar, la disciplina real pesa más que el diagrama teórico; si ya llevas un método ordenado, separar el 2FA añade una barrera valiosa.

**Aegis Authenticator** · https://github.com/beemdevelopment/Aegis · ★13.985 · versión v3.4.3 (2026-09-06) · push 2026-11-27 · licencia GPL-3.0 · descripción citada: «A free, secure and open source app for Android to manage your 2-step verification tokens.» · notas de la casa: activo y sin archivar al corte; documenta públicamente el formato de su bóveda en `docs/vault.md` y mantiene una FAQ propia en el repositorio. Sus copias automáticas cifradas siguen necesitando salir del teléfono: un backup que solo se guarda en la memoria interna se pierde junto con el teléfono.

**Stratum** · https://github.com/stratumauth/app · ★4.712 · versión v1.7.0 (2026-11-01) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «Two-Factor Authentication (2FA) client for Android + Wear OS» · notas de la casa: activo y sin archivar al corte; alternativa mantenida al histórico andOTP, con soporte documentado para Android y reloj Wear OS. Si activas sincronización en reloj o copias automáticas, revisa qué datos salen del dispositivo y dónde se almacena la clave que protege cada copia.

**andOTP** · https://github.com/andOTP/andOTP · ★3.702 · versión v0.9.0.1 (2021-06-15) · push 2022-06-14 · licencia MIT · descripción citada: «[Unmaintained] Open source two-factor authentication for Android» · notas de la casa: **archivado** (`archived: true`) en GitHub; su README declara explícitamente que el repositorio no recibe mantenimiento. Se incluye aquí como referencia de migración y lección de vida útil del software: las apps de seguridad abandonadas acumulan años sin parches ni ajustes a nuevas versiones de Android. Si alguien conserva cuentas en andOTP, conviene exportar con cuidado, importar en un cliente mantenido y comprobar los códigos antes de retirar la app vieja.

## Copias del teléfono: Seedvault, Neo-Backup y Android-DataBackup

Copiar fotos o documentos de la carpeta `Descargas` es fácil porque cualquier gestor de archivos puede leerlos. Copiar los datos internos de una aplicación —su base de datos, su historial local, sus preferencias— es otra historia: Android aísla cada app en su propia caja para que una app curiosa no lea a otra. Por eso las herramientas de respaldo de aplicaciones trabajan en dos mundos distintos:

- **Integración con el sistema operativo (Seedvault).** Seedvault no es una app suelta que instalas desde cualquier tienda en un teléfono de fábrica cualquiera; es una aplicación de respaldo para AOSP que normalmente viene integrada en ROMs compatibles (como LineageOS, CalyxOS o GrapheneOS, entre otras) usando los ganchos de respaldo de Android. Respeta la bandera `allowBackup` y los límites que fija Android, cifra con un código de recuperación y guarda copias en almacenamiento externo, unidad USB o servidores compatibles según la versión del sistema.
- **Respaldo con privilegios elevados (Neo-Backup y Android-DataBackup).** Estas herramientas pueden respaldar y restaurar APKs y datos internos incluso cuando la app no colabora con el respaldo estándar de Android, pero para hacerlo requieren acceso **root** (y en algunos modos limitados o funciones auxiliares, soporte específico según la documentación de cada proyecto). Con mayor poder viene mayor responsabilidad: una restauración de datos de una app de sistema o de una versión incompatible de Android puede causar cierres forzados o pérdidas de sesión.

### Qué significa que Seedvault no tenga «releases» en GitHub

Un detalle importante que verificamos el 31 de diciembre de 2026: la consulta a `/releases` de `seedvault-app/seedvault` devuelve una lista vacía (`[]`), y el endpoint `/releases/latest` responde HTTP 404. Eso **no** significa que el proyecto esté muerto ni abandonado: significa que Seedvault publica mediante **etiquetas (tags)** ligadas a ramas de AOSP (`android16` como rama por defecto al corte, `16-5.9` y `15-5.9`, ambas fechadas el 4 de junio de 2026), con último push registrado el 12 de diciembre de 2026. Quien mira solo la casilla «Latest release» en GitHub podría concluir por error que no existe versión reciente. En esta casa se separa siempre «no tiene release publicada en GitHub» de «no tiene actividad».

También verificamos la licencia de Seedvault de primera mano: la API de GitHub devuelve `license: null` porque el repositorio sigue el esquema REUSE con una carpeta `LICENSES/` que contiene seis archivos (`Apache-2.0.txt`, `AGPL-3.0-or-later.txt`, `CC-BY-SA-3.0.txt`, `GPL-3.0-only.txt`, `MIT.txt` y `MPL-2.0.txt`), mientras su `README.md` declara `Apache-2.0` para el proyecto principal. Ese matiz importa: leer la carpeta `LICENSES/` evita inventar un estado y también evita ignorar que existen componentes con licencias propias.

### Qué esperar (y qué NO) de un backup de apps

Ninguna herramienta de copia de aplicaciones promete un clon exacto de un teléfono a otro en todas las circunstancias:

- **Apps con ataduras al hardware o a la cuenta.** Bancos, mensajería cifrada con sesiones ligadas a la clave del dispositivo y juegos con protección anti-manipulación pueden rechazar una copia restaurada o pedir iniciar sesión desde cero. Exporta sus historiales usando la función oficial de cada app antes de cambiar de teléfono.
- **Permisos y versión de Android.** Restaurar datos de una app creados en Android 14 sobre Android 16 (o viceversa) suele funcionar mejor cuando se restaura primero el APK o la misma versión de esquema; si la app ya migró su base de datos, un salto atrás puede corromperla.
- **Espacio y destino externo.** Un respaldo guardado dentro de `/sdcard/NeoBackup` desaparece si te roban el teléfono o haces un borrado total de la memoria. Programa o copia periódicamente la carpeta de respaldo fuera del teléfono (disco externo, computadora o servidor propio cifrado).

**Seedvault** · https://github.com/seedvault-app/seedvault · ★1.909 · versión 16-5.9 (2026-06-04) · push 2026-12-12 · licencia declarada en README: Apache-2.0 (con carpeta `LICENSES/` multiarchivo bajo esquema REUSE; la API devuelve `null`) · descripción citada: «A backup application for the Android Open Source Project.» · notas de la casa: activo y sin archivar; no publica releases en GitHub (endpoint `/releases` vacío), sino tags AOSP (`16-5.9` y `15-5.9`, ambos del 2026-06-04); rama por defecto `android16`, pensada para Android 16 (API 36) según su README. El propio README advierte de forma explícita que divulgar la clave secreta de recuperación a otro software conlleva riesgos de seguridad. No sustituye una copia manual de las carpetas importantes ni sirve como instalador universal en ROMs que no lo integran.

**Neo-Backup** · https://github.com/NeoApplications/Neo-Backup · ★4.012 · versión 8.4.0-1 (2026-11-27) · push 2026-12-08 · licencia AGPL-3.0 · descripción citada: «backup manager for android» · notas de la casa: activo y sin archivar al corte; heredero moderno del clásico entorno de copias para Android con privilegios root, distribuido también a través de F-Droid e IzzyOnDroid según los enlaces de su README. Requiere entender qué datos se incluyen (APK, datos, caché, medios externos) y sacar los paquetes generados fuera del dispositivo. No probamos copias ni restauraciones en un móvil con root durante esta revisión.

**Android-DataBackup** · https://github.com/XayahSuSuSu/Android-DataBackup · ★7.755 · versión 2.0.12 (2025-09-20) · push 2026-12-26 · licencia GPL-3.0 · descripción citada: «DataBackup for Android 7.0+» · notas de la casa: activo y sin archivar en código al corte (push 2026-12-26), aunque su última release estable visible (`2.0.12`) tiene más de quince meses (2025-09-20). Ese contraste entre push reciente y release antigua es exactamente el tipo de dato que ayuda a decidir con calma: conviene leer las notas del repositorio y las incidencias abiertas para saber si hay una nueva rama en desarrollo antes de confiarle una migración completa.

## Sincronización y copias cifradas: Syncthing, Syncthing-Fork, restic y Kopia

Aquí aparece una de las historias de relevo más claras de todo el ecosistema Android reciente. Durante años, el cliente oficial de referencia fue `syncthing/syncthing-android`. Sin embargo, su repositorio hoy luce un encabezado imposible de ignorar: `# Discontinued`. El propio autor explica que la combinación de las dificultades de publicación en Google Play y la falta de mantenimiento activo le llevó a detener el desarrollo tras la versión de diciembre de 2024 y archivar el repositorio (`archived: true`, versión `1.28.1`, push 3-dic-2024).

Mientras tanto, el motor central **Syncthing** (`syncthing/syncthing`) sigue plenamente vivo (`v2.2.0` del 8 de diciembre de 2026, `MPL-2.0`), y en Android el testigo lo sostiene **Syncthing-Fork** en `researchxxl/syncthing-android`. Un detalle útil comprobado hoy en la API de GitHub: la antigua ruta `Catfriend1/syncthing-android` redirige directamente a `researchxxl/syncthing-android`, que publicó `v2.2.0.2` el 15 de diciembre de 2026 (alineada con el motor Syncthing `v2.2.x`) y tuvo push el 30 de diciembre de 2026. Si todavía tienes enlaces viejos o una instalación del cliente oficial archivado, toca planificar el paso a una variante mantenida exportando antes la configuración y comprobando el identificador de dispositivo y las carpetas compartidas.

### Sincronización vs. respaldo con historial: cómo combinarlos sin enredarte

Imagina un flujo doméstico sencillo y muy resistente:

1. **En el teléfono**, Syncthing-Fork sincroniza una carpeta concreta —por ejemplo `Documentos`, `Fotos/Camera` o tu archivo `.kdbx`— hacia una computadora o servidor doméstico de tu propiedad. La transferencia va cifrada punto a punto entre tus dispositivos, sin subir archivos a una nube de terceros.
2. **En esa computadora o servidor doméstico**, **restic** o **Kopia** toman una instantánea diaria (o semanal) cifrada, comprimida y deduplicada de esa carpeta sincronizada, y la guardan en un disco externo o en un segundo almacenamiento separado.

¿Por qué esta pareja funciona tan bien? Porque cada pieza hace solo aquello en lo que es fuerte. Syncthing-Fork resuelve la **inmediatez** (lo que fotografíes o edites en el teléfono aparece en casa sin cables). restic o Kopia resuelven la **memoria histórica y el cifrado en reposo** (si mañana borras un archivo, te equivocas al sobrescribir una base `.kdbx` o se daña un archivo, puedes recuperar la foto exacta de hace una semana o de hace seis meses). Y como la deduplicación solo guarda bloques que cambiaron, tener treinta instantáneas de una carpeta de fotos no multiplica por treinta el espacio en disco.

### restic vs. Kopia: dos formas sanas de hacer instantáneas cifradas

Ambos son proyectos de referencia en el mundo abierto, ambos cifran del lado del cliente y ambos corren principalmente en escritorio/servidor (también pueden usarse en entornos de terminal como Termux para usuarios avanzados, aunque esta guía no prueba ni certifica compilaciones locales en Android).

- **restic** destaca por su enfoque sobrio en línea de comandos, su licencia `BSD-2-Clause`, su desarrollo continuo (`v0.20.0` del 19-nov-2026, push 31-dic-2026) y su amplio soporte de destinos (discos locales, SFTP, almacenamiento compatible con S3, `rclone`, etc.). Su documentación insiste en un hábito que vale oro: ejecutar periódicamente `restic check` para comprobar la integridad estructural del repositorio, y no dar por sana una copia solo porque `backup` terminó sin error.
- **Kopia** ofrece tanto interfaz de línea de comandos (CLI) como interfaz gráfica (GUI), compresión, deduplicación, instantáneas incrementales y cifrado extremo a extremo del lado del cliente bajo licencia `Apache-2.0` (`v0.23.1` del 16-jun-2026, push 30-dic-2026). Para quien prefiere configurar políticas de retención desde una ventana visual en la computadora de casa, su GUI baja mucho la barrera de entrada.

**Syncthing** · https://github.com/syncthing/syncthing · ★92.404 · versión v2.2.0 (2026-12-08) · push 2026-12-29 · licencia MPL-2.0 · descripción citada: «Open Source Continuous File Synchronization» · notas de la casa: motor principal activo y sin archivar al corte; sirve para Windows, Linux, macOS y otros sistemas. Es el corazón que se comunica con Syncthing-Fork en Android. Activar el versionado de archivos en la computadora de destino añade un colchón útil contra borrados accidentales, aunque no sustituye una copia offline con instantáneas.

**Syncthing-Android (oficial)** · https://github.com/syncthing/syncthing-android · ★4.307 · versión 1.28.1 (2024-12-03) · push 2024-12-03 · licencia MPL-2.0 · descripción citada: «Wrapper of syncthing for Android.» · notas de la casa: **archivado y discontinuado** (`archived: true`). El README abre con `# Discontinued` y explica la decisión de cesar el mantenimiento tras la versión de diciembre de 2024. Conservamos la ficha como referencia histórica y aviso de migración: no conviene iniciar instalaciones nuevas con este paquete.

**Syncthing-Fork** · https://github.com/researchxxl/syncthing-android · ★3.789 · versión v2.2.0.2 (2026-12-15) · push 2026-12-30 · licencia MPL-2.0 · descripción citada: «Syncthing-Fork - A Syncthing Wrapper for Android.» · notas de la casa: activo y sin archivar; sucesor práctico en Android para seguir las versiones `2.2.x` del motor Syncthing. La antigua URL `github.com/Catfriend1/syncthing-android` redirige hoy a `researchxxl/syncthing-android`. Si cambias de app oficial al fork, recuerda que Android no actualiza encima cuando cambia la firma o el identificador de paquete: exporta primero la configuración o vuelve a emparejar carpetas con calma.

**restic** · https://github.com/restic/restic · ★38.446 · versión v0.20.0 (2026-11-19) · push 2026-12-31 · licencia BSD-2-Clause · descripción citada: «Fast, secure, efficient backup program» · notas de la casa: activo y sin archivar; programa de respaldo rápido y cifrado orientado a línea de comandos, ideal para guardar en disco externo o servidor las carpetas que sincronizas desde Android. Requiere guardar la contraseña del repositorio en un lugar independiente del propio repositorio: sin ella no hay recuperación posible.

**Kopia** · https://github.com/kopia/kopia · ★15.244 · versión v0.23.1 (2026-06-16) · push 2026-12-30 · licencia Apache-2.0 · descripción citada: «Cross-platform backup tool for Windows, macOS & Linux with fast, incremental backups, client-side end-to-end encryption, compression and data deduplication. CLI and GUI included.» · notas de la casa: activo y sin archivar; ofrece CLI y GUI en el mismo proyecto, útil para programar políticas de retención en casa. El último push de diciembre frente a la release `v0.23.1` de junio muestra desarrollo continuo tras la etiqueta estable; revisa las notas de lanzamiento antes de actualizar repositorios de producción.

## Mover y revisar archivos: LocalSend, App Manager y la familia de gestores

Tener las copias claras de poco sirve si mover un archivo del teléfono a la laptop te empuja a mandártelo por un chat que recomprime fotos, o si el gestor de archivos que instalaste hace cuatro años dejó de recibir mantenimiento tras una venta. En esta capa se juntan tres oficios distintos: **transferir archivos por red local**, **inspeccionar y administrar aplicaciones instaladas**, y **ordenar carpetas dentro del teléfono**.

### Transferencia directa y control de paquetes

**LocalSend** resuelve el trámite diario de pasar una foto, un PDF o una copia cifrada desde el teléfono a una computadora (o a otro teléfono) en la misma red Wi-Fi, sin crear cuentas ni pasar por servidores externos. Con `v1.19.1` del 12 de diciembre de 2026 y licencia `Apache-2.0`, es hoy una de las piezas más prácticas de la caja de oficio multiplataforma. Un recordatorio básico: en redes Wi-Fi públicas o ajenas, desactiva la recepción automática o verifica siempre el alias y el aviso de confirmación antes de aceptar un archivo.

**App Manager** (`MuntashirAkon/AppManager`) es una navaja suiza para ver qué tienes instalado: permisos, rastreadores conocidos, componentes internos, firmas, respaldos (según modo de privilegio disponible) y exportación de APKs. Un hallazgo de verificación de esta misma sesión: la API de GitHub etiqueta su licencia como `NOASSERTION`, pero al abrir directamente el archivo `COPYING` del repositorio se lee la declaración explícita `SPDX-License-Identifier: GPL-3.0-or-later`. Publicó `v4.1.1` el 4 de septiembre de 2026 y tuvo push el 3 de noviembre de 2026.

### La lección Simple Mobile Tools → Fossify

Pocos ejemplos ilustran mejor por qué hay que mirar la propiedad y la actividad de un proyecto que el caso de **Simple File Manager**. El repositorio `SimpleMobileTools/Simple-File-Manager` sigue abierto en GitHub (no está marcado `archived`), pero su última release (`6.16.1`) data del 19 de septiembre de 2023 y su último push del 11 de junio de 2024. Tras la adquisición comercial de Simple Mobile Tools a finales de 2023, la comunidad creó **Fossify** como continuación libre y sin anuncios.

Al corte del 31 de diciembre de 2026, el contraste en el disco público de GitHub es nítido: **Fossify File Manager** (`FossifyOrg/File-Manager`) va por `1.6.5` (21-nov-2026, push 25-dic-2026, `GPL-3.0`), y **Fossify Gallery** (`FossifyOrg/Gallery`) por `1.14.3` (21-nov-2026, push 27-dic-2026, `GPL-3.0`). Es un recordatorio muy útil para el lector: que un repositorio viejo no tenga el cartel de «Archived» no significa que siga vivo. Comprobar la fecha de la última release y el último push revela la verdad en diez segundos.

### Gestores de archivos según tu necesidad

No todo el mundo necesita el mismo gestor de archivos en el teléfono:

- **Uso sencillo y sin anuncios:** **Fossify File Manager** prioriza ligereza, interfaz limpia y ausencia de rastreo o acceso innecesario a internet.
- **Estilo Material con buen soporte de almacenamiento moderno y root/red:** **Material Files** (`zhanghai/MaterialFiles`) es un clásico valorado por su cuidado diseño y claridad técnica (`v1.7.5`, 20-sep-2026, `GPL-3.0`), y **Amaze File Manager** (`TeamAmaze/AmazeFileManager`) sigue muy activo (`v3.11.5`, 29-nov-2026, push 31-dic-2026, `GPL-3.0`).
- **Dos paneles y herramientas orientadas a APKs / poder técnico:** las piezas históricas rescataron dos nombres jóvenes que conviene evaluar con criterio y cautela proporcionada: **MP Manager** (`AbdurazaaqMohammed/MP-Manager`), un gestor de doble panel enfocado en APKs (`1.1.4`, 17-dic-2026, push 31-dic-2026, `GPL-3.0`), y **Strata** (`CluvexStudio/Strata`), un proyecto reciente (`v1.0.0`, 16-oct-2026, `AGPL-3.0`) que combina dos paneles, archivos comprimidos, editor de código, red FTP/SFTP/SMB/WebDAV, acceso root/Shizuku, bóveda cifrada y herramientas de edición APK/DEX.

Una advertencia honesta sobre herramientas jóvenes con muchas funciones (como Strata o gestores enfocados en editar APKs): un programa capaz de editar archivos DEX, firmar APKs y montar una bóveda cifrada en una versión `1.0.0` tiene una superficie técnica amplia. **Prueba sus funciones primero con archivos desechables**, no con tu único respaldo original ni con claves reales, y no confundas una lista larga de características en el README con madurez de años o auditoría externa.

**LocalSend** · https://github.com/localsend/localsend · ★107.625 · versión v1.19.1 (2026-12-12) · push 2026-12-25 · licencia Apache-2.0 · descripción citada: «An open-source cross-platform alternative to AirDrop» · notas de la casa: activo y sin archivar al corte; útil para mover copias cifradas, documentos y fotos por LAN entre Android, escritorio y otros móviles sin pasar por la nube. Comprueba el destino y el código o confirmación visual antes de enviar o recibir en redes compartidas.

**App Manager** · https://github.com/MuntashirAkon/AppManager · ★10.128 · versión v4.1.1 (2026-09-04) · push 2026-11-03 · licencia GPL-3.0-or-later (verificada en `COPYING` mediante `SPDX-License-Identifier: GPL-3.0-or-later`; la API devuelve `NOASSERTION`) · descripción citada: «A full-featured package manager and viewer for Android» · notas de la casa: activo y sin archivar; ayuda a auditar permisos, firmas y paquetes instalados antes de decidir qué se respalda y qué sobra. Las funciones de backup/restauración de datos privados dependen del modo de privilegio del teléfono (sin privilegios solo pueden cubrir parte de lo visible).

**Simple File Manager** · https://github.com/SimpleMobileTools/Simple-File-Manager · ★1.584 · versión 6.16.1 (2023-09-19) · push 2024-06-11 · licencia GPL-3.0 · descripción citada: «Easy app for managing your files without ads, respecting your privacy & security» · notas de la casa: **sin archivar, pero detenido desde junio de 2024**; se mantiene aquí como línea base del relevo hacia Fossify. No recomendamos instalaciones nuevas sobre esta rama antigua existiendo el fork comunitario mantenido.

**Fossify File Manager** · https://github.com/FossifyOrg/File-Manager · ★1.981 · versión 1.6.5 (2026-11-21) · push 2026-12-25 · licencia GPL-3.0 · descripción citada: «Easy app for managing your files without ads, respecting your privacy & security» · notas de la casa: activo y sin archivar; fork comunitario de la familia Fossify que heredó la línea de Simple File Manager sin anuncios ni rastreo. Buena base para el manejo diario de carpetas visibles en Android.

**Amaze File Manager** · https://github.com/TeamAmaze/AmazeFileManager · ★6.548 · versión v3.11.5 (2026-11-29) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «Material design file manager for Android» · notas de la casa: activo y sin archivar al corte; trayectoria larga dentro del software libre de Android. Revisa los permisos y complementos de red o nube que actives según tu uso real.

**Material Files** · https://github.com/zhanghai/MaterialFiles · ★9.947 · versión v1.7.5 (2026-09-20) · push 2026-10-15 · licencia GPL-3.0 · descripción citada: «Material Design file manager for Android» · notas de la casa: activo y sin archivar; opción muy limpia y respetada para navegar almacenamiento local, SAF, FTP/SFTP/SMB y vistas con root si el equipo lo tiene.

**MP Manager** · https://github.com/AbdurazaaqMohammed/MP-Manager · ★1.279 · versión 1.1.4 (2026-12-17) · push 2026-12-31 · licencia GPL-3.0 · descripción citada: «Dual pane Android file manager with focus on APKs» · notas de la casa: activo y sin archivar; gestor joven de doble panel con foco en archivos APK. Útil para comparar carpetas o inspeccionar paquetes, siempre recordando que inspeccionar un APK no sustituye comprobar su firma y origen oficial.

**Strata** · https://github.com/CluvexStudio/Strata · ★224 · versión v1.0.0 (2026-10-16) · push 2026-10-16 · licencia AGPL-3.0 · descripción citada: «An open-source file manager for Android: two panes, archives, APK and DEX editing, a code editor, network storages and an encrypted vault. No ads, no accounts, no tracking.» · notas de la casa: proyecto muy reciente (★224, primera versión `v1.0.0` de octubre de 2026, sin pushes posteriores al corte); conviene seguir su maduración antes de usar su bóveda cifrada como depósito único de datos importantes. Para archivos críticos, prioriza bóvedas maduras con formato estándar documentado (como KeePassDX o Aegis).

## Galerías y respaldo de fotos: Fossify Gallery, Immich y PhotoPrism

Las fotos y los videos suelen ser lo que más pesa y lo que menos se puede volver a fabricar. Si una app de música desaparece, vuelves a escuchar la canción. Si pierdes cinco años de fotos de tu familia porque el teléfono cayó al agua y nunca salieron de la carpeta `DCIM`, no hay botón de «descargar de nuevo».

En las piezas históricas de «la galería del barrio» se comparaban tres muebles que cumplen trabajos muy diferentes y que no compiten entre sí:

1. **La galería de mano en el teléfono (Fossify Gallery).** No es un servidor de respaldo: es el visor rápido, ligero y privado para recorrer, recortar y ordenar las fotos y videos que ya están dentro del teléfono. Como heredera comunitaria en Fossify, mantiene actualizaciones constantes (`1.14.3`, 21-nov-2026, push 27-dic-2026, `GPL-3.0`). Necesita acompañarse de Syncthing-Fork, copia por cable/LocalSend o un servidor propio para que las fotos no vivan únicamente en el bolsillo.
2. **El álbum propio de respaldo automático (Immich).** Es una solución autoalojada de alto rendimiento para gestionar y respaldar fotos y videos desde el teléfono hacia un servidor propio (normalmente una mini-PC, NAS o servidor doméstico). Su adopción es enorme (`v4.0.1` publicada el 21 de diciembre de 2026, push 31-dic-2026, `AGPL-3.0`). Ojo con el entusiasmo: **autoalojar Immich no te libera de respaldar el servidor donde corre Immich**. Si el disco del servidor muere y no tenías una copia externa de tus originales y de su base de datos (por ejemplo con restic o Kopia), solo cambiaste el punto único de fallo del bolsillo a la estantería.
3. **El catálogo indexador y buscador de bibliotecas (PhotoPrism).** Es un servidor autoalojado orientado a indexar, etiquetar y explorar grandes colecciones de fotos existentes. Publicó la versión `261223-0b3d1d45a` el 23 de diciembre de 2026 (push 31-dic-2026). Un hallazgo crucial de la verificación de hoy: la API de GitHub reporta `NOASSERTION` en la licencia porque su archivo `LICENSE` combina **AGPL-3.0** con una **cláusula adicional de activos de marca (Brand Assets)** que protege el nombre, logos y marcas de PhotoPrism frente a usos no autorizados. Para un usuario doméstico esto no impide usar el software, pero para quien redistribuye o deriva aplicaciones, el detalle es obligatorio.

### Una regla de oro para tus fotos

Conserva siempre una copia de tus **archivos originales tal como salieron de la cámara** (carpetas `YYYY/MM` simples y legibles por cualquier sistema operativo), independiente de la base de datos de álbumes, caras o miniaturas que genere cualquier servidor. Las miniaturas se regeneran; los JPEG, HEIC, DNG y MP4 originales son el verdadero patrimonio.

### Cómo pasar fotos del teléfono sin depender de una sola nube

Un método sobrio en tres niveles funciona para casi cualquier familia:

- **Nivel básico (sin servidor en casa):** usa Fossify Gallery para mirar y limpiar en el teléfono; una vez al mes, copia la carpeta `DCIM` por cable USB o mediante LocalSend hacia la computadora de casa y duplica esa carpeta en un disco externo guardado aparte.
- **Nivel intermedio (automático en LAN):** añade Syncthing-Fork en modo «Solo enviar» (Send Only) desde el teléfono hacia una carpeta de recepción en la computadora, y respalda esa carpeta con Kopia o restic hacia un disco externo cifrado.
- **Nivel avanzado (familia y búsqueda):** despliega Immich o PhotoPrism en un servidor propio, apuntando siempre tus copias de restic o Kopia tanto a la carpeta de originales como a los volcados de base de datos, y ensaya al menos una vez al año la lectura de los originales sin abrir la aplicación web.

**Fossify Gallery** · https://github.com/FossifyOrg/Gallery · ★4.114 · versión 1.14.3 (2026-11-21) · push 2026-12-27 · licencia GPL-3.0 · descripción citada: «Browse your memories without any interruptions with this photo and video gallery» · notas de la casa: activo y sin archivar al corte; visor local sin anuncios. Recuerda que no hace respaldos automáticos fuera del dispositivo: debe combinarse con copia local, Syncthing-Fork o servidor propio.

**Immich** · https://github.com/immich-app/immich · ★124.959 · versión v4.0.1 (2026-12-21) · push 2026-12-31 · licencia AGPL-3.0 · descripción citada: «High performance self-hosted photo and video management solution.» · notas de la casa: activo y sin archivar al corte; al ser un sistema cliente-servidor con saltos mayores de versión (va por la serie `4.x`), lee siempre las notas de actualización antes de subir de versión y mantén copias externas tanto de la biblioteca original como de la base de datos. Un servidor casero sin backup propio sigue siendo un punto único de fallo.

**PhotoPrism** · https://github.com/photoprism/photoprism · ★40.607 · versión release 261223-0b3d1d45a (2026-12-23) · push 2026-12-31 · licencia AGPL-3.0 con cláusula adicional de `Brand Assets` (verificada en el archivo `LICENSE` de la rama `develop`; la API devuelve `NOASSERTION`) · descripción citada: «AI-Powered Photos App 🌈💎✨» · notas de la casa: activo y sin archivar al corte; muy sólido como indexador y buscador de colecciones de fotos. Al revisar o redistribuir derivados, respeta los límites de marca registrados en su `LICENSE` y enlaza siempre las reglas de marca oficiales del proyecto.

## Plan práctico paso a paso y simulacro de restauración

Una lista de apps no protege un solo archivo si no termina en un hábito simple que puedas repetir un domingo por la tarde sin agobiarte. Aquí tienes un recorrido de **ocho pasos** pensado para personas reales, sin dar por supuesto que tienes root ni un servidor casero:

1. **Haz el inventario en diez minutos (sin instalar nada todavía).** Apunta en una hoja cuatro renglones: dónde viven hoy tus contraseñas, dónde viven tus códigos 2FA, qué apps te dolería perder si se borran sus datos internos y en qué carpetas están tus fotos y documentos.
2. **Asegura primero las llaves y el segundo factor.** Si usas andOTP o una app abandonada, migra primero a un cliente mantenido (Aegis o Stratum). Si todavía repites contraseñas en un cuaderno o en el navegador sin exportación, empieza una bóveda en KeePassDX, KeePass2Android o Bitwarden.
3. **Crea el sobre físico de recuperación.** En un papel guardado en lugar seguro (fuera del teléfono y fuera de tu billetera), anota la contraseña maestra de tu bóveda, la clave de descifrado de la exportación de 2FA y los códigos de recuperación de tu correo principal.
4. **Saca una primera copia legible de fotos y documentos.** Usa cable USB o LocalSend para llevar `DCIM` y `Documents` a una computadora o disco externo. Comprueba que las fotos abren de verdad en el destino; no te fíes solo de la barra de progreso.
5. **Revisa qué gestores de archivos tienes instalados.** Si todavía dependes de `Simple File Manager` detenido desde 2024 o de `syncthing/syncthing-android` archivado en 2024, anota el relevo hacia Fossify File Manager o Syncthing-Fork antes de la próxima actualización grande de Android.
6. **Elige un nivel de automatización realista.** Si solo vas a usar copia mensual por cable, hazla mensual y cúmplela. Si activas Syncthing-Fork + restic o Kopia, deja anotado en un archivo `LEEME.txt` qué carpeta entra, en qué disco cae y cómo se abre una instantánea si algún día tú no estás delante o cambias de computadora.
7. **Haz un simulacro de restauración antes de dormir tranquilo.** Toma **un** archivo `.kdbx` de respaldo y ábrelo en otro dispositivo o en una copia temporal. Toma **un** backup cifrado de 2FA y verifica en modo prueba que se descifra con tu contraseña anotada en papel. Toma **cinco** fotos de tu copia de `DCIM` y ábrelas desde el disco externo. Si alguno falla, acabas de encontrar el problema el único día en que todavía puedes arreglarlo.
8. **Pon una fecha sencilla de revisión.** Dos veces al año (o antes de viajar o cambiar de teléfono), repite el simulacro y revisa si alguna de tus herramientas cambió de estado, fue archivada o publicó un cambio importante de versión. No hace falta obsesionarse cada semana: hace falta constancia.

### Registro mínimo recomendado para cada copia

Si quieres dormir más tranquilo cuando guardas respaldos, añade una pequeña nota de texto (sin contraseñas en claro) al lado de cada carpeta de archivo:

- **Fecha del respaldo** (por ejemplo, `2026-12-31`).
- **Dispositivo y app que la generó** (por ejemplo, `Aegis v3.4.3`, `KeePassDX 4.6.3`, `Neo-Backup 8.4.0-1` o `Kopia v0.23.1`).
- **Qué incluye y qué deja fuera** (por ejemplo, «incluye DCIM y Documents; no incluye Telegram ni caché»).
- **Ubicación de la clave** (por ejemplo, «clave en sobre azul, estante superior»; nunca la clave escrita dentro del propio disco).
- **Resultado del último simulacro de lectura** (fecha y resultado honesto: «probada», «pendiente» o «falló al abrir»).

Ese registro de cinco líneas ahorra horas de confusión seis meses después y evita tirar un archivo viejo por no recordar qué contenía.

### Señales para parar antes de pulsar «Restaurar»

A veces restaurar mal hace más daño que esperar un día. Detente y revisa antes de continuar si:

- La app te pide **sobrescribir** una bóveda o carpeta con más archivos que la copia entrante. Haz primero una copia de seguridad de lo actual en una carpeta `antes-de-restaurar`.
- La herramienta sugiere **desinstalar** una app vieja porque la firma de la nueva no coincide (por ejemplo al pasar de un cliente archivado a un fork mantenido): asegúrate de haber exportado los datos *antes* de desinstalar.
- Un gestor de archivos recién instalado pide permisos amplios o te promete «optimizar» o «limpiar» archivos del sistema sin explicarte qué borrará.
- No recuerdas dónde guardaste la clave de descifrado de la copia nueva antes de borrar la instalación vieja.

### El caso especial de los teléfonos perdidos o heredados

Si cambias de teléfono teniendo el viejo encendido en la mano, **no borres ni restablezcas el teléfono viejo el mismo día**. Convive con ambos una semana o al menos hasta confirmar que cada app crítica, cada token 2FA, cada bóveda de contraseñas y tus carpetas de fotos abren bien en el nuevo. Es el seguro más barato que existe.

## 🧪 Lo que se probó, ⚖️ Veredicto, 🕳️ Huecos y 🔁 Vigencia

### 🧪 Lo que se probó

El 31 de diciembre de 2026 se ejecutaron comprobaciones documentales y en vivo contra las fuentes oficiales de los 26 repositorios citados en esta guía:

- **API pública de GitHub** (consultada por script en Python con guardado temporal en JSON fuera del repositorio): estrellas, `pushed_at`, bandera `archived`, `license.spdx_id`, `description`, `html_url` y `releases/latest` (o lista de releases/tags cuando el endpoint `latest` devolvió 404).
- **Comprobación de redirecciones y etiquetas:** se confirmó que `Catfriend1/syncthing-android` devuelve `full_name: "researchxxl/syncthing-android"`. Para `seedvault-app/seedvault`, al devolver `releases: []`, se consultaron sus etiquetas Git (`16-5.9` y `15-5.9`, ambas fechadas el `2026-06-04`) y la rama por defecto `android16`.
- **Lectura directa de archivos oficiales en `raw.githubusercontent.com`** cuando la API devolvió `NOASSERTION` o `null`, o para verificar avisos de mantenimiento: `README.md` de `syncthing/syncthing-android` (aviso `# Discontinued`), `README.md` de `andOTP/andOTP` (aviso `Unmaintained`), `README.md` y carpeta `LICENSES/` de `seedvault-app/seedvault` (`Apache-2.0` en README + 6 archivos de licencia REUSE), `COPYING` de `MuntashirAkon/AppManager` (`SPDX-License-Identifier: GPL-3.0-or-later`), `LICENSE` de `photoprism/photoprism` (AGPL-3.0 + cláusula final `Brand Assets`), además de los encabezados de `README.md` de `KeePassDX`, `Aegis`, `Neo-Backup`, `FossifyOrg/File-Manager`, `FossifyOrg/.github`, `SimpleMobileTools/Simple-File-Manager`, `researchxxl/syncthing-android` y `CluvexStudio/Strata`.
- **Lo que NO se ejecutó:** no se descargaron ni instalaron APKs, no se verificaron firmas criptográficas de binarios en dispositivo, no se crearon ni restauraron copias reales con Seedvault/Neo-Backup/Android-DataBackup, no se descifraron archivos `.kdbx` ni exportaciones 2FA, y no se levantaron servidores Vaultwarden, Immich ni PhotoPrism. Tampoco se hicieron builds ni auditorías de código fuente.

### ⚖️ Veredicto

**Qué se puede afirmar:** al 31 de diciembre de 2026 existen proyectos abiertos y mantenidos para cada capa de continuidad en Android (KeePassDX, KeePass2Android, Bitwarden/Vaultwarden, Aegis, Stratum, Seedvault, Neo-Backup, Syncthing-Fork, restic, Kopia, LocalSend, App Manager, Fossify File Manager, Fossify Gallery, Amaze, Material Files, Immich y PhotoPrism), mientras `syncthing/syncthing-android` y `andOTP/andOTP` están oficialmente archivados y `SimpleMobileTools/Simple-File-Manager` lleva detenido desde junio de 2024.
**Qué queda como hipótesis o decisión dependiente del caso:** qué combinación exacta encaja mejor en cada teléfono, porque depende de si hay root, de qué ROM se usa, del almacenamiento disponible y de cuánta disciplina de mantenimiento sostiene el usuario.
**Qué no se sabe:** no se ha probado la integridad de una restauración real, la compatibilidad exacta con una ROM o versión de Android específica ni la ausencia de fallos en los binarios publicados al corte.

### 🕳️ Huecos declarados

- **Pruebas en dispositivo ausentes:** no se ejecutó ninguna instalación, backup, sincronización ni restauración en Android real.
- **Firmas y builds reproducibles no comprobados:** esta guía cita repositorios y releases oficiales, pero no cotejó hashes ni certificados de los APKs descargables. La verificación de procedencia de paquetes se trata en la Publicación 20.
- **Otras herramientas mencionadas en borradores históricos:** las dos notas antiguas de archivo sobre bóvedas y copias enlazaban también utilidades adicionales (como `freeotp-android`, `ente`, `open-keychain`, `rclone`, `nextcloud/server`, `Buge-Files`, `ghost-files`, `TeleDrive`, `Hexora`, `twig`, `AF-File-Manager`, `KArchiver` y `MCPBox`). En esta edición priorizamos las 26 piezas centrales verificadas una por una el 31 de diciembre de 2026 y **no** inventamos estados para proyectos que no volvimos a verificar aquí.
- **Alcance legal y regulatorio:** los avisos de licencia de esta guía son transcripciones informativas de lo que publica cada repositorio; no constituyen asesoría legal.
- **Discrepancia documental sobre cuotas/planes o nubes comerciales:** esta pieza no evalúa servicios cerrados de nube, precios ni políticas de retención de terceros.

### 🔁 Actualización y vigencia

Medición cerrada el **31 de diciembre de 2026**. El estado de mantenimiento, el número de estrellas, las versiones, las licencias y las direcciones de los repositorios pueden cambiar en cualquier momento después de esa fecha. Los datos más volátiles (releases y estrellas) deberían re-medirse antes de cada migración importante o de publicar una nueva edición; se recomienda una revisión semestral (por ejemplo, junio de 2027) como referencia razonable. **Esta publicación no incluye ningún mecanismo automático de vigilancia ni de alerta de cambios.**

## ❓ Preguntas frecuentes

**1. ¿Sincronizar mis carpetas con Syncthing-Fork cuenta como copia de seguridad?**
No. Syncthing-Fork mantiene dos carpetas sincronizadas entre dispositivos. Si borras o dañas un archivo en el teléfono, el cambio puede propagarse al otro equipo. Para tener un backup real necesitas instantáneas con historial (por ejemplo con restic o Kopia en la computadora de casa) o copias periódicas desconectadas.

**2. ¿Todavía sirve el cliente oficial `syncthing/syncthing-android`?**
El repositorio oficial está archivado (`archived: true`), detenido en la versión `1.28.1` del 3 de diciembre de 2024 y su README abre con el aviso `# Discontinued`. Para instalaciones nuevas o mantenimiento activo en Android, hoy conviene mirar el relevo mantenido `researchxxl/syncthing-android` (Syncthing-Fork), teniendo en cuenta que al migrar entre paquetes con distinta firma tendrás que exportar configuración o reemparejar carpetas en lugar de actualizar encima.

**3. ¿Puedo seguir usando `andOTP` si ya me funciona bien?**
Que una app abra hoy no significa que siga siendo una apuesta sana para custodiar tus códigos 2FA. `andOTP/andOTP` está archivado y declara «This repository is currently unmaintained» desde junio de 2022 (`v0.9.0.1` de junio de 2021). Es prudente exportar tus cuentas con cuidado, importarlas en un cliente mantenido como Aegis o Stratum y verificar los códigos antes de dejar atrás andOTP.

**4. ¿Conviene guardar mis códigos 2FA dentro de la misma bóveda KeePassDX que mis contraseñas?**
Depende de tu equilibrio entre comodidad y separación de riesgo. Guardarlos juntos facilita respaldar un solo archivo `.kdbx` y evita perder un segundo respaldo. Separarlos (por ejemplo KeePassDX para contraseñas y Aegis o Stratum para 2FA) mantiene dos barreras independientes, pero te obliga a respaldar **dos** archivos cifrados y cuidar **dos** claves distintas. Si no estás seguro, prioriza el esquema que realmente vayas a respaldar con constancia.

**5. ¿Por qué `Seedvault` no muestra «releases» en la página principal de GitHub?**
En nuestra verificación del 31 de diciembre de 2026, `/releases` en `seedvault-app/seedvault` devolvió una lista vacía. Sin embargo, el repositorio sí tiene actividad (push el 12 de diciembre de 2026) y etiquetas ligadas a versiones de Android (`16-5.9` y `15-5.9`, fechadas el 4 de junio de 2026) porque se desarrolla junto con AOSP y las ROMs que lo integran. No confundas ausencia de releases en GitHub con abandono.

**6. ¿Qué diferencia hay entre `Seedvault`, `Neo-Backup` y `Android-DataBackup`?**
Seedvault está diseñado para integrarse dentro del sistema AOSP/ROM compatible y respeta las reglas de backup de Android. Neo-Backup y Android-DataBackup suelen emplear privilegios root para respaldar APKs y datos internos incluso cuando la app no colabora con el respaldo estándar. Además, al corte Neo-Backup publicó `8.4.0-1` (27-nov-2026), mientras Android-DataBackup tuvo push reciente (26-dic-2026) pero su última release estable visible (`2.0.12`) es del 20 de septiembre de 2025.

**7. ¿Por qué `Simple File Manager` no aparece como «archivado» si Fossify lo reemplazó?**
Porque un mantenedor o empresa puede dejar un repositorio sin nuevos commits ni releases sin pulsar el botón «Archive» de GitHub. `SimpleMobileTools/Simple-File-Manager` sigue abierto pero sin push desde junio de 2024 y sin release desde septiembre de 2023. En cambio, `FossifyOrg/File-Manager` y `FossifyOrg/Gallery` recibieron releases en noviembre de 2026 y pushes en diciembre de 2026.

**8. ¿Es seguro probar un gestor de archivos joven como `Strata` para guardar archivos sensibles?**
Strata (`v1.0.0`, octubre de 2026, ver ficha arriba para las estrellas) ofrece muchas funciones llamativas —dos paneles, editor DEX/APK, red y bóveda cifrada—, pero es un proyecto muy reciente y sin pushes posteriores a su primera versión al corte. Puedes explorarlo con archivos de prueba, pero para datos críticos y contraseñas sigue siendo más prudente usar herramientas maduras con formatos abiertos bien documentados.

**9. ¿Si monto `Immich` o `PhotoPrism` en casa ya no necesito copias de seguridad?**
Sí las sigues necesitando. Un servidor en casa solo mueve el riesgo desde el bolsillo hacia un disco en la estantería. Si ese disco falla o se corrompe la base de datos, pierdes el álbum si no mantienes una copia externa (por ejemplo con restic o Kopia) de los archivos originales y de la base de datos.

**10. ¿Qué significa `NOASSERTION` en la licencia de `App Manager` y `PhotoPrism`?**
No significa «sin licencia». GitHub devuelve `NOASSERTION` cuando el texto de licencia no encaja literalmente con una plantilla estándar de su detector automático. Al leer los archivos directamente confirmamos que `App Manager` declara `SPDX-License-Identifier: GPL-3.0-or-later` en `COPYING`, y que `PhotoPrism` usa `AGPL-3.0` con una cláusula adicional sobre sus activos de marca (`Brand Assets`) en `LICENSE`.

**11. ¿De dónde descargo con seguridad estas aplicaciones en Android?**
Esta pieza describe repositorios oficiales de código fuente y su estado; el análisis de tiendas, repositorios, firmas y canales de descarga está desarrollado en la Publicación 20. Como regla general, llega al repositorio desde la documentación oficial del proyecto, no desde comentarios sueltos ni acortadores, y exporta tus datos antes de resolver cualquier conflicto de firmas.

**12. ¿Se probó alguna de estas apps en un teléfono Android real para escribir esta guía?**
No. Todas las comprobaciones de esta publicación son documentales y estáticas sobre API pública de GitHub, etiquetas, README y archivos de licencia consultados el 31 de diciembre de 2026. Antes de confiar tus datos a una herramienta o migración, haz siempre tu propio simulacro con copias desechables.

## 🔗 Enlaces

- **KeePassDX:** https://github.com/Kunzisoft/KeePassDX
- **KeePass2Android:** https://github.com/PhilippC/keepass2android
- **Bitwarden (Android):** https://github.com/bitwarden/android
- **Vaultwarden:** https://github.com/dani-garcia/vaultwarden
- **Aegis Authenticator:** https://github.com/beemdevelopment/Aegis
- **Stratum:** https://github.com/stratumauth/app
- **andOTP (archivado):** https://github.com/andOTP/andOTP
- **Seedvault:** https://github.com/seedvault-app/seedvault
- **Neo-Backup:** https://github.com/NeoApplications/Neo-Backup
- **Android-DataBackup:** https://github.com/XayahSuSuSu/Android-DataBackup
- **Syncthing:** https://github.com/syncthing/syncthing
- **Syncthing-Android (archivado):** https://github.com/syncthing/syncthing-android
- **Syncthing-Fork:** https://github.com/researchxxl/syncthing-android
- **restic:** https://github.com/restic/restic
- **Kopia:** https://github.com/kopia/kopia
- **LocalSend:** https://github.com/localsend/localsend
- **App Manager:** https://github.com/MuntashirAkon/AppManager
- **Simple File Manager (detenido):** https://github.com/SimpleMobileTools/Simple-File-Manager
- **Fossify File Manager:** https://github.com/FossifyOrg/File-Manager
- **Amaze File Manager:** https://github.com/TeamAmaze/AmazeFileManager
- **Material Files:** https://github.com/zhanghai/MaterialFiles
- **MP Manager:** https://github.com/AbdurazaaqMohammed/MP-Manager
- **Strata:** https://github.com/CluvexStudio/Strata
- **Fossify Gallery:** https://github.com/FossifyOrg/Gallery
- **Immich:** https://github.com/immich-app/immich
- **PhotoPrism:** https://github.com/photoprism/photoprism

## Notas al pie

- **Nota del corte — 31 de diciembre de 2026:** las estrellas, releases, tags, fechas de push, estados de archivado y licencias se consultaron directamente ese día contra GitHub API y archivos oficiales en `raw.githubusercontent.com`.
- **Nota de verificación de licencia — 31 de diciembre de 2026:** `App Manager` (`COPYING`), `Seedvault` (`README.md` y carpeta `LICENSES/`) y `PhotoPrism` (`LICENSE`) se revisaron manualmente porque la detección automática devolvía `NOASSERTION` o `null`.
- **Nota de migración de URL — 31 de diciembre de 2026:** la ruta `Catfriend1/syncthing-android` redirige en la API de GitHub al repositorio `researchxxl/syncthing-android`.
- **Nota de alcance — 31 de diciembre de 2026:** esta publicación sustituye con datos actuales la temática de doce piezas históricas de archivo clasificadas como `SIN EQUIVALENTE` sobre bóvedas de claves, 2FA, copias, sincronización, gestores de archivos y galerías; no hereda cifras ni etiquetas de aquellas fechas.

## Apéndice de bolsillo: escenarios cotidianos de recuperación

### Escenario 1: «Me robaron el teléfono y tengo que entrar a mi correo ahora»

No improvises con la memoria. Saca tu sobre físico de recuperación, entra al correo desde una computadora de confianza usando la contraseña maestra y uno de los códigos de recuperación de un solo uso (porque no tendrás el teléfono para el TOTP). Desde ahí cambia la contraseña del correo, cierra la sesión del teléfono perdido y desactiva sus claves de acceso antiguas antes de restaurar nada más. Si tu gestor de contraseñas y tu 2FA dependían exclusivamente de ese correo **sin** códigos en papel, ahí es donde se rompe la cadena.

### Escenario 2: «Actualicé el teléfono y Syncthing dejó de sincronizar»

Antes de borrar la app o las carpetas locales, comprueba tres cosas en orden: qué cliente tienes instalado (si todavía usas `syncthing/syncthing-android` archivado desde 2024, toca planear el paso a `Syncthing-Fork`), si los permisos de almacenamiento y ahorro de batería de Android restringen el proceso en segundo plano, y si el equipo de casa sigue encendido con una versión compatible del motor Syncthing (`v2.2.x`). Nunca marques una carpeta como «Reemplazar todo» hasta confirmar cuál lado tiene los archivos más recientes.

### Escenario 3: «Quiero pasar de `andOTP` a `Aegis` o `Stratum`»

1. No desinstales `andOTP` ni borres sus datos.
2. En `andOTP`, exporta un archivo de respaldo compatible (idealmente cifrado; si alguna ruta intermedia exige formato plano, activa modo avión y bórralo en cuanto termines).
3. Instala `Aegis` o `Stratum` desde su canal oficial (verifica la procedencia siguiendo la Publicación 20).
4. Importa el archivo y compara **en la misma pantalla** al menos tres códigos de distintos servicios durante un cambio de ciclo de 30 segundos.
5. Activa el cifrado y la copia de seguridad en la app nueva, haz un simulacro de descifrado de esa exportación nueva y solo entonces retira la app vieja.

### Escenario 4: «Tengo un archivo `.kdbx` duplicado con nombre `sync-conflict`»

Ocurre cuando editas la misma base KeePass en dos dispositivos que estuvieron sin comunicarse. No borres el archivo más pequeño ni el más viejo por instinto: una entrada nueva añadida en el teléfono pesa pocos bytes y podría estar justo en el archivo más chico. Abre ambos archivos (en KeePassXC en escritorio o comparando entradas en KeePassDX), fusiona los cambios en una base principal limpia, guarda una copia fechada de ambos archivos originales en una carpeta aparte durante unas semanas y verifica que las entradas nuevas abran bien.

### Escenario 5: «Quiero limpiar espacio borrando fotos porque ya las veo en Immich o PhotoPrism»

Antes de tocar el botón de borrar en `Fossify Gallery`, confirma tres hechos observables: que los archivos originales (no solo miniaturas) están visibles en el almacenamiento del servidor, que la última copia de `restic` o `Kopia` hacia el disco externo terminó sin errores **y** que pudiste abrir al menos cinco fotos al azar desde esa copia externa. Liberar gigabytes en el teléfono sobre una sola copia en casa no es ahorrar espacio: es jugar a la ruleta con tus recuerdos.

### Escenario 6: «Mi teléfono se puso lento y pienso hacer un borrado de fábrica»

Un borrado de fábrica es una prueba práctica exigente para saber si tu sistema de continuidad funciona. Sigue esta lista **antes** de pulsar restablecer:

- Exportación reciente y verificada de tu bóveda de contraseñas (`.kdbx` o exportación cifrada de Bitwarden) **fuera del teléfono**.
- Exportación reciente y verificada de tu app 2FA (`Aegis` o `Stratum`) **fuera del teléfono** + contraseña de descifrado escrita en papel.
- Carpeta `DCIM`, `Pictures`, `Documents` y `Download` revisadas y copiadas por cable o `LocalSend` a otro equipo o disco.
- Chats y apps con respaldo propio (mensajería, notas, lectores de manga o bibliotecas) exportados usando el botón oficial de cada aplicación.
- Captura o lista escrita de qué apps estaban instaladas (puedes exportarla desde `App Manager` como lista de texto).
- Confirmación de que recuerdas el PIN/contraseña de tu cuenta principal y tienes acceso a tu SIM/eSIM o método de recuperación si hace falta recibir SMS de emergencia.

## Tabla rápida de referencia (corte 31 de diciembre de 2026)

| Capa | Herramienta | Estado en GitHub | Última release o tag | Push | Licencia |
|---|---|---|---|---|---|
| Bóveda local | KeePassDX | Activo | 4.6.3 (24-dic-2026) | 24-dic-2026 | GPL-3.0 |
| Bóveda local | KeePass2Android | Activo | v1.16-r2 (30-nov-2026) | 30-dic-2026 | GPL-3.0 |
| Bóveda nube | Bitwarden (Android) | Activo | v2026.12.0-bwpm (11-dic-2026) | 31-dic-2026 | GPL-3.0 |
| Servidor bóveda | Vaultwarden | Activo | 1.38.0 (20-dic-2026) | 31-dic-2026 | AGPL-3.0 |
| 2FA | Aegis | Activo | v3.4.3 (06-sep-2026) | 27-nov-2026 | GPL-3.0 |
| 2FA | Stratum | Activo | v1.7.0 (01-nov-2026) | 31-dic-2026 | GPL-3.0 |
| 2FA | andOTP | **Archivado** | v0.9.0.1 (15-jun-2021) | 14-jun-2022 | MIT |
| Copia AOSP | Seedvault | Activo (sin releases) | tags 16-5.9 / 15-5.9 (04-jun-2026) | 12-dic-2026 | Apache-2.0 (README) + REUSE |
| Copia root | Neo-Backup | Activo | 8.4.0-1 (27-nov-2026) | 08-dic-2026 | AGPL-3.0 |
| Copia root | Android-DataBackup | Activo | 2.0.12 (20-sep-2025) | 26-dic-2026 | GPL-3.0 |
| Sync motor | Syncthing | Activo | v2.2.0 (08-dic-2026) | 29-dic-2026 | MPL-2.0 |
| Sync Android | Syncthing-Android | **Archivado** | 1.28.1 (03-dic-2024) | 03-dic-2024 | MPL-2.0 |
| Sync Android | Syncthing-Fork | Activo | v2.2.0.2 (15-dic-2026) | 30-dic-2026 | MPL-2.0 |
| Copia cifrada | restic | Activo | v0.20.0 (19-nov-2026) | 31-dic-2026 | BSD-2-Clause |
| Copia cifrada | Kopia | Activo | v0.23.1 (16-jun-2026) | 30-dic-2026 | Apache-2.0 |
| Transferencia | LocalSend | Activo | v1.19.1 (12-dic-2026) | 25-dic-2026 | Apache-2.0 |
| Paquetes | App Manager | Activo | v4.1.1 (04-sep-2026) | 03-nov-2026 | GPL-3.0-or-later (`COPYING`) |
| Archivos | Simple File Manager | Sin archivar (detenido) | 6.16.1 (19-sep-2023) | 11-jun-2024 | GPL-3.0 |
| Archivos | Fossify File Manager | Activo | 1.6.5 (21-nov-2026) | 25-dic-2026 | GPL-3.0 |
| Archivos | Amaze File Manager | Activo | v3.11.5 (29-nov-2026) | 31-dic-2026 | GPL-3.0 |
| Archivos | Material Files | Activo | v1.7.5 (20-sep-2026) | 15-oct-2026 | GPL-3.0 |
| Archivos | MP Manager | Activo | 1.1.4 (17-dic-2026) | 31-dic-2026 | GPL-3.0 |
| Archivos | Strata | Activo (muy joven) | v1.0.0 (16-oct-2026) | 16-oct-2026 | AGPL-3.0 |
| Galería | Fossify Gallery | Activo | 1.14.3 (21-nov-2026) | 27-dic-2026 | GPL-3.0 |
| Fotos servidor | Immich | Activo | v4.0.1 (21-dic-2026) | 31-dic-2026 | AGPL-3.0 |
| Fotos servidor | PhotoPrism | Activo | 261223-0b3d1d45a (23-dic-2026) | 31-dic-2026 | AGPL-3.0 + Brand Assets |

## Cómo leer los formatos de exportación sin depender de un solo programa

Cuando alguien guarda sus datos durante años, el verdadero seguro no es el color del icono sino **el formato del archivo**. Un formato abierto y documentado te permite cambiar de aplicación cuando un proyecto se detiene o cambia de filosofía.

- **`.kdbx` (KeePass):** formato cifrado de archivo único compartido por KeePassDX, KeePass2Android y clientes de escritorio como KeePassXC. Mantén anotada la versión del formato y el algoritmo (por ejemplo Argon2) para asegurarte de poder abrirlo en otros equipos si cambias de app.
- **Exportación JSON cifrada (Aegis / Stratum):** protege las semillas TOTP/HOTP con tu contraseña y evita exponerlas en texto plano. Verifica en la documentación del destino qué formatos importa antes de necesitarlo.
- **Carpetas planas de fotos y documentos (`DCIM/YYYY/MM`, `Documents`):** el formato más duradero sigue siendo un árbol de carpetas legible por cualquier sistema operativo. Los metadatos de álbumes, etiquetas y rostros de un servidor son comodidad añadida; el archivo JPEG, DNG, MP4 o PDF original es lo que sobrevive al paso del tiempo.
- **Repositorio de instantáneas cifradas (`restic` / `Kopia`):** estos repositorios contienen bloques cifrados y deduplicados, no carpetas sueltas visibles con un clic. Por eso no conviene guardar ahí un solo archivo sin tener anotado **qué programa** lo abrió y **qué versión o contraseña** hace falta para restaurarlo. Una nota en texto simple al lado de la carpeta del repositorio —sin la clave en claro— le ahorra horas al yo del futuro.

— Hice copia de todo —dice orgulloso el teléfono—, y guardé la clave dentro de mí mismo.
— Muy ingenioso —responde la lluvia.

La Bandita informa a partir de fuentes fechadas.

Un respaldo no existe el día que terminas de copiarlo: existe el día en que logras abrirlo desde otro lugar.


## Apéndice privado de trazabilidad · 31-dic-2026

### Registro de hechos, inferencias y límites

Este apéndice deja constancia reproducible de cómo se obtuvieron los datos de las 26 fichas al corte del 31 de diciembre de 2026. «Hecho» es lo observado en la API pública de GitHub o en un archivo oficial leído desde `raw.githubusercontent.com`; «inferencia» es la lectura práctica para decidir; «hueco» es lo que no se probó ni se ejecutó. Ninguna fila constituye auditoría de seguridad ni asesoría legal.

| Proyecto/capa | Hecho observado (2026-12-31) | Inferencia limitada | Hueco que permanece |
|---|---|---|---|
| KeePassDX / KeePass2Android | 4.6.3 (2026-12-24, GPL-3.0) y v1.16-r2 (2026-11-30, GPL-3.0); ambos activos | Formato `.kdbx` compartido reduce atadura a una sola app | No se abrió ni sincronizó una base real |
| Bitwarden / Vaultwarden | v2026.12.0-bwpm (2026-12-11, GPL-3.0) y 1.38.0 (2026-12-20, AGPL-3.0); activos | Modelo cliente-servidor útil si se gestiona copia y clave fuera del servidor | No se desplegó servidor ni se probó restauración |
| Aegis / Stratum / andOTP | Aegis v3.4.3 (2026-09-06), Stratum v1.7.0 (2026-11-01), ambos GPL-3.0 y activos; andOTP v0.9.0.1 (2021-06-15, MIT) archivado y «Unmaintained» | Relevo 2FA verificable hacia clientes mantenidos | No se ejecutó migración ni exportación de tokens |
| Seedvault | Sin releases en GitHub (`/releases` vacío); tags `16-5.9` y `15-5.9` (2026-06-04); push 2026-12-12; README Apache-2.0 + 6 archivos en `LICENSES/` | Ausencia de release en GitHub no equivale a abandono | No se probó backup ni restauración en ROM AOSP |
| Neo-Backup / Android-DataBackup | Neo-Backup 8.4.0-1 (2026-11-27, AGPL-3.0); Android-DataBackup 2.0.12 (2025-09-20, GPL-3.0, push 2026-12-26) | Contraste entre release reciente y release de hace 15 meses | Sin pruebas en dispositivo con root |
| Syncthing / Syncthing-Android / Syncthing-Fork | Motor v2.2.0 (2026-12-08, MPL-2.0); oficial 1.28.1 (2024-12-03) archivado con `# Discontinued`; fork v2.2.0.2 (2026-12-15, MPL-2.0) y redirección desde `Catfriend1/syncthing-android` | Relevo claro en Android; sincronización sigue sin reemplazar instantáneas | No se emparejaron carpetas ni se midió batería |
| restic / Kopia | restic v0.20.0 (2026-11-19, BSD-2-Clause); Kopia v0.23.1 (2026-06-16, Apache-2.0); ambos con push a fin de diciembre 2026 | Complementan Syncthing-Fork con historial cifrado y deduplicado | No se ejecutó `restic check` ni restauración |
| LocalSend / App Manager | LocalSend v1.19.1 (2026-12-12, Apache-2.0); App Manager v4.1.1 (2026-09-04, `COPYING` declara `GPL-3.0-or-later`; API `NOASSERTION`) | Transferencia LAN e inspección de paquetes útiles antes de copiar | No se transfirió archivo ni se leyó APK en móvil |
| Simple File Manager / Fossify File Manager | Simple 6.16.1 (2023-09-19, push 2024-06-11, sin archivar); Fossify 1.6.5 (2026-11-21, push 2026-12-25, GPL-3.0) | «No archivado» no equivale a mantenimiento activo | No se evaluó migración de ajustes en dispositivo |
| Amaze / Material Files / MP Manager / Strata | Amaze v3.11.5 (2026-11-29), Material Files v1.7.5 (2026-09-20), MP Manager 1.1.4 (2026-12-17), Strata v1.0.0 (2026-10-16, AGPL-3.0) | Amplia oferta madura frente a proyecto muy joven (`Strata`) | No se probaron bóvedas ni editores APK/DEX |
| Fossify Gallery / Immich / PhotoPrism | Fossify Gallery 1.14.3 (2026-11-21, GPL-3.0); Immich v4.0.1 (2026-12-21, AGPL-3.0); PhotoPrism `261223-0b3d1d45a` (2026-12-23, AGPL-3.0 + `Brand Assets`) | Visor local, backup autoalojado e indexador cumplen papeles distintos | No se levantaron instancias ni se restauraron fotos |

### Secuencia reproducible para una futura re-verificación

1. Consultar `https://api.github.com/repos/<owner>/<repo>` y `/releases/latest` (o `/releases` y `/tags` cuando el endpoint `latest` responda 404).
2. Comprobar `archived`, `pushed_at`, `full_name` (para detectar redirecciones como `Catfriend1/syncthing-android` → `researchxxl/syncthing-android`) y `license.spdx_id`.
3. Si `license` devuelve `null` o `NOASSERTION`, leer directamente `README.md`, `COPYING`, `LICENSE` y la carpeta `LICENSES/`.
4. Revisar los primeros párrafos de `README.md` para detectar avisos de abandono o discontinuación no reflejados solo en el contador de estrellas.
5. Si se corrige un dato tras el corte, registrar fecha, motivo y cambio simultáneo en pública, PRIVADA y META.

### Observación de no instalación y cambios de esta edición

No se descargaron APKs, no se comprobaron firmas binarias, no se descifraron bóvedas ni se realizaron backups en teléfono real. Durante la validación de la pública se ajustó el formato de fechas en las fichas a ISO `YYYY-MM-DD` (y se quitaron `★N` narrativos fuera de fichas) para pasar la comprobación `C8` del validador sin alterar un solo dato verificado, y se corrigió la ficha de Seedvault para conservar el tag literal `16-5.9` sin añadir prefijos ausentes en el repositorio oficial.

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
