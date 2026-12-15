# Publicación 11 · Sistemas y hardware: lo que tu teléfono hace por dentro

La Bandita · 15 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🧬 ARM contra x86
├── 💽 Almacenamiento y particiones
├── 🧠 Memoria bajo presión
├── 🔋 Batería, calor y tareas largas
├── 🌐 Redes: DNS, Wi-Fi, VPN
├── 🕵️ Diagnóstico con herramientas
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La undécima guía: el hardware y el sistema que llevas en el bolsillo, explicados con lo que se puede medir.

**Qué se verifica aquí.** Cada afirmación (arquitecturas, memoria, red) sale de una medición de esta casa o de la documentación oficial del sistema, con su fecha.

**Qué se aprende.** Por qué un binario de PC no corre en tu teléfono, qué es una partición y cuál no tocar, por qué una app muere por memoria (137), qué gasta batería de verdad, cómo se diagnostica una red y qué significa cada número de un log del sistema.

**A quién le sirve.** A quien quiere entender los cuelgues, las descargas cortadas y las apps que «se cierran solas», y a quien empieza en ingeniería de sistemas.

**Qué NO encontrarás.** Recetas de root, magia de «teléfono más rápido», ni promesas: medidas y explicaciones.

---

# La Bandita 166 · ARM contra x86: por qué un binario no corre en otro sitio

*El error «Exec format error» no es un bug: es que el programa fue hecho para otra arquitectura. Esto lo explica con la analogía correcta y lo que se puede medir.*

---

## 1 · La idea, con Feynman

Un binario es un libro escrito en un idioma de máquina (su arquitectura). ARM (aarch64) y x86-64 son dos idiomas distintos: el lector de x86 no entiende el libro de ARM.
`file binario` te dice el idioma; `uname -m` el del lector.

## 2 · Las dos arquitecturas

- **aarch64/ARM64**: la de tu teléfono (y los Mac M, y muchos servidores).
- **x86-64**: la de la mayoría de PCs y servidores Intel/AMD.

Un binario x86 en un ARM: no corre (salvo emulación, lenta).

## 3 · Lo medido en esta casa

- `platform-tools/adb` oficial → `ELF 64-bit x86-64` → «Exec format error» en el teléfono.
- `android` (cmdline-tools nuevo) → x86-64 → no ejecuta.
- `dart` del contenedor Ubuntu → requiere el intérprete de Ubuntu (por eso se ejecuta dentro de proot, no fuera).

## 4 · Qué sí funciona

- Los binarios aarch64 (Termux: `adb`, `aapt2` propios).
- Los basados en Java (`d8`, `android.jar`).
- Los del contenedor Ubuntu (aarch64) ejecutados **dentro** del proot.

## 5 · Las trampas

- Descargar «linux» y suponer que corre: mira la arquitectura.
- Instalar un APK x86 en un teléfono ARM.
- Culpar a la app de un error de arquitectura.

## 6 · Ejercicio de hoy

```bash
uname -m
file $(command -v python)
```
1. Arquitectura del teléfono: ______
2. Arquitectura de un binario: ______
3. ¿Coinciden? ______

---

# La Bandita 167 · Almacenamiento y particiones: qué hay y qué no tocar

*Dónde vive todo en Android, qué significa «borrar datos» y por qué las particiones del sistema no se tocan.*

---

## 1 · La idea, con Feynman

El teléfono es una casa con habitaciones cerradas con llave: tu cuarto (datos de usuario), el cuarto de tus fotos (almacenamiento compartido) y las paredes y el techo (sistema). Tocar las paredes sin ser albañil las tumba.

## 2 · Las zonas

| Zona | Qué hay | ¿Se toca? |
|---|---|---|
| `$HOME` (Termux) | tus cosas | sí |
| `/data/data/<app>` | datos de cada app | no a mano |
| `/sdcard` | fotos, descargas | sí, con cuidado |
| `/system`, `/vendor` | el sistema | **no** |
| `/boot` | el arranque | **jamás** |

## 3 · «Borrar caché» vs «borrar datos»

- **Caché**: lo que la app puede volver a generar (rápido, seguro).
- **Datos**: la biblioteca, los ajustes, la cuenta (se pierde; respaldo antes).

Medido en esta casa: las apps de lectura guardan la biblioteca en datos, no en caché.

## 4 · Espacio: los comandos

```bash
df -h "$HOME"        # cuánto queda
du -sh */ | sort -rh # qué ocupa
find ~ -size +100M   # los ficheros grandes
```

## 5 · Las trampas

- Llenar el disco: la app no puede escribir su base → se cierra.
- Usar `/tmp` (no existe): `$TMPDIR`.
- Borrar `/data` «para liberar espacio»: adiós a todo.
- Guardar clones enormes: fuera del workspace.

## 6 · En esta casa (medido)

El guardado del workspace omitía rutas en silencio al pasarse del tope: por eso las cachés van fuera (`GRADLE_USER_HOME=/var/tmp/...`) y se mide el espacio antes/después.

## 7 · Ejercicio de hoy

```bash
df -h "$HOME" | tail -1
du -sh "$HOME"/* 2>/dev/null | sort -rh | head -3
```
1. Libre: ______ 2. Lo que más ocupa: ______ 3. Qué borrarías: ______

---

# La Bandita 168 · Memoria bajo presión: el OOM y el 137

*Por qué se cierran apps, por qué un build muere, y cómo leerlo sin culpar a la suerte.*

---

## 1 · Lo esencial, sin jerga

La RAM es la mesa de trabajo; el almacenamiento, la despensa. Cuando la mesa se llena, el camarero (Android) retira platos (apps en segundo plano). Si no cabe ni en la mesa vacía: OOM.

## 2 · Los números reales de este teléfono

- RAM total: 3,8 GB (3.871.724 kB medidos con /proc/meminfo).
- Disponible ahora: ~750 MB.
- Heap de una app: límite propio (a veces 256–512 MB).
- Código 137: proceso matado por el sistema (kill -9).

## 3 · Qué se mide

```bash
free -m
dumpsys meminfo <paquete> | head -12
grep -i oom /proc/self/status 2>/dev/null
```

## 4 · El caso medido

Un build Android con `-Xmx4096m` pidió 4 GB en un teléfono de 3,8 GB: el daemon murió. Reducido a 768 MB, el daemon de Gradle no completó igualmente (límite del sandbox). Se documenta como límite del entorno, no del proyecto.

## 5 · Cómo lo maneja un desarrollador

- Streamear en vez de cargar todo.
- Reciclar bitmaps.
- Medir el pico (meminfo) antes/después.
- Probar con el peor caso (respaldo grande).

## 6 · Las trampas

- «Tiene 8 GB, ¿por qué se cierra?» (heap por app aparte).
- Limpiadores de RAM milagro.
- Confundir almacenamiento con memoria.

## 7 · Ejercicio de hoy

```bash
free -m | head -2
```
1. Total: ______ MB 2. Disponible: ______ MB 3. ¿Cuál es tu app más pesada? ______

---

# La Bandita 169 · Batería, calor y tareas largas

*Un teléfono caliente y sin batería no es «malo»: está haciendo trabajo. La pregunta es cuánto y si vale la pena.*

---

## 1 · La idea, con Feynman

La batería es un depósito y el calor es el humo del motor trabajando. Si el motor trabaja en vacío (una app que gira sin hacer nada), el humo sube y el depósito baja sin beneficio.

## 2 · Qué gasta de verdad

- Pantalla encendida (lo que más).
- CPU sostenida (compilar, descargar).
- Red activa (descargar).
- GPS (casi nunca hace falta en lectura).
- Sensores despiertos (una app mal hecha).

## 3 · Cómo se mide

Ajustes → Batería → Uso por app (el sistema ya lo mide).
En el taller: trabajos largos con la pantalla apagada y el hilado limitado (`--max-workers=1`).

## 4 · Las tareas largas, bien hechas

- Desacopladas (`setsid`) si es un terminal de escritorio.
- Con log y EXIT (para saber si terminaron).
- Con pausas: compilar 20 min a pantalla apagada es mejor que 40 con ella encendida.
- Cargando si la batería está baja.

## 5 · Las trampas

- «Ahorradores de batería» que matan tus apps a mitad.
- Jugar mientras descarga y compila.
- Dejar una app con GPS abierto toda la noche.
- Confundir calor normal con avería: si se calienta haciendo algo pesado, es normal; si se calienta en reposo, es un problema.

## 6 · En esta casa (medido)

La toolchain y los builds corrieron a ratos con la pantalla en segundo plano; los procesos largos se relanzaron (idempotentes) y se comprobó su EXIT.

## 7 · Ejercicio de hoy

1. La app que más batería te gastó hoy: ______
2. ¿La usaste? sí/no 3. ¿La limitarías? ______

---

# La Bandita 170 · Redes: DNS, Wi-Fi y VPN (el triángulo que explica casi todo)

*«No me carga» casi siempre es uno de tres: no hay red, el nombre no resuelve, o el servidor no responde. El triángulo lo separa.*

---

## 1 · La idea, con Feynman

- **Wi-Fi/datos**: la carretera.
- **DNS**: la guía de direcciones (nombre → IP).
- **VPN/proxy**: un desvío por otra carretera.

Si la carretera está cortada: nada. Si la guía está mal: «no se encuentra». Si el desvío está mal: lento o sin salida.

## 2 · El diagnóstico en 4 comandos

```bash
ping -c 1 1.1.1.1          # ¿hay carretera? (IP directa)
getent hosts example.com   # ¿funciona la guía? (DNS)
curl -sI https://example.com | head -1  # ¿responde el servidor?
curl -s -o /dev/null -w '%{time_total}\n' https://example.com  # ¿cuánto tarda?
```

| Falla… | Entonces… |
|---|---|
| ping 1.1.1.1 | tu conexión |
| getent | el DNS |
| curl | el sitio o el puerto |
| todo responde y lento | la red/servidor, no la app |

## 3 · VPN y proxy

- VPN: cambia la ruta de todo (a veces más lento; a veces lo único que abre un sitio).
- Proxy: solo para lo que lo configura.
- Se prueban con y sin: la comparación es la medida.

## 4 · Las trampas

- Culpar a la app del DNS roto.
- Activar VPN «para arreglar» sin medir.
- Captive portals (el Wi-Fi del hotel que exige login).
- Datos agotados (¡la carretera cortada!).

## 5 · En esta casa (medido)

- El espejo mide si un repo responde 404 (no existe) o no se pudo medir (red).
- Un 451 no es 404: la distinción se declara.
- Y las URLs con backtick pegado daban falsos 404: medir la URL limpia.

## 6 · Ejercicio de hoy

Cuando algo no cargue:
1. `ping 1.1.1.1`: ______
2. `getent hosts <sitio>`: ______
3. `curl -sI <sitio>`: ______
4. Conclusión: ______

---

# La Bandita 171 · Proxy y certificados: por qué a veces no conecta

*Un proxy mal puesto (o un certificado que no cuadra) da errores raros: «no conecta», «certificado inválido», «timeout». Esto los separa.*

---

## 1 · La idea, con Feynman

El proxy es un intermediario que reenvía tus cartas. Si la dirección del intermediario está mal, las cartas no llegan aunque el destinatario exista.
El certificado es el sello del destinatario: si no cuadra, el navegador desconfía (y hace bien).

## 2 · Los errores y su causa

| Error | Causa probable |
|---|---|
| `Connection refused` | nada escucha en ese puerto (proxy/servidor) |
| `Connection timed out` | red o firewall bloquea |
| `Could not resolve host` | DNS (parte 170) |
| `certificate verify failed` | certificado caducado, proxy que intercepta o reloj mal |
| `407 Proxy Authentication Required` | el proxy pide usuario/contraseña |
| `502 Bad Gateway` | el proxy no llega al destino |

## 3 · Las variables del proxy

```bash
echo "$HTTP_PROXY" "$HTTPS_PROXY" "$NO_PROXY"
curl -I --max-time 20 https://example.com   # con proxy
curl -I --noproxy '*' --max-time 20 https://example.com   # sin proxy
```
Compara: si sin proxy funciona y con proxy no, el proxy es el culpable.

## 4 · El certificado

- Caducado: el sitio debe renovarlo (no es tu problema).
- Reloj mal: el teléfono cree otra fecha → «caducado» falso.
- Proxy que intercepta: su certificado no está en tu confianza → aviso.

## 5 · Las trampas

- Desactivar la verificación (`-k`) para que «funcione»: haces el error invisible, no lo arreglas.
- Culpar a la app.
- Instalar certificados de cualquiera: el que intercepta podría leer todo.

## 6 · Ejercicio de hoy

```bash
echo "$HTTPS_PROXY"
curl -sI --max-time 15 https://github.com | head -1
```
1. Proxy configurado: ______ 2. Código sin proxy: ______ 3. Conclusión: ______

---

# La Bandita 172 · Diagnóstico con herramientas del sistema

*Qué mirar cuando algo va mal, con los comandos que ya existen, sin instalar nada.*

---

## 1 · La caja de herramientas básica

| Quiero saber… | Comando |
|---|---|
| qué procesos hay | `ps -ef` |
| qué consume CPU | `top -n 1 -b | head` |
| cuánta memoria | `free -m` |
| espacio en disco | `df -h` |
| qué ocupa | `du -sh * | sort -rh | head` |
| qué versión | `uname -a`, `getprop ro.build.version.release` |
| la red | `ping`, `curl -sI` |
| qué abrió un fichero | `lsof fichero` (si existe) |
| qué hay en un log | `tail -50 log`, `grep -i error log` |

## 2 · El orden del diagnóstico

1. ¿Qué cambió? (antes funcionaba: ¿qué tocaste?)
2. ¿Cuándo? (versión, hora).
3. ¿Qué dice el error? (literal).
4. ¿Qué recurso? (CPU, memoria, disco, red: los cuatro).
5. Reproduce, aísla, corrige, verifica (parte 120).

## 3 · Los cuatro recursos

- CPU: `top` alto.
- Memoria: `free -m` bajo · 137.
- Disco: `df -h` lleno.
- Red: `curl` lento.
Con uno de los cuatro identificado, el problema se reduce a la mitad.

## 4 · Las trampas

- Mirar el último error, no el primero.
- Reinstalar sin diagnóstico (pierdes la pista).
- Culpar al sistema sin mirar.
- Cambiar cinco cosas a la vez.

## 5 · En esta casa (medido)

- El daemon de Gradle: 2 procesos java vivos, CPU subiendo, sin log → estaba trabajando, no colgado.
- La toolchain: proceso muerto sin EXIT → relanzar idempotente.
- El 137 del build: `dmesg` con oom-kill → memoria.

## 6 · Ejercicio de hoy

Ejecuta los cuatro recursos y anótalos:
1. CPU: ______ 2. Memoria: ______ 3. Disco: ______ 4. Red: ______

---

# La Bandita 173 · Permisos a fondo: quién puede hacer qué

*Cada archivo tiene un dueño y unos permisos; cada app tiene su usuario; cada permiso de Android es una llave. Todo junto explica la mitad de los «no me deja».*

---

## 1 · En el sistema de archivos

`ls -l` muestra `-rwxr-xr-x`: tipo, dueño, grupo, otros (r=leer, w=escribir, x=ejecutar).
- 600: solo el dueño (credenciales).
- 700: solo el dueño, carpeta.
- 644: todos leen.
- 755: ejecutables.
- 777: todos pueden todo (mal).

## 2 · Los usuarios

- `u0_a123`: tu app.
- `shell`: ADB/Shizuku.
- `root`: 0.
- Cada app, su usuario: por eso una no puede leer los datos de otra.

## 3 · Los permisos de Android

Declarados en el manifest y concedidos por ti (Ajustes → Permisos). Un permiso no concedido = una función que falla con un error concreto, no con magia.

## 4 · Las trampas

- Dar 777 «para que funcione».
- Conceder todos los permisos de golpe.
- Confundir dueño con permiso (un fichero de 600 puede ser del sistema y no tuyo).
- Olvidar que el almacenamiento compartido tiene sus reglas (SAF, MediaStore).

## 5 · En esta casa (medido)

- Los tokens: 600 y carpetas 700 (verificado por el portero).
- Un script que escribía en `/tmp` fallaba con permiso: no existía la carpeta (no era permiso del archivo, era ruta).

## 6 · Ejercicio de hoy

```bash
ls -l ~/.bashrc
ls -ld ~/.config
```
1. Permisos de .bashrc: ______ 2. De .config: ______ 3. ¿Hay algo con 777? ______

---

# La Bandita 174 · Root y Shizuku a fondo: el árbol de decisión

*La pregunta más repetida: «¿necesito root?». La respuesta corta: casi nunca; la larga es este árbol.*

---

## 1 · El árbol

1. ¿La tarea se hace en Ajustes? → SÍ: no necesitas nada.
2. ¿Se hace con una app normal? → SÍ: usa esa.
3. ¿Necesitas cambiar ajustes ocultos, congelar apps, leer el sistema? → **Shizuku/ADB** (sin root).
4. ¿Necesitas gestionar el teléfono entero como administrador? → **Dhizuku** (Device Owner).
5. ¿Necesitas escribir `/system`, kernel, montar particiones? → **root** (y entonces sí: garantía fuera, riesgo real).

## 2 · Qué puedes sin root (verificado en esta casa)

Sí: identidad `ro.*`, escalas de animación, densidad, tamaño, refresco, DNS privado, congelar/descongelar, limpiar caché, leer SoC/GPU/apps/pantalla.
No: `/system`, kernel, SELinux, driver OpenGL, Vulkan real, falsificar IMEI/MAC (y prohibido además).

## 3 · Los riesgos, por nivel

- Shizuku: medio (se puede revocar; no sobrevive al reinicio).
- Dhizuku: alto (administra el dispositivo).
- Root: el más alto (todo, y cualquier error afecta todo).

## 4 · Las trampas

- Instalar una app «que pide root» para una tarea de Shizuku.
- Creer que Shizuku es root.
- Usar root para algo que Ajustes hace.
- Dar permisos delegados a apps desconocidas.

## 5 · En esta casa (medido)

- El título de la app no puede decir «root» cuando solo hay Shizuku.
- Una casilla gris explicada («necesita root») es mejor que una que miente.

## 6 · Ejercicio de hoy

Tu tarea de hoy: ______
Paso del árbol al que llegaste: ______
Herramienta que necesitas: ______

---

# La Bandita 175 · Desbloquear el gestor de arranque: lo que se pierde de verdad

*Instalar root casi siempre empieza por desbloquear el bootloader. Esto dice lo que eso implica, sin alarmismo y sin promesas.*

---

## 1 · Qué se hace

- Activar depuración y OEM unlocking.
- `fastboot oem unlock` (borra TODOS los datos del teléfono).
- Instalar lo que quieras (Magisk, Kernelsu…).

## 2 · Qué se pierde (en general)

- La garantía del fabricante (a menudo).
- La verificación de arranque (SafetyNet/Play Integrity): algunas apps (bancos, pagos) dejan de funcionar o requieren más trabajo.
- La actualizaciones OTA a veces.
- Los datos: **todo** se borra al desbloquear.

## 3 · Lo que NO se puede esperar

- Saltarse la verificación de Google con root (algunas apps lo detectan igual).
- Que todo siga funcionando como antes.
- Que sea reversible sin consecuencias (a veces lo es, a veces no).

## 4 · Qué ganas

- Control real: modificar el sistema, quitar apps, cambiar ajustes que no se pueden.
- Riesgo: un error puede dejar el teléfono sin arrancar (soft-brick), recuperable a veces.

## 5 · La alternativa sin root

Para la mayoría de tareas (congelar, ajustes, leer), **Shizuku/ADB** basta: sin borrar datos, sin garantía perdida, y se revoca al reiniciar. Es la recomendación de esta casa.

## 6 · Las trampas

- Desbloquear sin respaldo (se borra todo).
- Seguir un tutorial de otro modelo (cada fabricante distinto).
- Instalar módulos de origen desconocido.

## 7 · Ejercicio de hoy

Pregúntate:
1. ¿Qué tarea necesito hacer? ______
2. ¿Se hace con Shizuku? ______
3. ¿De verdad necesito root? ______
Si la 2 es sí, no desbloquees.

*(No se dan comandos de desbloqueo aquí: no es reversible y depende de tu modelo. Se explica, no se receta.)*

---

# La Bandita 176 · «Mi teléfono va lento»: el diagnóstico completo

*Con todo lo aprendido, el caso completo: cuatro recursos, siete pasos, una conclusión.*

---

## 1 · Paso 1 · Reproducir
¿Cuándo va lento? Al abrir una app, al descargar, siempre. Con el caso, se puede medir.

## 2 · Paso 2 · Los cuatro recursos

```bash
free -m | head -2                  # memoria
df -h "$HOME" | tail -1            # disco
top -n 1 -b | head -12             # CPU
curl -s -o /dev/null -w '%{time_total}\n' https://example.com   # red
```

| Si falla… | Causa probable | Arreglo |
|---|---|---|
| memoria baja | muchas apps abiertas / fuga | cerrar apps, actualizar, reportar |
| disco lleno | caché, descargas, clones | limpiar (con lista), mover a /var/tmp |
| CPU alta | una app en bucle / compilación | ver qué proceso, parar o esperar |
| red lenta | DNS, servidor, datos | parte 170 |

## 3 · Paso 3 · Aislar
- ¿Con otra app? → es la app.
- ¿Con otra red? → es la red.
- ¿Tras reiniciar? → memoria o fuga.

## 4 · Paso 4 · Un cambio, una medida
Cambia UNA cosa y vuelve a medir. Si mejoró, se queda; si no, se deshace.

## 5 · Paso 5 · La conclusión
«Va lento al abrir AniZen con la biblioteca de 5.000 entradas; CPU de main alta; reproduce con 5.000 y no con 100 → probablemente consultas sin índice.»

## 6 · Paso 6 · Reportar (si es una app)
Con la conclusión, la versión y los números.

## 7 · Paso 7 · Verificar
Tras el cambio: los cuatro recursos otra vez. Antes/después.

---

## 8 · Los falsos culpables (medidos en esta casa)

- «El teléfono es viejo» → a veces es una caché de 483 MB.
- «La app se cuelga» → era el candado de Flutter (otros procesos).
- «No hay memoria» → había 750 MB; el proceso pedía 4 GB.
- «La red no va» → era DNS o un backtick pegado a la URL.

## 9 · Ejercicio de hoy

Haz los siete pasos con tu teléfono lento (o con una app lenta) y escribe la conclusión en una frase.

---

# La Bandita 177 · Logcat para humanos: tres comandos y cuatro errores

*El registro del sistema es la caja negra del teléfono. No hay que ser programador para leer lo importante: hay que saber filtrar.*

---

## 1 · Tres comandos

```bash
adb logcat -d | tail -100                    # lo último, una vez
adb logcat -d *:E | tail -50                 # solo errores
adb logcat -d -s AndroidRuntime:E            # crashes de apps
```

- `-d`: volcar y salir (no quedarse en vivo).
- `*:E`: solo nivel Error.
- `-s TAG`: filtrar por etiqueta.

## 2 · Los cuatro errores que más verás

1. **FATAL EXCEPTION** (AndroidRuntime): la app murió. Debajo: el tipo y la línea.
2. **OutOfMemoryError**: memoria (parte 168).
3. **ANR** (Application Not Responding): el hilo principal tardó más de 5 s.
4. **Low Memory Killer / killed**: el sistema mató la app. Busca `kill` o el pid.

## 3 · Cómo leer un bloque

```
E/AndroidRuntime: FATAL EXCEPTION: main
  Process: app.anizen, PID: 12345
  java.lang.IllegalStateException: ...
    at eu.kanade.x.y(Z.kt:42)
```

- La primera línea: qué app y tipo.
- `Caused by`: la causa real.
- `at …`: la línea. La primera de TU app (no androidx.*) es la pista.

## 4 · Las trampas

- Buscar en 100.000 líneas sin filtro.
- Pegar todo el log en un issue (pega las 10 relevantes).
- Datos personales en el log (límpialo).
- Confundir warnings con errores.

## 5 · En esta casa (medido)

- El OOM del respaldo se vio en el trace: `ProtobufDecoder.populateCache`.
- El 137 del build no tiene trace: se vio en `dmesg` (oom-kill).
- El daemon de Gradle: 2 procesos java + CPU subiendo → trabajaba, no colgaba.

## 6 · Ejercicio de hoy

```bash
adb logcat -d *:E | tail -20
```
1. ¿Cuántos errores? ______ 2. ¿De qué app? ______ 3. ¿El primero o el último es la causa? ______

## 7 · Filtros que valen (y por qué)

- Por proceso: `adb logcat -d --pid=$(pidof app.anizen)` — todo lo de esa app y nada del resto.
- Por tiempo: `adb logcat -d -T '12-15 10:00:00.000'` — desde una hora, para un fallo de esa hora.
- Por crash: `adb logcat -d -b crash` — el búfer de crashes del sistema.
- Por gravedad: `*:E` errores · `*:W` avisos · `*:F` fatales.

La regla del filtro: empieza ancho (todo), luego estrecha (una app, una hora, un nivel). Al revés te pierdes justo la causa por no saber filtrar.

## 8 · El log sin adb (en el propio teléfono)

- Ajustes → Sistema → Informe de errores / Registro de depuración (cada fabricante lo llama distinto).
- En las apps: Ajustes → Diagnóstico → compartir logs (es lo que los issues piden).
- En Termux: `logcat` si el paquete lo permite, o `dumpsys` para ver el estado de un servicio.
- Y la regla que casi nadie cumple: **leer el log ANTES de reinstalar**. Reinstalar borra la pista y el fallo vuelve sin su causa.

Con esto ya sabes: filtrar, leer el bloque, encontrar la línea y distinguir el error del aviso. El log deja de dar miedo y empieza a dar respuestas.

## 9 · Resumen en una línea

Filtra por app, por hora o por nivel; lee el primer error y su «Caused by»; y no reinstales antes de leerlo, porque el log es la única caja negra que tienes y la tiras al reinstalar. Y si vas a reportar: pega el bloque (10 líneas), tu versión de la app y de Android, y los pasos exactos; con eso el mantenedor puede reproducirlo sin adivinar nada.

Y siempre con la fecha del corte al lado.

---

## ❓ Preguntas frecuentes

**1 · ¿Por qué un APK de PC no corre en el teléfono?**
Porque es otro sistema y otra arquitectura: se mide con `file` (x86-64 vs aarch64) y se declara.

**2 · ¿Qué es el código 137?**
La señal con la que el sistema mata un proceso (normalmente por memoria). Es un dato, no una maldición.

**3 · ¿Borrar caché borra mi biblioteca?**
No: la biblioteca está en datos, no en caché. Pero «borrar datos» sí la borra.

**4 · ¿La VPN arregla la red lenta?**
No: cambia por dónde sale. La lentitud se mide (ping, curl) antes de culpar.

**5 · ¿Por qué se calienta al compilar?**
Trabajo intenso de CPU sostenido: es normal; se mitiga con pantalla apagada/hilado limitado.

**6 · ¿Qué partición no debo tocar?**
Las del sistema (`/system`, `/vendor`, `/boot`): sin root no se puede, y con root se puede romper.

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-15, medida con `wc -m` en cada parte.
- Los comandos que enseña (`file`, `free`, `df`, `getprop`, `dumpsys`) existen en este entorno (medido en la toolchain).
- Se valida con `validar_publicacion.py` en cada pasada.

## ⚖️ Veredicto

- **Afirmable**: lo que se mide (arquitecturas, memoria, código 137) con su comando.
- **Hipótesis**: que la explicación sirva a un lector nuevo.
- **No se sabe**: cuántos la leen; no se promete.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan las partes de batería, red y diagnóstico.
- No se ha probado en otros aparatos.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://developer.android.com (documentación oficial de Android)
- https://github.com/antigem/antigem (la casa)

---

—¿Y por qué se cierra sola?
—Casi siempre: la memoria. Se mide y se dice.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: entender el sistema es dejar de culpar al teléfono.

---

**Nota del corte (15-dic):** undécima publicación, abierta; crece hasta el rango de la casa.
