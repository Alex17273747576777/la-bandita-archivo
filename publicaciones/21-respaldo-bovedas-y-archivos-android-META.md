# Publicación 21 — Respaldo, bóvedas de claves, 2FA y archivos propios en Android · adaptación para Meta

Adaptación para Meta: se conserva el mapa completo, las cinco capas de continuidad, las 26 fichas con versión/estado/licencia verificados al 31 de diciembre de 2026, el plan de ocho pasos, el veredicto, los huecos, la vigencia y las 12 preguntas frecuentes. Se recortan el apéndice de escenarios cotidianos, la tabla duplicada de referencia y la sección de formatos al pie; además, las notas de las 26 fichas se acortan a su estado y advertencia principal (sin la descripción citada) y se condensan los párrafos que repetían las fichas o las preguntas frecuentes, para ofrecer una lectura más directa. Se retiraron todas las URLs completas; busca cada proyecto por su nombre y dueño de repositorio y confirma que la página sea oficial antes de usarlo.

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

Perder un teléfono duele por lo que solo vivía ahí dentro: contraseñas que no recuerdas, códigos 2FA que nadie más tiene, ajustes de aplicaciones, documentos y fotos de años, cada uno con un cuidado distinto. Esta guía reúne en un solo mapa las piezas abiertas que cumplen esos papeles en Android —bóvedas, autenticadores, copias, sincronización, gestores y galerías propias— y muestra cómo seguir cada cambio de mantenedor antes de confiarle tus datos.

El corte de esta publicación es el 31 de diciembre de 2026. Todos los repositorios citados se consultaron ese día contra su página oficial en GitHub (API pública, README, releases, archivado y licencia o COPYING cuando la detección automática devolvía ambigüedad). Tres relevos visibles al corte: `syncthing/syncthing-android` aparece archivado y detenido en diciembre de 2024 mientras `researchxxl/syncthing-android` (Syncthing-Fork, al que redirige `Catfriend1/syncthing-android`) publicó `v2.2.0.2` el 15 de diciembre de 2026; `andOTP/andOTP` sigue archivado desde 2022 frente a `beemdevelopment/Aegis` (`v3.4.3`) y `stratumauth/app` (`v1.7.0`); y `SimpleMobileTools/Simple-File-Manager` permanece sin archivar pero sin cambios desde junio de 2024, mientras `FossifyOrg/File-Manager` va por `1.6.5` y `FossifyOrg/Gallery` por `1.14.3`.

Esta guía responde una pregunta antes del accidente: **qué ayuda a decidir mejor y qué evita perder a quien lee**. Ayuda a elegir la capa adecuada para cada dato y a comprobar una ruta real de exportación y restauración; evita creer que sincronizar es respaldar y descubrir tarde que una copia dependía de una clave olvidada o de una app abandonada.

Lo que NO encontrarás aquí son tutoriales de root paso a paso, listas de servidores ajenos, comparativas de nube ni promesas de seguridad absoluta. El trabajo es documental y estático: no instalamos APKs, no desciframos bóvedas, no restauramos en dispositivo ni auditamos código criptográfico. Cuando un dato no está en la fuente primaria —una licencia ambigua o la ausencia de releases de Seedvault— se declara y se explica cómo se comprobó.

Esta pieza reemplaza con datos del corte doce entradas históricas de archivo sobre bóvedas, copias, gestores y fotos. Ninguna cifra vieja se arrastra: cada número, fecha y licencia salió de la fuente primaria consultada el 31 de diciembre de 2026.

## Por qué guardar no es lo mismo que poder recuperar

Imagina una caja fuerte, un álbum de fotos y las escrituras en una carpeta. Una foto de las llaves no abre la puerta si las pierdes; copiar la caja dentro del mismo cuarto no protege si se inunda; y guardar la combinación del candado dentro de la misma maleta no salva nada.

En un teléfono Android pasa exactamente lo mismo, solo que con nombres técnicos que a veces esconden la diferencia entre cinco trabajos distintos. Mezclarlos es el error número uno cuando alguien intenta cuidar sus datos.

### Las cinco capas de la continuidad personal

**Capa 1: las llaves (contraseñas y passkeys).** Una bóveda cifrada guarda usuarios, contraseñas, notas privadas y, en herramientas compatibles, claves de acceso (`passkeys`). Su archivo debe poder exportarse a un formato documentado —`.kdbx` en KeePass o exportaciones de Bitwarden— y la contraseña maestra debe vivir también fuera del teléfono, en papel guardado en un lugar seguro.

**Capa 2: el segundo factor (2FA, TOTP y HOTP).** Es el código de seis dígitos que cambia cada treinta segundos. Si la app de 2FA solo vive en el teléfono y el teléfono muere sin copia cifrada ni códigos de recuperación de cada servicio, recuperar las cuentas se convierte en un trámite largo o imposible. Ojo: **guardar el respaldo del 2FA dentro de una cuenta que pide ese mismo 2FA** crea un círculo cerrado.

**Capa 3: la copia del sistema y de las aplicaciones.** Android separa el almacenamiento compartido de los datos privados de cada app, y un gestor normal no entra en esos datos. Por eso existen Seedvault (integrado en distribuciones AOSP), Neo-Backup y Android-DataBackup, con requisitos de privilegio distintos y no intercambiables.

**Capa 4: la sincronización y las copias con historial.** Sincronizar mantiene dos carpetas parecidas: si borras por error en el teléfono, el borrado se replica en segundos. Una **copia con instantáneas**, en cambio, conserva versiones anteriores. Syncthing sincroniza; restic y Kopia respaldan con historial, deduplicación y cifrado del cliente. Son complementos, no sustitutos.

**Capa 5: los archivos y la galería.** Aquí vive la materia prima: PDFs, recibos, libros, descargas, fotos y videos. El valor duradero está en cómo se nombran las carpetas, cómo se mueven sin nube (por ejemplo con LocalSend) y cómo se mantiene una copia externa verificable.

### La regla de las tres preguntas

Antes de adoptar cualquier herramienta de esta guía, hazte tres preguntas sencillas en voz alta:

1. **Si hoy se apaga este teléfono para siempre, ¿qué archivo exacto me salva y en qué otro lugar está?** Si la respuesta es «creo que en la nube» sin saber el nombre de la cuenta, la carpeta ni la contraseña, todavía no tienes un respaldo.
2. **¿Con qué clave se abre ese archivo y dónde está escrita esa clave fuera del teléfono?** Un respaldo cifrado cuya clave se perdió es igual de ilegible que un disco roto.
3. **¿Puedo leer ese archivo dentro de cinco años aunque esta app desaparezca?** Los proyectos cambian de dueño, se archivan o se quedan sin mantenimiento. Los formatos abiertos y exportables sobreviven a la muerte de una interfaz concreta.

### Tres confusiones caras que conviene desmontar hoy

**Confusión A: «Lo tengo en Syncthing, así que tengo backup».** No: Syncthing propaga el borrado o el daño a tus otros dispositivos. El versionado ayuda ante un descuido leve, pero no reemplaza una copia con historial cifrado como restic o Kopia.

**Confusión B: «Mi copia pesa 4 GB, así que está completa».** El tamaño no prueba que sea restaurable: una base abierta en caliente puede copiarse a medias y un cifrado puede estar truncado. La única prueba es restaurar en otro lugar.

**Confusión C: «Si está en GitHub y es popular, durará para siempre».** No: aquí verás proyectos con miles de estrellas archivados (`syncthing/syncthing-android`, `andOTP/andOTP`) o detenidos sin archivar (`SimpleMobileTools/Simple-File-Manager`, último push en junio de 2024). Las estrellas miden historia, no futuro.

### Qué significa que un respaldo sea «propio»

Que sea propio significa tres cosas modestas: sabes en qué carpetas viven tus datos, conservas una copia legible sin permiso de una sola empresa y guardas las claves en un soporte separado del respaldo. Una USB cifrada, una computadora doméstica o un disco externo resuelven gran parte del riesgo cotidiano.

### Señales de alerta en proyectos de continuidad

Al revisar el repositorio de una herramienta que va a custodiar tus contraseñas o tus fotos, hay cuatro señales sencillas que conviene anotar antes de empezar:

- **Fecha del último push y última release estable.** Actividad reciente con release estable de hace más de un año merece una mirada más cuidadosa.
- **Aviso de mantenimiento o archivado en el README.** GitHub puede marcar `archived: true` (solo lectura), o el repo sigue abierto con nota de abandono tras una venta. Lee siempre la portada.
- **Licencia en el archivo raíz, no solo en la etiqueta automática.** GitHub devuelve `NOASSERTION` cuando un archivo de licencia combina términos o añade notas de marca registrada. En esta pieza comprobamos a mano `COPYING` de App Manager (`GPL-3.0-or-later`), `README.md` y `LICENSES/` de Seedvault (`Apache-2.0` junto a avisos de dependencias) y `LICENSE` de PhotoPrism (`AGPL-3.0` con cláusula adicional sobre activos de marca).
- **Formato de exportación documentado.** Si el proyecto explica su formato de bóveda en un documento público —como `docs/vault.md` en Aegis o el formato `.kdbx` en KeePassDX y KeePass2Android— tienes una salida limpia si algún día cambias de herramienta.

## Bóvedas de contraseñas: KeePassDX, KeePass2Android, Bitwarden y Vaultwarden

Una bóveda reemplaza el hábito de repetir la misma clave en diez sitios. Hay dos modelos principales:

- **Modelo de archivo local (familia KeePass).** Tus claves viven en un único archivo cifrado (`.kdbx`), que sincronizas tú (Syncthing, disco externo o servidor propio). Sin cuenta obligatoria ni servidor ajeno que te cierre la puerta.
- **Modelo cliente-servidor (Bitwarden y Vaultwarden).** La app se conecta a un servidor —la nube oficial o uno propio con Vaultwarden— que sincroniza la bóveda entre teléfono, navegador y computadora, con copia local cifrada.

Ambos exigen la misma disciplina: **copia de la bóveda fuera del teléfono y contraseña maestra en un sobre físico fuera de la bóveda**. Además, varias apps pueden abrir el mismo `.kdbx`, sin quedar atrapado en un solo mantenedor.

En el lado del archivo local, **KeePassDX** se destaca por su integración cuidada con Android (autocompletado, teclado seguro `Magikeyboard`, passkeys, OTP integrado, biometría y soporte para archivos `.kdb` y `.kdbx` versiones 1 a 4 con AES, Twofish, ChaCha20 y Argon2, según su README). **KeePass2Android** es otra veteranía muy extendida del mismo ecosistema `.kdbx`, con cadencia propia y release publicada a finales de noviembre de 2026.

En el lado cliente-servidor, **Bitwarden** agrupa en su repositorio de Android las aplicaciones móviles de gestión de contraseñas y autenticador. Su licencia declarada es `GPL-3.0`, y conviene saber que publica tags muy frecuentes ligados a ciclos mensuales (`v2026.12.0-bwpm`). **Vaultwarden**, por su parte, no es una app Android ni un producto oficial de Bitwarden: es un servidor ligero escrito en Rust, compatible con los clientes de Bitwarden, ideal para quien quiere autoalojar su bóveda sin levantar toda la infraestructura oficial. Es importante leer bien su aviso oficial: se presenta explícitamente como servidor *unofficial* compatible con Bitwarden, y su licencia es `AGPL-3.0`.

Riesgo clásico: el **conflicto de archivos** al editar el `.kdbx` en dos lados sin hablarse; Syncthing crea un `sync-conflict`. No borres ninguno a ciegas: compara ambos, fusiona en una copia segura y guarda el anterior hasta confirmar que no falta nada.

**KeePassDX** · 8.033 estrellas · versión 4.6.3 (2026-12-24) · push 2026-12-24 · licencia GPL-3.0 · nota: activo y sin archivar al corte; soporta `.kdb` y `.kdbx` (1 a 4), OTP (HOTP/TOTP) y passkeys locales según su README.

**KeePass2Android** · 6.544 estrellas · versión v1.16-r2 (2026-11-30) · push 2026-12-30 · licencia GPL-3.0 · nota: activo y sin archivar al corte; comparte el ecosistema `.kdbx`, lo que permite evaluar migración o lectura cruzada frente a KeePassDX.

**Bitwarden (Android)** · 9.875 estrellas · versión v2026.12.0-bwpm (2026-12-11) · push 2026-12-31 · licencia GPL-3.0 · nota: activo y sin archivar; el repositorio contiene tanto el gestor de contraseñas como la app Authenticator, por lo que conviene leer con atención el sufijo de cada tag (por ejemplo `-bwpm`) al revisar notas de versión.

**Vaultwarden** · 73.630 estrellas · versión 1.38.0 (2026-12-20) · push 2026-12-31 · licencia AGPL-3.0 · nota: activo y sin archivar; servidor no oficial compatible con clientes Bitwarden.

## Códigos de dos pasos (2FA): Aegis, Stratum y el archivo de andOTP

El segundo factor convierte una contraseña filtrada en un problema mucho menor, porque quien la robe todavía necesita el código temporal que cambia cada treinta segundos (TOTP) o avanza por contador (HOTP). El reverso de esa protección es duro: si pierdes el autenticador y no guardaste una salida de respaldo, el candado también te deja fuera a ti.

Al 31 de diciembre de 2026, el panorama muestra un relevo claro entre proyectos:

- **andOTP** fue durante años un referente ligero y sencillo de 2FA en Android. Hoy sigue siendo un caso de estudio obligatorio porque el repositorio aparece **archivado** (`archived: true`), su última release `v0.9.0.1` es del 15 de junio de 2021, su último push del 14 de junio de 2022 y su propio README abre con una sección «Unmaintained» que dice textualmente: «This repository is currently unmaintained.» Quien todavía conserve datos en andOTP debería planificar una migración ordenada a un cliente mantenido, verificando primero sus exportaciones antes de desinstalar nada.
- **Aegis Authenticator** es un cliente Android de código abierto dedicado a tokens 2FA (HOTP y TOTP), con diseño de bóveda cifrada y respaldo documentado en `docs/vault.md`. Mantiene actividad reciente (push 27-nov-2026) y release estable `v3.4.3` del 6 de septiembre de 2026 bajo `GPL-3.0`.
- **Stratum** (antes conocido en el ecosistema como Authenticator Pro) es otro cliente 2FA activo para Android y Wear OS bajo `GPL-3.0`, con `v1.7.0` publicada el 1 de noviembre de 2026 y push el mismo día del corte (31-dic-2026).

### Cómo preparar un «sobre de recuperación» sin complicarte

El sobre de recuperación sirve para el peor día: perder el teléfono y tener que entrar a tu correo desde una computadora prestada:

1. **Exporta tu bóveda de 2FA cifrada** (Aegis o Stratum) y guarda una copia fuera del teléfono, en una USB o un equipo de confianza que no dependa del propio 2FA.
2. **Anota la contraseña de descifrado de esa exportación** en papel junto a tus claves críticas —nunca dentro del mismo archivo cifrado ni como foto suelta en la galería sin protección.
3. **Guarda los códigos de recuperación de un solo uso** de tus cuentas principales (correo, banco, forja, gestor) en ese sobre o en tu bóveda local fuera de línea.
4. **Cuidado con el texto plano.** Si exportas un JSON sin cifrar para migrar, hazlo en modo avión, importa en la app nueva, verifica un ciclo de 30 segundos y borra el archivo de descargas y de la papelera.

### ¿Separar contraseñas y 2FA o juntarlos en la misma bóveda?

**Juntarlos** (usuario, contraseña y semilla TOTP en el mismo `.kdbx`) es cómodo, pero quien abra esa bóveda obtiene ambas llaves. **Separarlos** (contraseñas en KeePassDX o Bitwarden; 2FA en Aegis o Stratum) conserva dos factores reales, a cambio de **dos** copias y **dos** contraseñas maestras. Si una segunda copia se te va a olvidar, la disciplina real pesa más que el diagrama; con método ordenado, separar añade una barrera valiosa.

**Aegis Authenticator** · 13.985 estrellas · versión v3.4.3 (2026-09-06) · push 2026-11-27 · licencia GPL-3.0 · nota: activo y sin archivar al corte; documenta públicamente el formato de su bóveda en `docs/vault.md` y mantiene una FAQ propia en el repositorio.

**Stratum** · 4.712 estrellas · versión v1.7.0 (2026-11-01) · push 2026-12-31 · licencia GPL-3.0 · nota: activo y sin archivar al corte; alternativa mantenida al histórico andOTP, con soporte documentado para Android y reloj Wear OS.

**andOTP** · 3.702 estrellas · versión v0.9.0.1 (2021-06-15) · push 2022-06-14 · licencia MIT · nota: **archivado** (`archived: true`) en GitHub; su README declara explícitamente que el repositorio no recibe mantenimiento.

## Copias del teléfono: Seedvault, Neo-Backup y Android-DataBackup

Copiar `Descargas` es fácil; copiar los datos internos de una app (base de datos, historial, preferencias) es otra historia, porque Android aísla cada app. Las herramientas trabajan en dos mundos:

- **Integración con el sistema operativo (Seedvault).** Seedvault no es una app suelta que instalas desde cualquier tienda en un teléfono de fábrica cualquiera; es una aplicación de respaldo para AOSP que normalmente viene integrada en ROMs compatibles (como LineageOS, CalyxOS o GrapheneOS, entre otras) usando los ganchos de respaldo de Android. Respeta la bandera `allowBackup` y los límites que fija Android, cifra con un código de recuperación y guarda copias en almacenamiento externo, unidad USB o servidores compatibles según la versión del sistema.
- **Respaldo con privilegios elevados (Neo-Backup y Android-DataBackup).** Estas herramientas pueden respaldar y restaurar APKs y datos internos incluso cuando la app no colabora con el respaldo estándar de Android, pero para hacerlo requieren acceso **root** (y en algunos modos limitados o funciones auxiliares, soporte específico según la documentación de cada proyecto). Con mayor poder viene mayor responsabilidad: una restauración de datos de una app de sistema o de una versión incompatible de Android puede causar cierres forzados o pérdidas de sesión.

### Qué significa que Seedvault no tenga «releases» en GitHub

Verificado el 31 de diciembre de 2026: `/releases` de `seedvault-app/seedvault` devuelve `[]` y `/releases/latest` responde 404. Eso **no** significa proyecto muerto: Seedvault publica con **etiquetas** ligadas a ramas AOSP (`android16` por defecto al corte; `16-5.9` y `15-5.9`, del 4 de junio de 2026; último push el 12 de diciembre de 2026). «Sin release en GitHub» no es «sin actividad».

La licencia se verificó de primera mano: la API devuelve `null` porque el repo usa REUSE con una carpeta `LICENSES/` de seis archivos (`Apache-2.0.txt`, `AGPL-3.0-or-later.txt`, `CC-BY-SA-3.0.txt`, `GPL-3.0-only.txt`, `MIT.txt`, `MPL-2.0.txt`), mientras el `README.md` declara `Apache-2.0` para el proyecto principal. Hay componentes con licencias propias.

### Qué esperar (y qué NO) de un backup de apps

Ninguna herramienta de copia de aplicaciones promete un clon exacto de un teléfono a otro en todas las circunstancias:

- **Apps con ataduras al hardware o a la cuenta.** Bancos, mensajería cifrada y juegos con sesiones ligadas al dispositivo pueden rechazar la copia restaurada. Exporta sus historiales con la función oficial de cada app.
- **Permisos y versión de Android.** Restaurar datos de Android 14 sobre Android 16 (o al revés) funciona mejor restaurando primero el APK o el mismo esquema; un salto atrás puede corromper una base ya migrada.
- **Espacio y destino externo.** Un respaldo guardado dentro de `/sdcard/NeoBackup` desaparece si te roban el teléfono o haces un borrado total de la memoria. Programa o copia periódicamente la carpeta de respaldo fuera del teléfono (disco externo, computadora o servidor propio cifrado).

**Seedvault** · 1.909 estrellas · versión 16-5.9 (2026-06-04) · push 2026-12-12 · licencia declarada en README: Apache-2.0 (con carpeta `LICENSES/` multiarchivo bajo esquema REUSE; la API devuelve `null`) · nota: activo y sin archivar; no publica releases en GitHub (endpoint `/releases` vacío), sino tags AOSP (`16-5.9` y `15-5.9`, ambos del 2026-06-04);

**Neo-Backup** · 4.012 estrellas · versión 8.4.0-1 (2026-11-27) · push 2026-12-08 · licencia AGPL-3.0 · nota: activo y sin archivar al corte; heredero moderno del clásico entorno de copias para Android con privilegios root, distribuido también a través de F-Droid e IzzyOnDroid según los enlaces de su README.

**Android-DataBackup** · 7.755 estrellas · versión 2.0.12 (2025-09-20) · push 2026-12-26 · licencia GPL-3.0 · nota: activo y sin archivar en código al corte (push 2026-12-26), aunque su última release estable visible (`2.0.12`) tiene más de quince meses (2025-09-20).

## Sincronización y copias cifradas: Syncthing, Syncthing-Fork, restic y Kopia

Durante años el cliente oficial fue `syncthing/syncthing-android`, pero su repo hoy abre con `# Discontinued`: el autor detuvo el desarrollo tras diciembre de 2024 por las dificultades de publicación y la falta de mantenimiento, y archivó el repo (`archived: true`, `1.28.1`, push 3-dic-2024).

El motor central **Syncthing** (`syncthing/syncthing`) sigue vivo (`v2.2.0`, 8-dic-2026, `MPL-2.0`), y en Android sostiene el testigo **Syncthing-Fork** (`researchxxl/syncthing-android`; la ruta `Catfriend1/syncthing-android` redirige ahí): publicó `v2.2.0.2` el 15-dic-2026, alineada con el motor `2.2.x`, con push el 30-dic-2026. Si vienes del cliente archivado, planifica el paso exportando antes configuración, identificador y carpetas.

### Sincronización vs. respaldo con historial: cómo combinarlos sin enredarte

Imagina un flujo doméstico sencillo y muy resistente:

1. **En el teléfono**, Syncthing-Fork sincroniza una carpeta concreta (`Documentos`, `Fotos/Camera` o el `.kdbx`) hacia tu computadora o servidor doméstico, cifrada punto a punto y sin nube de terceros.
2. **En esa computadora o servidor doméstico**, **restic** o **Kopia** toman una instantánea diaria (o semanal) cifrada, comprimida y deduplicada de esa carpeta sincronizada, y la guardan en un disco externo o en un segundo almacenamiento separado.

Cada pieza hace lo suyo: Syncthing-Fork resuelve la **inmediatez**; restic o Kopia, la **memoria histórica y el cifrado en reposo** (recuperar la foto de hace una semana o seis meses). La deduplicación guarda solo los bloques que cambiaron: treinta instantáneas no multiplican por treinta el espacio.

### restic vs. Kopia: dos formas sanas de hacer instantáneas cifradas

Ambos cifran del lado del cliente y corren principalmente en escritorio o servidor (también en terminal como Termux, sin que esta guía certifique compilaciones locales en Android).

- **restic** destaca por su enfoque sobrio en línea de comandos, su licencia `BSD-2-Clause`, su desarrollo continuo (`v0.20.0` del 19-nov-2026, push 31-dic-2026) y su amplio soporte de destinos (discos locales, SFTP, almacenamiento compatible con S3, `rclone`, etc.). Su documentación insiste en un hábito que vale oro: ejecutar periódicamente `restic check` para comprobar la integridad estructural del repositorio, y no dar por sana una copia solo porque `backup` terminó sin error.
- **Kopia** ofrece tanto interfaz de línea de comandos (CLI) como interfaz gráfica (GUI), compresión, deduplicación, instantáneas incrementales y cifrado extremo a extremo del lado del cliente bajo licencia `Apache-2.0` (`v0.23.1` del 16-jun-2026, push 30-dic-2026). Para quien prefiere configurar políticas de retención desde una ventana visual en la computadora de casa, su GUI baja mucho la barrera de entrada.

**Syncthing** · 92.404 estrellas · versión v2.2.0 (2026-12-08) · push 2026-12-29 · licencia MPL-2.0 · nota: motor principal activo y sin archivar al corte; sirve para Windows, Linux, macOS y otros sistemas. Es el corazón que se comunica con Syncthing-Fork en Android.

**Syncthing-Android (oficial)** · 4.307 estrellas · versión 1.28.1 (2024-12-03) · push 2024-12-03 · licencia MPL-2.0 · nota: **archivado y discontinuado** (`archived: true`). El README abre con `# Discontinued` y explica la decisión de cesar el mantenimiento tras la versión de diciembre de 2024.

**Syncthing-Fork** · 3.789 estrellas · versión v2.2.0.2 (2026-12-15) · push 2026-12-30 · licencia MPL-2.0 · nota: activo y sin archivar; sucesor práctico en Android para seguir las versiones `2.2.x` del motor Syncthing. La antigua ruta `Catfriend1/syncthing-android` redirige hoy a `researchxxl/syncthing-android`.

**restic** · 38.446 estrellas · versión v0.20.0 (2026-11-19) · push 2026-12-31 · licencia BSD-2-Clause · nota: activo y sin archivar; programa de respaldo rápido y cifrado orientado a línea de comandos, ideal para guardar en disco externo o servidor las carpetas que sincronizas desde Android.

**Kopia** · 15.244 estrellas · versión v0.23.1 (2026-06-16) · push 2026-12-30 · licencia Apache-2.0 · nota: activo y sin archivar; ofrece CLI y GUI en el mismo proyecto, útil para programar políticas de retención en casa.

## Mover y revisar archivos: LocalSend, App Manager y la familia de gestores

Aquí se juntan tres oficios: **transferir por red local**, **inspeccionar apps instaladas** y **ordenar carpetas** en el teléfono, sin chats que recompriman fotos ni gestores abandonados tras una venta.

### Transferencia directa y control de paquetes

**LocalSend** pasa una foto, un PDF o una copia cifrada entre teléfono y computadora en la misma Wi-Fi, sin cuentas ni servidores externos (`v1.19.1`, 12-dic-2026, `Apache-2.0`). En Wi-Fi pública, verifica siempre alias y confirmación antes de aceptar.

**App Manager** (`MuntashirAkon/AppManager`) es una navaja suiza para ver qué tienes instalado: permisos, rastreadores conocidos, componentes internos, firmas, respaldos (según modo de privilegio disponible) y exportación de APKs. Un hallazgo de verificación de esta misma sesión: la API de GitHub etiqueta su licencia como `NOASSERTION`, pero al abrir directamente el archivo `COPYING` del repositorio se lee la declaración explícita `SPDX-License-Identifier: GPL-3.0-or-later`. Publicó `v4.1.1` el 4 de septiembre de 2026 y tuvo push el 3 de noviembre de 2026.

### La lección Simple Mobile Tools → Fossify

**Simple File Manager** (`SimpleMobileTools/Simple-File-Manager`) sigue abierto sin marcar `archived`, pero su última release (`6.16.1`) es del 19-sep-2023 y su último push del 11-jun-2024. Tras la adquisición comercial de Simple Mobile Tools a finales de 2023, la comunidad creó **Fossify** como continuación libre.

Al corte, el contraste es nítido: **Fossify File Manager** va por `1.6.5` (21-nov-2026, push 25-dic-2026, `GPL-3.0`) y **Fossify Gallery** por `1.14.3` (21-nov-2026, push 27-dic-2026, `GPL-3.0`). Que un repo viejo no diga «Archived» no significa que siga vivo: la última release y el último push lo revelan en diez segundos.

### Gestores de archivos según tu necesidad

No todo el mundo necesita el mismo gestor de archivos en el teléfono:

- **Uso sencillo y sin anuncios:** **Fossify File Manager** prioriza ligereza, interfaz limpia y ausencia de rastreo o acceso innecesario a internet.
- **Estilo Material con buen soporte de almacenamiento moderno y root/red:** **Material Files** (`zhanghai/MaterialFiles`) es un clásico valorado por su cuidado diseño y claridad técnica (`v1.7.5`, 20-sep-2026, `GPL-3.0`), y **Amaze File Manager** (`TeamAmaze/AmazeFileManager`) sigue muy activo (`v3.11.5`, 29-nov-2026, push 31-dic-2026, `GPL-3.0`).
- **Dos paneles y herramientas orientadas a APKs / poder técnico:** las piezas históricas rescataron dos nombres jóvenes que conviene evaluar con criterio y cautela proporcionada: **MP Manager** (`AbdurazaaqMohammed/MP-Manager`), un gestor de doble panel enfocado en APKs (`1.1.4`, 17-dic-2026, push 31-dic-2026, `GPL-3.0`), y **Strata** (`CluvexStudio/Strata`), un proyecto reciente (`v1.0.0`, 16-oct-2026, `AGPL-3.0`) que combina dos paneles, archivos comprimidos, editor de código, red FTP/SFTP/SMB/WebDAV, acceso root/Shizuku, bóveda cifrada y herramientas de edición APK/DEX.

Una herramienta joven capaz de editar DEX, firmar APKs y montar una bóveda en una `1.0.0` tiene una superficie amplia: **pruébala primero con archivos desechables**, no con tu único respaldo ni con claves reales, y no confundas la lista del README con años de madurez o una auditoría.

**LocalSend** · 107.625 estrellas · versión v1.19.1 (2026-12-12) · push 2026-12-25 · licencia Apache-2.0 · nota: activo y sin archivar al corte; útil para mover copias cifradas, documentos y fotos por LAN entre Android, escritorio y otros móviles sin pasar por la nube.

**App Manager** · 10.128 estrellas · versión v4.1.1 (2026-09-04) · push 2026-11-03 · licencia GPL-3.0-or-later (verificada en `COPYING` mediante `SPDX-License-Identifier: GPL-3.0-or-later`; la API devuelve `NOASSERTION`) · nota: activo y sin archivar; ayuda a auditar permisos, firmas y paquetes instalados antes de decidir qué se respalda y qué sobra.

**Simple File Manager** · 1.584 estrellas · versión 6.16.1 (2023-09-19) · push 2024-06-11 · licencia GPL-3.0 · nota: **sin archivar, pero detenido desde junio de 2024**; se mantiene aquí como línea base del relevo hacia Fossify.

**Fossify File Manager** · 1.981 estrellas · versión 1.6.5 (2026-11-21) · push 2026-12-25 · licencia GPL-3.0 · nota: activo y sin archivar; fork comunitario de la familia Fossify que heredó la línea de Simple File Manager sin anuncios ni rastreo.

**Amaze File Manager** · 6.548 estrellas · versión v3.11.5 (2026-11-29) · push 2026-12-31 · licencia GPL-3.0 · nota: activo y sin archivar al corte; trayectoria larga dentro del software libre de Android. Revisa los permisos y complementos de red o nube que actives según tu uso real.

**Material Files** · 9.947 estrellas · versión v1.7.5 (2026-09-20) · push 2026-10-15 · licencia GPL-3.0 · nota: activo y sin archivar; opción muy limpia y respetada para navegar almacenamiento local, SAF, FTP/SFTP/SMB y vistas con root si el equipo lo tiene.

**MP Manager** · 1.279 estrellas · versión 1.1.4 (2026-12-17) · push 2026-12-31 · licencia GPL-3.0 · nota: activo y sin archivar; gestor joven de doble panel con foco en archivos APK. Útil para comparar carpetas o inspeccionar paquetes, siempre recordando que inspeccionar un APK no sustituye comprobar su firma y origen oficial.

**Strata** · 224 estrellas · versión v1.0.0 (2026-10-16) · push 2026-10-16 · licencia AGPL-3.0 · nota: proyecto muy reciente (224 estrellas en GitHub, primera versión `v1.0.0` de octubre de 2026, sin pushes posteriores al corte);

## Galerías y respaldo de fotos: Fossify Gallery, Immich y PhotoPrism

Las fotos y los videos suelen ser lo que más pesa y lo que menos se puede volver a fabricar. Si una app de música desaparece, vuelves a escuchar la canción. Si pierdes cinco años de fotos de tu familia porque el teléfono cayó al agua y nunca salieron de la carpeta `DCIM`, no hay botón de «descargar de nuevo».

En las piezas históricas de «la galería del barrio» se comparaban tres muebles que cumplen trabajos muy diferentes y que no compiten entre sí:

1. **La galería del teléfono (Fossify Gallery).** Es el visor rápido y privado para recorrer y ordenar lo que ya está en el teléfono, no un servidor de respaldo (`1.14.3`, 21-nov-2026, push 27-dic-2026, `GPL-3.0`). Acompáñala de Syncthing-Fork, cable/LocalSend o un servidor propio.
2. **El álbum autoalojado (Immich).** Gestiona y respalda fotos y videos hacia un servidor propio (`v4.0.1`, 21-dic-2026, push 31-dic-2026, `AGPL-3.0`). Ojo: **autoalojar Immich no te libera de respaldar ese servidor**; sin copia externa de originales y base de datos (restic o Kopia), solo mueves el punto único de fallo del bolsillo a la estantería.
3. **El catálogo indexador (PhotoPrism).** Indexa, etiqueta y explora grandes colecciones (`261223-0b3d1d45a`, 23-dic-2026, push 31-dic-2026). La API reporta `NOASSERTION` porque su `LICENSE` combina **AGPL-3.0** con una **cláusula de activos de marca (Brand Assets)** sobre nombre y logos: para uso doméstico no impide nada, pero quien redistribuye debe respetarla.

### Una regla de oro para tus fotos

Conserva siempre una copia de tus **archivos originales tal como salieron de la cámara** (carpetas `YYYY/MM` simples y legibles por cualquier sistema operativo), independiente de la base de datos de álbumes, caras o miniaturas que genere cualquier servidor. Las miniaturas se regeneran; los JPEG, HEIC, DNG y MP4 originales son el verdadero patrimonio.

### Cómo pasar fotos del teléfono sin depender de una sola nube

Un método sobrio en tres niveles funciona para casi cualquier familia:

- **Nivel básico (sin servidor):** Fossify Gallery para mirar y limpiar; cada mes copia `DCIM` por cable o LocalSend a la computadora y duplícala en un disco externo aparte.
- **Nivel intermedio (automático en LAN):** añade Syncthing-Fork en modo «Solo enviar» (Send Only) desde el teléfono hacia una carpeta de recepción en la computadora, y respalda esa carpeta con Kopia o restic hacia un disco externo cifrado.
- **Nivel avanzado (familia y búsqueda):** Immich o PhotoPrism en servidor propio, con copias de restic o Kopia de originales y de la base de datos, y una lectura anual de los originales sin abrir la web.

**Fossify Gallery** · 4.114 estrellas · versión 1.14.3 (2026-11-21) · push 2026-12-27 · licencia GPL-3.0 · nota: activo y sin archivar al corte; visor local sin anuncios. Recuerda que no hace respaldos automáticos fuera del dispositivo: debe combinarse con copia local, Syncthing-Fork o servidor propio.

**Immich** · 124.959 estrellas · versión v4.0.1 (2026-12-21) · push 2026-12-31 · licencia AGPL-3.0 · nota: activo y sin archivar al corte;

**PhotoPrism** · 40.607 estrellas · versión release 261223-0b3d1d45a (2026-12-23) · push 2026-12-31 · licencia AGPL-3.0 con cláusula adicional de `Brand Assets` (verificada en el archivo `LICENSE` de la rama `develop`; la API devuelve `NOASSERTION`) · nota: activo y sin archivar al corte; muy sólido como indexador y buscador de colecciones de fotos.

## Plan práctico paso a paso y simulacro de restauración

Una lista de apps no protege un solo archivo si no termina en un hábito simple que puedas repetir un domingo por la tarde sin agobiarte. Aquí tienes un recorrido de **ocho pasos** pensado para personas reales, sin dar por supuesto que tienes root ni un servidor casero:

1. **Haz el inventario en diez minutos (sin instalar nada todavía).** Apunta en una hoja cuatro renglones: dónde viven hoy tus contraseñas, dónde viven tus códigos 2FA, qué apps te dolería perder si se borran sus datos internos y en qué carpetas están tus fotos y documentos.
2. **Asegura primero llaves y segundo factor.** Si usas andOTP u otra app abandonada, migra a Aegis o Stratum; si repites contraseñas sin exportación, empieza una bóveda en KeePassDX, KeePass2Android o Bitwarden.
3. **Crea el sobre físico de recuperación.** En un papel guardado en lugar seguro (fuera del teléfono y fuera de tu billetera), anota la contraseña maestra de tu bóveda, la clave de descifrado de la exportación de 2FA y los códigos de recuperación de tu correo principal.
4. **Saca una primera copia legible.** Lleva `DCIM` y `Documents` por cable o LocalSend a una computadora o disco externo y comprueba que abren de verdad, no solo la barra de progreso.
5. **Revisa qué gestores de archivos tienes instalados.** Si todavía dependes de `Simple File Manager` detenido desde 2024 o de `syncthing/syncthing-android` archivado en 2024, anota el relevo hacia Fossify File Manager o Syncthing-Fork antes de la próxima actualización grande de Android.
6. **Elige un nivel de automatización realista.** Copia mensual por cable cumplida vale más que un sistema que nadie mantiene. Si activas Syncthing-Fork + restic o Kopia, deja un `LEEME.txt` con carpeta, disco y cómo se abre una instantánea.
7. **Haz un simulacro de restauración.** Abre **un** `.kdbx` de respaldo en otro dispositivo, verifica que **un** backup de 2FA se descifra con la clave del papel y abre **cinco** fotos desde el disco externo. Si algo falla, lo encontraste el único día en que aún puedes arreglarlo.
8. **Pon fecha de revisión.** Dos veces al año (o antes de viajar o cambiar de teléfono), repite el simulacro y revisa si alguna herramienta cambió de estado o de versión. Constancia, no obsesión semanal.

### Registro mínimo recomendado para cada copia

Añade una nota de texto (sin contraseñas en claro) junto a cada carpeta de respaldo:

- **Fecha del respaldo** (por ejemplo, `2026-12-31`).
- **Dispositivo y app que la generó** (por ejemplo, `Aegis v3.4.3`, `KeePassDX 4.6.3`, `Neo-Backup 8.4.0-1` o `Kopia v0.23.1`).
- **Qué incluye y qué deja fuera** (por ejemplo, «incluye DCIM y Documents; no incluye Telegram ni caché»).
- **Ubicación de la clave** (por ejemplo, «clave en sobre azul, estante superior»; nunca la clave escrita dentro del propio disco).
- **Resultado del último simulacro de lectura** (fecha y resultado honesto: «probada», «pendiente» o «falló al abrir»).

Ese registro ahorra horas de confusión seis meses después.

### Señales para parar antes de pulsar «Restaurar»

A veces restaurar mal hace más daño que esperar un día. Detente y revisa antes de continuar si:

- La app te pide **sobrescribir** una bóveda o carpeta con más archivos que la copia entrante. Haz primero una copia de seguridad de lo actual en una carpeta `antes-de-restaurar`.
- La herramienta sugiere **desinstalar** la app vieja por firma distinta (p. ej. de un cliente archivado a un fork): exporta los datos *antes* de desinstalar.
- Un gestor de archivos recién instalado pide permisos amplios o te promete «optimizar» o «limpiar» archivos del sistema sin explicarte qué borrará.
- No recuerdas dónde guardaste la clave de descifrado de la copia nueva antes de borrar la instalación vieja.

### El caso especial de los teléfonos perdidos o heredados

Con el viejo encendido en la mano, **no lo borres ni restablezcas el mismo día**: convive con ambos hasta confirmar que cada app crítica, token 2FA, bóveda y carpeta de fotos abre bien en el nuevo. Es el seguro más barato que existe.

## 🧪 Lo que se probó, ⚖️ Veredicto, 🕳️ Huecos y 🔁 Vigencia

### 🧪 Lo que se probó

El 31 de diciembre de 2026 se ejecutaron comprobaciones documentales y en vivo contra las fuentes oficiales de los 26 repositorios citados en esta guía:

- **API pública de GitHub** (consultada por script en Python con guardado temporal en JSON fuera del repositorio): estrellas, `pushed_at`, bandera `archived`, `license.spdx_id`, `description`, `html_url` y `releases/latest` (o lista de releases/tags cuando el endpoint `latest` devolvió 404).
- **Comprobación de redirecciones y etiquetas:** se confirmó que `Catfriend1/syncthing-android` devuelve `full_name: "researchxxl/syncthing-android"`. Para `seedvault-app/seedvault`, al devolver `releases: []`, se consultaron sus etiquetas Git (`16-5.9` y `15-5.9`, ambas fechadas el `2026-06-04`) y la rama por defecto `android16`.
- **Lectura directa de archivos oficiales** cuando la API devolvió `NOASSERTION` o `null`: README de `syncthing/syncthing-android` (`# Discontinued`) y de `andOTP/andOTP` (`Unmaintained`), README y `LICENSES/` de Seedvault (Apache-2.0 + REUSE), `COPYING` de App Manager (`GPL-3.0-or-later`), `LICENSE` de PhotoPrism (AGPL-3.0 + `Brand Assets`) y encabezados de README de KeePassDX, Aegis, Neo-Backup, Fossify, Simple File Manager, Syncthing-Fork y Strata.
- **Lo que NO se ejecutó:** no se descargaron ni instalaron APKs, no se verificaron firmas criptográficas de binarios en dispositivo, no se crearon ni restauraron copias reales con Seedvault/Neo-Backup/Android-DataBackup, no se descifraron archivos `.kdbx` ni exportaciones 2FA, y no se levantaron servidores Vaultwarden, Immich ni PhotoPrism. Tampoco se hicieron builds ni auditorías de código fuente.

### ⚖️ Veredicto

**Qué se puede afirmar:** al 31 de diciembre de 2026 existen proyectos abiertos y mantenidos para cada capa de continuidad en Android (KeePassDX, KeePass2Android, Bitwarden/Vaultwarden, Aegis, Stratum, Seedvault, Neo-Backup, Syncthing-Fork, restic, Kopia, LocalSend, App Manager, Fossify File Manager, Fossify Gallery, Amaze, Material Files, Immich y PhotoPrism), mientras `syncthing/syncthing-android` y `andOTP/andOTP` están oficialmente archivados y `SimpleMobileTools/Simple-File-Manager` lleva detenido desde junio de 2024.
**Qué queda como hipótesis o decisión dependiente del caso:** qué combinación exacta encaja mejor en cada teléfono, porque depende de si hay root, de qué ROM se usa, del almacenamiento disponible y de cuánta disciplina de mantenimiento sostiene el usuario.
**Qué no se sabe:** no se ha probado la integridad de una restauración real, la compatibilidad exacta con una ROM o versión de Android específica ni la ausencia de fallos en los binarios publicados al corte.

### 🕳️ Huecos declarados

- **Pruebas en dispositivo ausentes:** no se ejecutó ninguna instalación, backup, sincronización ni restauración en Android real.
- **Firmas y builds reproducibles no comprobados:** esta guía cita repositorios y releases oficiales, pero no cotejó hashes ni certificados de los APKs descargables. La verificación de procedencia de paquetes se trata en la Publicación 20.
- **Otras herramientas de borradores históricos** (`freeotp-android`, `ente`, `rclone`, `nextcloud/server` y otras): esta edición prioriza las 26 piezas verificadas el 31-dic-2026 y **no** inventa estados para proyectos no reverificados aquí.
- **Alcance legal y regulatorio:** los avisos de licencia de esta guía son transcripciones informativas de lo que publica cada repositorio; no constituyen asesoría legal.
- **Discrepancia documental sobre cuotas/planes o nubes comerciales:** esta pieza no evalúa servicios cerrados de nube, precios ni políticas de retención de terceros.

### 🔁 Actualización y vigencia

Medición cerrada el **31 de diciembre de 2026**; mantenimiento, estrellas, versiones y licencias pueden cambiar después. Re-mide antes de cada migración importante (referencia: revisión semestral, por ejemplo junio de 2027). **Esta publicación no incluye vigilancia automática ni alertas.**

## ❓ Preguntas frecuentes

**1. ¿Sincronizar mis carpetas con Syncthing-Fork cuenta como copia de seguridad?**
No: sincronizar propaga el borrado o el daño al otro equipo. Un backup real necesita instantáneas con historial (restic o Kopia) o copias periódicas desconectadas.

**2. ¿Todavía sirve el cliente oficial `syncthing/syncthing-android`?**
Está archivado (`archived: true`), detenido en `1.28.1` (3-dic-2024) con aviso `# Discontinued`. Para instalaciones nuevas conviene el relevo mantenido `researchxxl/syncthing-android` (Syncthing-Fork); al cambiar de firma, exporta la configuración o reempareja carpetas.

**3. ¿Puedo seguir usando `andOTP` si ya me funciona bien?**
Que abra hoy no la hace una apuesta sana: `andOTP/andOTP` está archivado y declara «This repository is currently unmaintained» desde junio de 2022 (`v0.9.0.1`, junio de 2021). Exporta con cuidado, importa en Aegis o Stratum y verifica los códigos antes de retirarla.

**4. ¿Conviene guardar mis códigos 2FA dentro de la misma bóveda KeePassDX que mis contraseñas?**
Depende del equilibrio comodidad/riesgo: juntos respaldas un solo `.kdbx`; separados (KeePassDX + Aegis o Stratum) mantienes dos barreras, pero con **dos** archivos y **dos** claves. Prioriza el esquema que realmente respaldes con constancia.

**5. ¿Por qué `Seedvault` no muestra «releases» en la página principal de GitHub?**
El 31-dic-2026, `/releases` de `seedvault-app/seedvault` devolvió una lista vacía, pero hay actividad (push 12-dic-2026) y etiquetas AOSP (`16-5.9` y `15-5.9`, 4-jun-2026) porque se desarrolla con las ROMs que lo integran. Ausencia de releases no es abandono.

**6. ¿Qué diferencia hay entre `Seedvault`, `Neo-Backup` y `Android-DataBackup`?**
Seedvault se integra en la ROM AOSP compatible y respeta las reglas de Android; Neo-Backup y Android-DataBackup usan root para respaldar APKs y datos internos. Al corte: Neo-Backup `8.4.0-1` (27-nov-2026); Android-DataBackup con push reciente (26-dic-2026) pero última release estable `2.0.12` del 20-sep-2025.

**7. ¿Por qué `Simple File Manager` no aparece como «archivado» si Fossify lo reemplazó?**
Un repo puede quedar sin commits ni releases sin pulsar «Archive». `SimpleMobileTools/Simple-File-Manager` sigue abierto, sin push desde junio de 2024 ni release desde septiembre de 2023; en cambio Fossify File Manager y Gallery tuvieron releases en noviembre de 2026 y pushes en diciembre.

**8. ¿Es seguro probar un gestor de archivos joven como `Strata` para guardar archivos sensibles?**
Strata (`v1.0.0`, octubre de 2026) ofrece dos paneles, editor DEX/APK, red y bóveda, pero es muy reciente y sin pushes posteriores al corte. Úsalo con archivos de prueba; para datos críticos, herramientas maduras con formatos documentados.

**9. ¿Si monto `Immich` o `PhotoPrism` en casa ya no necesito copias de seguridad?**
Sí. El servidor en casa solo mueve el riesgo del bolsillo a la estantería: si el disco o la base fallan y no hay copia externa (restic o Kopia) de originales y base, pierdes el álbum.

**10. ¿Qué significa `NOASSERTION` en la licencia de `App Manager` y `PhotoPrism`?**
No significa «sin licencia»: GitHub devuelve `NOASSERTION` cuando el texto no encaja con su plantilla automática. Leyendo los archivos: App Manager declara `GPL-3.0-or-later` en `COPYING` y PhotoPrism usa `AGPL-3.0` con cláusula `Brand Assets` en `LICENSE`.

**11. ¿De dónde descargo con seguridad estas aplicaciones en Android?**
Esta pieza describe repositorios oficiales de código fuente y su estado; el análisis de tiendas, repositorios, firmas y canales de descarga está desarrollado en la Publicación 20. Como regla general, llega al repositorio desde la documentación oficial del proyecto, no desde comentarios sueltos ni acortadores, y exporta tus datos antes de resolver cualquier conflicto de firmas.

**12. ¿Se probó alguna de estas apps en un teléfono Android real para escribir esta guía?**
No. Todas las comprobaciones de esta publicación son documentales y estáticas sobre API pública de GitHub, etiquetas, README y archivos de licencia consultados el 31 de diciembre de 2026. Antes de confiar tus datos a una herramienta o migración, haz siempre tu propio simulacro con copias desechables.

## 🔗 Enlaces

Por normas de formato en Meta, esta adaptación omite las URLs completas. Consulta la lista de enlaces en la edición pública o busca cada proyecto por su propietario y nombre exacto (por ejemplo: Kunzisoft/KeePassDX, beemdevelopment/Aegis, researchxxl/syncthing-android, FossifyOrg/File-Manager, immich-app/immich) verificando siempre que corresponda al repositorio oficial.

## Notas al pie

- **Nota del corte — 31 de diciembre de 2026:** las estrellas, releases, tags, fechas de push, estados de archivado y licencias se consultaron directamente ese día contra GitHub API y archivos oficiales en `raw.githubusercontent.com`.
- **Nota de verificación de licencia — 31 de diciembre de 2026:** `App Manager` (`COPYING`), `Seedvault` (`README.md` y carpeta `LICENSES/`) y `PhotoPrism` (`LICENSE`) se revisaron manualmente porque la detección automática devolvía `NOASSERTION` o `null`.
- **Nota de migración de URL — 31 de diciembre de 2026:** la ruta `Catfriend1/syncthing-android` redirige en la API de GitHub al repositorio `researchxxl/syncthing-android`.
- **Nota de alcance — 31 de diciembre de 2026:** esta publicación sustituye con datos actuales la temática de doce piezas históricas de archivo clasificadas como `SIN EQUIVALENTE` sobre bóvedas de claves, 2FA, copias, sincronización, gestores de archivos y galerías; no hereda cifras ni etiquetas de aquellas fechas.

— Hice copia de todo —dice orgulloso el teléfono—, y guardé la clave dentro de mí mismo.
— Muy ingenioso —responde la lluvia.

La Bandita informa a partir de fuentes fechadas.

Un respaldo no existe el día que terminas de copiarlo: existe el día en que logras abrirlo desde otro lugar.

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
