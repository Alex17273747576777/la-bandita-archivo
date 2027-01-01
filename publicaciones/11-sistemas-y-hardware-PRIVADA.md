# Publicación 11 · Sistemas y hardware: lo que tu teléfono hace por dentro

⏱️ Tiempo estimado de lectura atenta: 43–46 minutos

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
curl -sI example.com | head -1  # ¿responde el servidor?
curl -s -o /dev/null -w '%{time_total}\n' example.com  # ¿cuánto tarda?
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
curl -I --max-time 20 example.com   # con proxy
curl -I --noproxy '*' --max-time 20 example.com   # sin proxy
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
curl -s -o /dev/null -w '%{time_total}\n' example.com   # red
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

# La Bandita 178 · Modo avión, ahorro de batería y qué apagan de verdad

*Tres interruptores que casi nadie entiende: qué corta el modo avión, qué hace el ahorro de batería y por qué una descarga «se para» cuando la pantalla se apaga.*

---

## 1 · Modo avión

- Apaga: radio celular (datos móviles), Bluetooth, Wi-Fi (según sistema).
- No apaga: pantalla, apps en curso, GPS a veces (según app).
- Uso legítimo: vuelos, para ahorrar, para «desatascar» la red (encender y apagar arregla más de lo que parece).

## 2 · Ahorro de batería

- Retrasa trabajos de fondo, reduce CPU en reposo, limita notificaciones.
- Efecto medido habitual: las apps que descargan en segundo plano **se pausan** (no es un bug: es el ahorro).
- Excepción por app: «sin restricciones» (se gasta más, pero termina).

## 3 · Optimización del fabricante

TECNO, Xiaomi, Samsung… cada uno con su capa que «gestiona» apps.
- Síntoma: la descarga se corta con la pantalla apagada.
- Arreglo: ajustes de la app → batería → sin restricciones; y quitar la app de la lista de «optimizadas».

## 4 · Qué medir

```bash
dumpsys deviceidle | head -5      # estado del doze
dumpsys batterystats | head -20  # consumo
```
O Ajustes → Batería → Uso por app (lo que gasta).

## 5 · Las trampas

- «Ahorradores» que matan tus tareas a mitad.
- Confundir ahorro con avería.
- Dejar el GPS abierto toda la noche.
- Confiar en que «se actualizará sola» con ahorro extremo.

## 6 · En esta casa (medido)

- Los procesos largos de este taller se relanzan (idempotentes) porque el entorno los termina; es el mismo principio que el ahorro agresivo.
- Los builds con pantalla apagada rinden más (no hay pantalla que gaste).

## 7 · Ejercicio de hoy

1. ¿Tienes ahorro de batería activo? ______
2. ¿Alguna app con «sin restricciones»? ______
3. ¿Una descarga que se cortó al apagar la pantalla? ______
Si la 3 tiene nombre de app, ya sabes qué excepción añadir.

---

# La Bandita 179 · Capturas y grabación: formatos, peso y privacidad

*Una captura de pantalla parece inocente: puede contener tu correo, tu nombre, un token. Y pesa más de lo que crees.*

---

## 1 · Formatos

| Formato | Para qué | Peso típico |
|---|---|---|
| PNG | capturas (texto nítido) | medio-alto, sin pérdida |
| JPG | fotos | menor, con pérdida |
| WebP | capturas modernas | menor que PNG |
| MP4/H.264 | grabación de pantalla | alto |
| GIF | clips cortos | muy alto |

Regla: captura → PNG/WebP; grabación → MP4.

## 2 · Lo que puede llevar una captura sin que lo veas

- La barra de estado (hora, batería, notificaciones).
- Tu nombre de cuenta o correo.
- Un token en un campo de texto.
- Metadatos (algunos formatos llevan fecha y dispositivo).

Antes de compartir: recorta la barra y tapa lo sensible.

## 3 · Cómo tapar (sin depender de apps raras)

- Editor de fotos del sistema: recortar y pixelar.
- En terminal: `magick` (ImageMagick) para recortar; si no, el editor de la galería.
- Nunca: subrayar con un color transparente (el texto de debajo se puede recuperar).

## 4 · Peso: cómo reducirlo

```bash
magick captura.png -resize 50% captura-small.png
ffmpeg -i grabacion.mp4 -crf 28 grabacion-small.mp4
```

Para una captura de texto, no reduzcas la resolución: corta el área útil.

## 5 · La grabación de pantalla y la batería

Grabar consume CPU y batería: para clips cortos y con la pantalla al mínimo. Un video de 5 min en 1080p puede pesar 200 MB.

## 6 · Las trampas

- Subir una captura con tu correo visible.
- Grabar con notificaciones privadas saliendo.
- Guardar capturas de todo (llenan el almacenamiento).
- Compartir el GIF de 20 MB cuando un MP4 de 2 MB hacía lo mismo.

## 7 · En esta casa (medido)

- Los tokens nunca se imprimen; las capturas de logs se limpian antes de publicarse.
- Un zip de respaldo de 92 MB se generó y verificó (unzip -t) antes de guardarlo.

## 8 · Ejercicio de hoy

Haz una captura y pásala por tres preguntas:
1. ¿Se ve algo personal? ______
2. ¿Pesa más de 1 MB? ______
3. ¿La compartirías tal cual? ______
Si la 1 o la 3 son «no sé», recorta antes.

---

# La Bandita 180 · SoC, CPU, GPU, NPU: el hardware en palabras

*Cuando lees «Snapdragon», «Helio», «Tensor»: qué es cada sigla y por qué importa para lo que haces (no para lo que te venden).

---

## 1 · Las piezas

- **SoC** (System on Chip): el cerebro completo en un chip: CPU + GPU + memoria + módem + cámara… Casi todo.
- **CPU**: los núcleos que ejecutan el código (4, 6, 8…), unos potentes y otros económicos.
- **GPU**: dibuja la pantalla y procesa imágenes en paralelo.
- **NPU**: acelerador de IA (si lo tiene).
- **RAM**: la memoria de trabajo (aparte o dentro del SoC, según).
- **UFS/eMMC**: el almacenamiento.

## 2 · Lo que se lee en Ajustes

`getprop ro.soc.manufacturer`, `ro.soc.model`, `ro.product.cpu.abi` (`arm64-v8a`), `ro.board.platform`.

Eso dice qué hay de verdad, mejor que la caja del teléfono.

## 3 · Qué importa para ti

- **Compatibilidad**: arm64-v8a (casi todo), x86_64 (emuladores).
- **Memoria**: el límite del heap por app importa más que los GB totales.
- **GPU**: para juegos pesados y shaders (Anime4K).
- **CPU**: para compilar y emular.

## 4 · Las trampas

- Comparar por número de núcleos (no dice la velocidad).
- GHz como única medida.
- «IA» en la caja sin NPU real.
- Creer que más RAM = más rápido si el sistema no la gestiona.

## 5 · En esta casa (medido)

- `uname -m` → aarch64; `getprop ro.product.cpu.abi` → arm64-v8a.
- Los binarios oficiales del SDK son x86-64 y no ejecutan aquí (medido con `file`).

## 6 · Ejercicio de hoy

```bash
getprop ro.soc.manufacturer; getprop ro.soc.model; getprop ro.product.cpu.abi; uname -m
```
1. SoC: ______ 2. ABI: ______ 3. Arquitectura: ______

---

# La Bandita 181 · Almacenamiento externo: SD y USB OTG

*Cómo guardar fuera del teléfono sin perder nada, con las trampas de cada tipo.*

---

## 1 · Tipos

- **microSD**: interna-externa, fija (algunos teléfonos).
- **USB OTG**: un pendrive conectado por cable.
- **Almacenamiento adoptable**: la SD pasa a ser parte del sistema (se cifra y no se saca fácil).

## 2 · Qué usar para qué

| Uso | Mejor |
|---|---|
| Copia de seguridad | USB OTG o nube |
| Fotos y media | microSD |
| Apps instaladas | interna (no SD) |
| Archivos gigantes (clones) | SD/OTG |

Regla: las apps y sus bases de datos, en la interna; los archivos, donde quieras.

## 3 · Cómo se monta (Android moderno)

- OTG: conecta → aparece en Ajustes → Almacenamiento → USB (a veces hay que activar OTG en los ajustes).
- SD: aparece como almacenamiento portátil; las apps acceden con el selector SAF (parte 73).

## 4 · Las trampas

- Sacar la SD sin expulsar: corrupción.
- Instalar apps en SD: lentitud y fallos.
- Almacenamiento adoptable: si la SD muere, mueren los datos.
- Copia en la misma SD que el teléfono: si se pierde el teléfono, se pierde la copia (regla 3-2-1, parte 11).

## 5 · En esta casa (medido)

- El respaldo del archivo (92 MB, 19.289 entradas) está en `$HOME/respaldos`, verificado; una segunda copia en otro soporte sería lo ideal (regla pendiente, declarada).
- Los clones grandes van a `/var/tmp` y se borran: lo permanente es el catálogo.

## 6 · Ejercicio de hoy

1. ¿Tienes SD? Capacidad: ______
2. ¿Qué guardas ahí? ______
3. ¿Tus respaldos están en dos soportes distintos? ______
Si la 3 es «no», ya sabes la tarea de hoy.

---

# La Bandita 182 · Pantalla: refresco, brillo y por qué a veces parpadea

*La pantalla es lo que más gasta y lo que más se nota. Tres conceptos concretos.*

---

## 1 · Refresco (Hz)

- 60 Hz = 60 imágenes por segundo; 90, 120, 144 más suaves.
- Más Hz = más batería.
- Para leer, 60 basta; para desplazarse, se nota.

Comando de estado (si el sistema expone): `dumpsys display | grep -i fps | head -2`.

## 2 · Brillo

- Automático: usa el sensor de luz (lee el entorno).
- Manual: fijo.
- Brillo alto = calor y batería.

## 3 · Por qué parpadea

- **PWM**: muchas pantallas ajustan brillo encendiendo/apagando rápido; a brillo bajo, más perceptible para algunas personas.
- Modo oscuro + brillo bajo: a veces empeora.
- Solución: subir brillo, modo lectura, o ajustar frecuencia si el sistema lo permite.

## 4 · Calor y quemado (burn-in)

Las OLED pueden retener imágenes fijas mucho tiempo (teclado, barra de estado). Mitigación: menos brillo, más variación de contenido.

## 5 · Las trampas

- Forzar 120 Hz siempre (batería).
- Modo oscuro extremo con texto gris (contraste bajo: el texto ilegible es un fallo de accesibilidad).
- Brillo automático que salta en la oscuridad.

## 6 · En esta casa (medido)

- El texto se diseña con contraste AA (4,5:1) porque hay gente que sufre con los grises bajos.
- Una tabla de 256 MB de memoria está limitada por la pantalla: 1.440×3.120 a RGBA son 18 MB por imagen.

## 7 · Ejercicio de hoy

1. Tus Hz actuales: ______
2. Brillo automático: sí/no
3. ¿Te parpadea a brillo bajo? ______
Si la 3 es sí, prueba subir el brillo un punto: es la prueba barata.

---

# La Bandita 183 · Los sensores: qué mide cada uno y quién los usa

*Tu teléfono percibe el mundo con una docena de sensores. Saber qué mide cada uno explica por qué la pantalla gira, por qué se apaga al llamar, o por qué una app te pide «actividad física».*

---

## 1 · La tabla

| Sensor | Mide | Quién lo usa |
|---|---|---|
| Acelerómetro | movimiento | rotación de pantalla, podómetros, juegos |
| Giroscopio | rotación | juegos, realidad aumentada, estabilización |
| Magnetómetro | campo magnético | brújula |
| Luz | luminosidad | brillo automático |
| Proximidad | algo cerca | apaga la pantalla al llamar |
| Gravedad | orientación | rotación |
| Barómetro | presión (altitud) | algunos GPS |
| Huella | tu dedo | desbloqueo |
| Ritmo cardíaco | pulso (algunos) | salud |
| NFC | etiquetas/pagos | pagos, tarjetas |
| GPS/GNSS | posición | mapas; solo con permiso |
| Micrófono/cámara | audio/imagen | apps con permiso |

## 2 · Verlos

```bash
dumpsys sensorservice | head -20
```

Lista los sensores del teléfono de verdad (no los de la caja).

## 3 · Permisos y sensores

Una app sin cámara no puede usar la cámara; sin ubicación, no el GPS. Los permisos son las llaves de los sensores (parte 173).

## 4 · Las trampas

- Una app de linterna con acelerómetro: sospecha (¿para qué?).
- Podómetro que pide ubicación: a veces innecesario.
- Sensor de proximidad sucio: la pantalla queda negra al llamar.
- Brújula rara por imán cerca (funda).

## 5 · En esta casa (medido)

- La regla: un permiso solo si se entiende para qué.
- Los sensores del taller: los expone el sistema con `dumpsys`, no la memoria.

## 6 · Ejercicio de hoy

`dumpsys sensorservice | head -20` y anota:
1. ¿Tienes brújula? ______ 2. ¿Barómetro? ______ 3. ¿Algún sensor raro? ______

---

# La Bandita 184 · Bluetooth y NFC: usos y riesgos

*Dos radios cortas que casi todos llevan encendidas. Qué hacen, qué pueden y cómo usarlas sin sustos.*

---

## 1 · Bluetooth

- Alcance: metros. Para auriculares, mandos, transferencia.
- Emparejar = confiar: un dispositivo emparejado puede volver.
- Riesgo real: emparejar algo ajeno sin mirar; dejar el Bluetooth visible siempre.

Buenas costumbres:
- Apaga el Bluetooth cuando no lo uses.
- No emparejes en la calle.
- Olvida dispositivos viejos (Ajustes → Bluetooth → olvidar).

## 2 · NFC

- Alcance: centímetros. Para pagos, tarjetas, etiquetas.
- Solo actúa al acercar: menos riesgo de lejos.
- Riesgo real: pagar o abrir un enlace de una etiqueta desconocida (una etiqueta NFC puede abrir una web).
- Buenas: desactívalo si no pagas; mira qué abre antes de confirmar.

## 3 · Las trampas

- Emparejar audífonos baratos con app que pide permisos raros.
- NFC activo con etiquetas pegadas en sitios públicos.
- Confiar en el nombre del dispositivo (se puede falsificar).

## 4 · En esta casa (medido)

- Los permisos de Bluetooth/NFC aparecen en el manifest (AniZen: 23 declaraciones `uses-permission` en el manifest upstream consultado el 2026-12-31; se leen una a una).
- La regla de privacidad: no se comparte lo que no se entiende.

## 5 · Ejercicio de hoy

1. ¿Bluetooth encendido ahora? ______ ¿Cuántos dispositivos emparejados? ______
2. ¿NFC activo? ______ ¿Lo usas hoy? ______
Apaga lo que no uses: es gratis.

---

# La Bandita 185 · GPS: cómo te encuentra y qué comparte

*La ubicación es el dato más delicado del teléfono. Entender cómo se calcula ayuda a decidir cuándo darla.*

---

## 1 · Cómo se calcula

- **GNSS** (GPS, Galileo, GLONASS, BeiDou): satélites; preciso al aire libre; gasta batería.
- **Wi-Fi y torres**: por las redes cercanas; rápido; funciona dentro de casa.
- **Sensores**: acelerómetro/giroscopio para saber hacia dónde vas.

El sistema combina los tres: por eso el «GPS» funciona también sin cielo abierto.

## 2 · Tres permisos, no uno

- Aproximada (ciudad) vs precisa (metros).
- Solo mientras uso vs siempre (peligro: en segundo plano).
- Historial de ubicación (Google): se puede borrar.

## 3 · Qué comparte cada app

- Una app de mapas: tu posición para darte indicaciones (mientras la usas).
- Una app de manga: **no necesita ubicación** (si la pide, sospecha).
- Una red social: puede guardar historial (evítalo).

## 4 · Cómo revisarlo

Ajustes → Ubicación → permisos de apps; y el icono de GPS cuando alguna app lo usa.

## 5 · Las trampas

- Dar «siempre» para algo que solo se usa a ratos.
- Dejar la ubicación activa globalmente para una sola app.
- Publicar capturas con la ubicación visible.

## 6 · En esta casa (medido)

- Regla: un permiso solo si se entiende. Una app de lectura no necesita ubicación.
- En los APKs se ve con `aapt dump permissions` antes de instalar.

## 7 · Ejercicio de hoy

Ajustes → Ubicación:
1. ¿Quién tiene ubicación ahora? ______
2. ¿Alguna app de lectura? ______ (si sí: por qué)
3. Cambia una a «solo mientras uso»: hecho ______

---

# La Bandita 186 · El kernel: por qué tu teléfono no se toca ahí

*Linux está dentro de Android, pero el kernel de tu teléfono es de tu fabricante. Esta parte explica qué es y por qué «tocar el kernel» es el final del camino, no el principio.*

---

## 1 · Qué es

El kernel es el núcleo: habla con el hardware (memoria, discos, red, batería) y da servicios a las apps. Todo pasa por él.

## 2 · Qué puedes y qué no

- Read-only: `uname -r` (versión), `cat /proc/version`.
- No: escribir en él sin root y sin conocimientos (un error = no arranca).
- Con root: módulos (Magisk/KernelSU), kernels personalizados; riesgo alto y garantía fuera.

## 3 · Por qué se evita

- Un kernel mal cargado deja el teléfono inservible (brick) o inestable.
- Las actualizaciones del fabricante se rompen.
- Las funciones de seguridad (verificación de arranque) se alteran.

## 4 · Qué hacer en su lugar

- Usar los ajustes que el sistema expone (densidad, animaciones, DNS).
- Usar Shizuku/ADB para lo que no necesita kernel.
- Reportar un bug de kernel al fabricante con el log.

## 5 · La tabla rápida

| Quiero… | ¿Necesita kernel? |
|---|---|
| cambiar animaciones | no (settings) |
| congelar apps | no (Shizuku) |
| leer sensores | no (dumpsys) |
| overclock | sí (root, kernel) |
| gobernadores de CPU | a veces (root) |

## 6 · En esta casa (medido)

- `uname -r` en el contenedor Ubuntu: 6.17.0-PRoot-Distro (kernel del host Android, contenedor encima).
- En Termux: el kernel del teléfono, que no se toca.

## 7 · Ejercicio de hoy

```bash
uname -r; cat /proc/version | cut -c1-80
```
1. Kernel: ______ 2. ¿Qué NO tocarías sin saber?: ______

---

# La Bandita 187 · Android por dentro: las capas que explican los comportamiento

*Cuando algo se cuelga, saber las capas ayuda a saber dónde mirar: ¿el sistema, la app o el hardware?*

---

## 1 · Las capas, de abajo arriba

1. **Hardware**: el teléfono.
2. **Kernel** (Linux): habla con el hardware.
3. **HAL** (drivers): piezas que el sistema usa.
4. **Servicios del sistema** (`system_server`): el gestor que sostiene Android (paquetes, actividad, ventanas, batería).
5. **Runtime** (ART): ejecuta el código de las apps.
6. **Apps** (tu lector, tus ajustes).

Cuando una app «se cuelga»: puede ser la app (5→6), el sistema (4) o el hardware (1-2).

## 2 · Cómo distinguirlo

- Se cuelga solo una app → capa 6.
- Se cuelga el sistema (la pantalla de inicio) → capa 4.
- Se reinicia el teléfono → capa 1-2 (hardware/kernel).

## 3 · Los nombres que verás en logs

- `ActivityManager`, `PackageManager`, `WindowManager`: servicios del sistema.
- `zygote`: el que crea los procesos de apps.
- `ART`: compilador/intérprete.
- `dmesg`: el kernel.

## 4 · En esta casa (medido)

- El 137: el sistema mató el proceso (capa 4 con kernel) → memoria.
- El daemon de Gradle que no arranca en el sandbox: una capa de virtualización del entorno, no el proyecto.
- Flutter «colgado»: contención del candado (procesos), no la app.

## 5 · Las trampas

- Culpar a la app de un fallo del sistema (o al revés).
- Reinstalar cuando el problema es de memoria.
- Ignorar `dmesg` en un crash del proceso.

## 6 · Ejercicio de hoy

La próxima vez que algo falle, clasifícalo:
1. Solo una app / el sistema / se reinicia: ______
2. Capa probable: ______
3. Dónde mirarías (logcat, dmesg, Ajustes): ______

---

# La Bandita 188 · APK instalable, módulo y extensión: no son lo mismo

*Tres cosas que se confunden y que se instalan distinto. La tabla lo aclara.*

---

## 1 · La tabla

| Cosa | Qué es | Cómo se instala | Ejemplo |
|---|---|---|---|
| App (APK) | programa completo | instalador de Android | tu lector |
| Extensión (APK/JAR) | fuente extra para una app | dentro de la app | extensiones de manga |
| Módulo (zip) | parche del sistema | Magisk/KernelSU (root) | un módulo de Magisk |
| Plugin de la casa | herramienta dentro de otra app | su sistema (MCP) | los conectores |

## 2 · Por qué importa

- Un módulo NO se instala como APK (Magisk lo flashea).
- Una extensión NO se abre sola: la usa su app.
- Una app normal tampoco se flashea.
- Instalar el tipo equivocado puede no hacer nada o romper.

## 3 · Cómo reconocerlos

```bash
file cosa.zip      # módulo: a menudo zip con META-INF/com/google/android/update-binary
unzip -l cosa.apk | head  # APK: AndroidManifest.xml y classes.dex
```
Un APK es un zip con `AndroidManifest.xml`; un módulo es un zip con scripts de instalación.

## 4 · Las trampas

- Instalar un módulo sin root (no hace nada, o error).
- Meter un APK en Magisk (falla).
- Extensiones de otra app (cada app su sistema).
- Plugins creídos apps.

## 5 · En esta casa (medido)

- Las extensiones de ShinKu y AniZen son APKs que se instalan dentro de la app.
- Los conectores MCP (los de este entorno) no son APKs: son herramientas de la app.
- El módulo de la mascota: es un pack de una app, no un APK instalable.

## 6 · Ejercicio de hoy

Mira un archivo que tengas descargado:
1. Nombre: ______
2. ¿Qué es (app/extensión/módulo)? ______
3. Cómo lo reconoces (comando): ______

---

# La Bandita 189 · Notificaciones: por qué a veces no llegan

*«No me avisa» es de las quejas más comunes. Casi siempre es una capa encima de otra (permiso, ahorro, canal, app). Esto las separa.*

---

## 1 · La cadena de una notificación

1. La app quiere avisar.
2. Necesita permiso (`POST_NOTIFICATIONS` en Android 13+).
3. El sistema decide si la muestra (canal, prioridad, doze).
4. El fabricante puede filtrarla (ahorro agresivo).
5. La ves (o no).

Si falla cualquier eslabón, no llega. Se comprueba de abajo arriba:

## 2 · La lista de comprobación

- [ ] Permiso de notificaciones concedido (Ajustes → Apps → [app] → Notificaciones).
- [ ] El canal de la app no está silenciado (cada tipo tiene su canal).
- [ ] La app no está «restringida» por ahorro de batería.
- [ ] No está en modo «no molestar» o en un perfil de silencio.
- [ ] La app tiene trabajo en segundo plano permitido (parte 54).
- [ ] La app tiene la función activada (a veces es un ajuste dentro).

## 3 · Los canales (Android 8+)

Cada app separa sus avisos en canales (descargas, capítulos nuevos, errores). Se puede silenciar uno sin los demás: por eso «unas sí y otras no».

## 4 · En esta casa (medido)

- Los procesos de fondo no sobreviven entre turnos: la notificación de una tarea larga no garantiza el proceso.
- El workflow diario de GitHub Actions existe justo para funcionar sin que nadie esté delante.

## 5 · Ejercicio de hoy

Ajustes → Apps → tu lector → Notificaciones:
1. Permiso: ______ 2. Canales y su estado: ______ 3. Restricción de batería: ______

---

# La Bandita 190 · Los comandos del sistema que valen oro

*Cinco familias de comandos que sirven para todo (sin root, desde ADB o Shizuku). Con ellos se diagnostica la mitad de los problemas.*

---

## 1 · `getprop` · lo que el teléfono declara

```bash
getprop ro.product.model
getprop ro.build.version.release
getprop ro.product.cpu.abi
```
Cuando una app dice «dispositivo no compatible», aquí se ve la verdad.

## 2 · `dumpsys` · el estado de cada servicio

```bash
dumpsys meminfo <paquete> | head -12
dumpsys battery
dumpsys package <paquete> | grep -i version
dumpsys deviceidle | head -5
```
Es el monitor del sistema: memoria, batería, versión de la app, doze.

## 3 · `pm` · paquetes

```bash
pm list packages | wc -l
pm list packages -d          # deshabilitadas
pm disable-user <paquete>     # congelar (reversible: pm enable)
pm uninstall -k --user 0 <paquete>   # quitar para tu usuario
cmd package install-existing <paquete>  # devolverla
```

## 4 · `am` · actividades

```bash
am start -n paquete/.Actividad    # abrir
am force-stop <paquete>          # cerrar de verdad
```

## 5 · `settings` y `wm` · ajustes

```bash
settings get global window_animation_scale
settings put global window_animation_scale 0.5
wm density        # y wm density reset
wm size
```

## 6 · Las trampas

- `pm uninstall` sin saber reinstalar: apunta el comando de vuelta.
- `settings put` sin anotar el valor original.
- Usar comandos sin entender qué cambian.

## 7 · En esta casa (medido)

- Al corte del 2026-12-31, AniZen declara 23 permisos en el manifest; la búsqueda de issues abiertos de ShinKu devuelve 13 (sin PR).
- El estado vivo de la cuenta: 13 repos, cabezas y fecha.

## 8 · Ejercicio de hoy

```bash
getprop ro.product.model; dumpsys battery | head -3; pm list packages | wc -l
```
1. Modelo: ______ 2. Batería: ______ 3. Paquetes: ______

---

# La Bandita 191 · Antes y después de un apagón (checklist)

*Los apagones son frecuentes en esta casa. El trabajo no se pierde si se prepara antes y se reanuda después, en tres minutos.*

---

## 1 · Antes (30 segundos)

- Guarda lo abierto (los editores pierden lo no guardado).
- Los trabajos largos: dejarlos en ficheros, no en memoria (logs, salidas).
- Si un proceso debe sobrevivir: `setsid nohup ... &` y que escriba en disco.

## 2 · Después (3 minutos)

1. Comprobar carga: `uptime` (¿se reinició?).
2. Comprobar procesos: `ps -ef | grep ...` (lo que corriendo quedó).
3. Comprobar temporales: `ls $TMPDIR` y `/var/tmp` (a veces se borran).
4. `bash herramientas/retomar.sh` (entorno + publicaciones en paralelo + checkpoint).
5. Relanzar lo pendiente (idempotente: apt, espejo, descargas).
6. Leer el log del último trabajo: ¿terminó? ¿EXIT?

## 3 · La regla de oro

Si no está en disco, no existe. Todo lo importante: fichero, commit o push.

## 4 · En esta casa (medido)

- La toolchain apt se interrumpió 5 veces sin EXIT; al final, con `setsid`, EXIT=0.
- `retomar.sh` valida el entorno y las publicaciones en paralelo y deja `~/.taller-checkpoint.json`.
- Un clon de la-bandita se truncó por timeout y se detectó por tamaño: el apagón de la red también cuenta.

## 5 · Ejercicio de hoy

Escribe tu propio checklist de apagón en tres líneas:
1. Antes: ______
2. Al volver: ______
3. Lo que nunca se hace: ______

## 6 · El apagón largo (horas)

Si vuelves después de horas, el orden cambia un poco:

1. **No relances todo a la vez**: primero el entorno (`retomar.sh`), después una tarea.
2. **Comprueba la caché**: las descargas a medias se reanudan con `-C -` (curl) o se rehacen (si no lo soportan).
3. **Lee el log del último trabajo** antes de relanzarlo: puede haber terminado justo antes del corte.
4. **Borra lo que quedó a medias** si no es reanudable (un zip truncado es peor que ninguno).
5. **Anota en la bitácora** qué se interrumpió y qué se relanzó: la próxima sesión lo agradecerá.

La regla que resume todo: idempotente siempre que se pueda; y si no se puede, verificar antes de repetir.

## 7 · El apagón de la red (no de la luz)

No es solo la electricidad: la red también se cae. Cuando `git`, `gh` o una descarga fallen con «reset», «timeout» o «busy», aplica lo mismo: no es tu culpa, se reintenta con calma, se declara el intento y se comprueba con una llamada pequeña (`gh api rate_limit`) antes de relanzar lo grande. La paciencia con reintento medido es la que acabó con la toolchain en EXIT=0 tras cinco intentos; la que se rinde al primero no llega nunca.

Y una última: si al volver algo no cuadra y no sabes por qué, no toques nada todavía. Mide primero (parte 172), y el apagón dejará de dar miedo: será solo otra cosa que se comprueba.

Con eso, un apagón se vuelve un trámite: guardar, volver, medir, relanzar.

Ese es el método, y el resto es práctica.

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

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 🧬 **arquitectura o genealogía** · 1 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 💽 **disco o datos** · 1 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 🧠 **memoria o razonamiento** · 1 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 🔋 **batería** · 1 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 🌐 **red o internet** · 1 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 🕵️ **diagnóstico o investigación** · 1 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 11 · Sistemas y hardware: lo que tu te
- 🧾 **constancia o recibo** · 1 vez/veces · primera vez en: 🧾 Lo que se probó
- ⚖️ **veredicto** · 1 vez/veces · primera vez en: ⚖️ Veredicto
- 🕳️ **hueco declarado** · 1 vez/veces · primera vez en: 🕳️ Huecos declarados
- 🔁 **actualización o repetición** · 1 vez/veces · primera vez en: 🔁 Actualización

Este índice se genera del texto de la pieza (`anotar_emojis.py`): no se copia de otra lista.


**Nota de la versión privada (15-dic):** 1 enlace(s) se citan por nombre por no ser fuente oficial; la lista completa está en la versión pública.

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
