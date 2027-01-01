# Publicación 07 · Shizuku y OmniShizuku: el puente sin root, medido hoy

⏱️ Tiempo estimado de lectura atenta: 42–45 minutos

La Bandita · 31 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🌱 La semilla: qué es Shizuku
├── 🌐 La familia, medida hoy
├── 🏪 La ficha de hoy: OmniShizuku
├── 🛠️ El tutorial, paso a paso
├── 📚 La lista del vecino
├── 🔍 Cómo se verificó
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La re-verificación y ampliación de la pieza sobre la utilidad que habla con Shizuku: el puente que presta permisos de sistema a otras apps sin root. Todo re-medido el 31-dic-2026 contra la API oficial.

**Qué se verifica aquí.** Las cifras de cada repo de la familia (Shizuku original, el fork, Dhizuku, OmniShizuku y la lista curada), su licencia leída del árbol, y su actividad de hoy. Dos datos cambiaron desde la pieza vieja y se declaran.

**Qué se aprende.** Qué es Shizuku y qué no, qué diferencia hay con root y con Device Owner, cómo se arranca con ADB inalámbrico, cuándo revocar un permiso, y cómo usar una recopilación ajena como radar y no como garantía.

**A quién le sirve.** A quien quiere entender qué concede cuando instala una de estas apps, y a quien administra el teléfono de otra persona y debe poder explicar qué hace.

**Qué NO encontrarás.** La promesa de que es seguro porque es bonito, ni estrellas como argumento: se recomienda por lo que hace, con la fecha al lado.

---

# La Bandita 75 · La semilla: qué es Shizuku (y qué no)

*Antes de instalar nada: qué concede exactamente esta puerta.*

---

## 1 · La idea, con Feynman

Shizuku es un **puente local**. No es root, no es un módulo, no es magia.

Es una app que arranca un servidor pequeño dentro del teléfono y le **presta** a otras apps el permiso de sistema que normalmente solo se consigue con ADB o con root. Tú das el permiso una vez. Las apps lo usan mientras tú quieras. Y se acaba.

**La analogía**: es la diferencia entre dejar que el técnico entre a tu casa con tu permiso (y salga cuando digas) y darle una copia de la llave para siempre (root).

## 2 · Shizuku, root y Dhizuku: tres llaves distintas

| | Qué es | Qué puede | Qué no puede |
|---|---|---|---|
| **Root** (`su`) | control total del sistema | todo | se pierde la garantía; cualquier app mal hecha puede romperlo |
| **Shizuku / ADB** | permisos de `adb shell` prestados | congelar apps, ajustes, leer estado | escribir `/system`, tocar el kernel |
| **Dhizuku** | permisos de **Device Owner** | gestionar el dispositivo como administrador | lo que hace root |

**Lo importante**: Shizuku **no es root**. Una app que dice «modo root» cuando solo tiene Shizuku te está diciendo una media verdad.

## 3 · Cómo se arranca la puerta

Dos caminos, y solo dos honestos:

1. **Con root**: arranca sola al encender.
2. **Sin root**: Opciones de desarrollador → Depuración inalámbrica → *Emparejar dispositivo con código* (Android 11+), desde la app de Shizuku o por ADB.

Al reiniciar el teléfono, la puerta se cierra y hay que volver a abrirla. **Eso no es un defecto: es el precio de no tener root.**

## 4 · Qué NO hace Shizuku

- No salta la verificación de Google.
- No desbloquea el gestor de arranque.
- No instala módulos de Magisk.
- No da acceso a `/system`.

Ninguna app seria promete eso.

## 5 · En esta casa (medido)

- Shizuku original https://github.com/RikkaApps/Shizuku · ★38.440 · Apache-2.0 · último push 2025-06-18 (callado).
- `thedjchi/Shizuku` (fork) https://github.com/thedjchi/Shizuku · ★7.703 · Apache-2.0 · push 2026-07-15 (vivo).
- La casa aplica: Shizuku = `adb shell`, no root; el texto de la interfaz no puede decir «root».


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*
---

# La Bandita 76 · La familia y la ficha de hoy, medidas el 31-dic-2026

*Cada número de esta tabla se consultó hoy en la API oficial. El que cambió desde la pieza anterior lleva su nota.*

---

## 1 · La familia, hoy

| Repo | Estrellas hoy | Licencia (del árbol) | Último push | Nota |
|---|---:|---|---|---|
| `RikkaApps/Shizuku` (original) | 38.440 | Apache-2.0 | 2025-06-18 | https://github.com/RikkaApps/Shizuku · el original, callado desde hace un año |
| `thedjchi/Shizuku` (fork) | 7.703 | Apache-2.0 | 2026-07-15 | https://github.com/thedjchi/Shizuku · vivo; la pieza vieja lo citaba como «el original» |
| `iamr0s/Dhizuku` | 5.458 | GPL-3.0 | 2026-12-28 | https://github.com/iamr0s/Dhizuku · el apoderado; vivo hoy |
| `krishna3163/OmniShizuku` | **260** | **GPL-3.0** | 2026-12-31 | https://github.com/krishna3163/OmniShizuku · **★10 → 260 y Apache-2.0 → GPL-3.0** respecto a la pieza vieja |
| `krishna3163/best_shizuku_apps_for_android_no_root` | 225 | **MIT** | 2026-12-31 | **https://github.com/krishna3163/best_shizuku_apps_for_android_no_root · la pieza vieja decía «sin archivo; README CC BY-SA»** |

**Los dos cambios se declaran, no se esconden:** las licencias de OmniShizuku y de la lista curada no coinciden con lo medido el 31-oct. O el proyecto las cambió, o la medición vieja leía otra cosa (la propia pieza contaba que su medidor se corrigió por leer un «MIT» de una tabla). Hoy manda la lectura del árbol de hoy.

## 2 · La ficha de OmniShizuku, medida hoy

- `krishna3163/OmniShizuku` https://github.com/krishna3163/OmniShizuku · ★260 · GPL-3.0 · creado 2026-10-24 · rama `main`
- Último push: **2026-12-31** (hoy)
- Lenguaje: Kotlin · 13 temas declarados: adb, android, android-app, android-tv, device-owner, dhizuku, kotlin, shizuku, shizuku-adb, shizuku-android, shizuku-start, wear-os, wireless-adb
- Release `latest` publicada el 2026-12-18 con varios APK: `01-omnishizuku-latest-universal-release.apk`, `…arm64-v8a…`, `…armeabi-v…` (entre otros)
- Descripción: «An open-source Android utility for Shizuku, ADB, and Dhizuku workflows…»

Lo que **no** se ha auditado: su código. No se sabe qué hace exactamente con cada permiso que pide. Se dice antes de instalarlo, no después.

## 3 · Lo que cambió desde la pieza vieja (declaración de cambios)

| Dato | Pieza vieja (31-oct) | Hoy (31-dic) |
|---|---|---|
| OmniShizuku (estrellas) | 10 | **260** |
| OmniShizuku licencia | Apache-2.0 | **GPL-3.0** |
| Shizuku «original» citado | `thedjchi` 6.642 | el original real es `RikkaApps` 38.440; `thedjchi` es el fork 7.703 (URLs en la tabla de arriba) |
| Dhizuku (estrellas) | 4.066 | **5.458** |
| Lista curada (estrellas) | 158 | 225 |
| Lista curada licencia | «sin archivo; README CC BY-SA» | **MIT** |

Re-medir no es desconfiar de lo anterior: es la única forma de que lo publicado siga siendo cierto.

## 4 · Cómo lo compruebas tú

```bash
gh api repos/krishna3163/OmniShizuku --jq '.stargazers_count, .license.spdx_id, .pushed_at'
gh api repos/RikkaApps/Shizuku --jq '.stargazers_count, .pushed_at'
```

Si tus números no coinciden con los de la tabla, la tabla está vieja y se corrige: es la regla.


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*
---

# La Bandita 77 · El tutorial: el taller paso a paso

*Lo que necesitas: un teléfono con Android 11 o superior (ahí llegó el ADB inalámbrico con emparejamiento por código), la app de Shizuku de su repositorio, opcionalmente una computadora o segundo teléfono para el primer arranque, diez minutos y paciencia. No necesitas root.*

---

## Paso 1 · Entiende qué estás dando

Shizuku no te da superpoderes: te da un **permiso delegado**. Lo que la app que lo reciba pueda hacer, lo hará **como si fuera el sistema**.

Léelo otra vez antes de seguir. Un permiso delegado es poder real: congelar apps, cambiar ajustes y, según la app, leer cosas. Quien lo tiene, puede.

## Paso 2 · Instala Shizuku desde su casa

Del repositorio oficial (`RikkaApps/Shizuku`), no de un espejo. La regla de la casa: si el proyecto nombra su dominio canónico, ese enlace manda.

## Paso 3 · Arranca la puerta

Dos caminos, y solo dos honestos:

- **Con root**: arranca sola al encender.
- **Sin root**: Ajustes → Opciones de desarrollador → Depuración inalámbrica → *Emparejar dispositivo con código*, y desde Shizuku haces el emparejamiento (código + puerto que muestra el sistema).

Al reiniciar el teléfono, la puerta se cierra: hay que volver a abrirla. Eso no es un defecto, es el precio de no tener root.

## Paso 4 · Comprueba que está viva

En Shizuku debe decir «en ejecución». Si dice que no, no sigas: sin puerta abierta, nada de lo demás funciona, y forzarlo solo gasta batería.

## Paso 5 · Instala la utilidad

OmniShizuku publica sus APK en sus releases (`latest` del 2026-12-18, con universal, arm64-v8a, armeabi-v7a…). Descarga el **release**, no el debug, salvo que vayas a depurar algo. Elige la arquitectura de tu teléfono (casi siempre `arm64-v8a`).

## Paso 6 · Dale solo el permiso que necesita

La primera vez te pedirá autorización de Shizuku. Concédela, úsala y, cuando termines, **revócala si no la vas a usar en semanas**. Un permiso que no se usa es una puerta abierta sin nadie dentro.

## Paso 7 · Prueba en algo pequeño

Antes de tocar apps del sistema, prueba en una app tuya: congelar, descongelar, ver permisos. Si algo sale raro, ya sabes que el problema no era el teléfono.

## Paso 8 · Deja rastro

Anota qué activaste y qué día. Lo que no tiene fecha, no se puede auditar después.

---

## Las tres advertencias que no se negocian

1. **Shizuku no es root** y no salta la verificación de Google. Ninguna app seria promete eso.
2. **El permiso delegado es poder**: quien lo tiene puede congelar apps, cambiar ajustes y, según la app, leer cosas que no debería.
3. **Wear OS y Android TV no son teléfonos**: que una utilidad diga que los soporta no significa que todas sus funciones tengan sentido en un reloj o un televisor.

---

## Después del taller

- Revoca el permiso cuando no uses la app.
- Desinstala las utilidades que no uses (el meme lo dice: el permiso no es el oficio).
- Si actualizas Shizuku, vuelve a comprobar el estado.

---

# La Bandita 78 · La lista del vecino: usar una recopilación ajena sin creerla

*El dueño trajo una lista curada de apps Shizuku y alternativas sin root. Una lista ajena es útil para descubrir y peligrosa para confiar.*

---

## 1 · La idea, con Feynman

Una lista curada es como un vecino que te recomienda películas: te ahorra la búsqueda, no te ahorra el juicio.
Si la copias sin mirar, estás confiando en la memoria de otro.

## 2 · La medida de la pieza anterior (declarada con su fecha)

El 31-oct-2026 se midió el contenido: **1.273 repositorios citados**, de ellos **42 muertos (404)** y **234 sin licencia declarada**. Al 31-dic, el repositorio de la lista está vivo (https://github.com/krishna3163/best_shizuku_apps_for_android_no_root · ★225 · MIT · push 2026-12-31), pero ese contenido no se ha vuelto a contar: las cifras llevan la fecha del 31-oct.

Lo que sí sabemos hoy: la lista sigue actualizándose, y una lista que se actualiza puede haber arreglado o roto enlaces desde entonces.

## 3 · Cómo se usa bien

1. Abre la lista.
2. Encuentra un nombre que no conocías.
3. **Verifícalo tú**: su repo, su licencia, su actividad de hoy, sus permisos.
4. Prueba una sola app.

## 4 · Cómo se usa mal

- Copiarla y publicarla como garantía.
- Instalar diez apps de golpe.
- Creer que la lista tiene la licencia de cada app.
- Suponer que un enlace sigue vivo porque estaba en la lista.

## 5 · La tabla de verificación rápida (por app)

| Pregunta | Cómo | Sí/No |
|---|---|---|
| ¿El repo existe hoy? | `gh api repos/OWNER/REPO` | |
| ¿Tiene licencia? | `LICENSE` en el árbol | |
| ¿Está viva? | último push | |
| ¿Qué pide? | permisos del APK | |
| ¿La entiendo? | sé qué hace antes de instalar | |

Si alguna es «no», esa app no entra hoy.

## 6 · En esta casa (medido)

- La lista curada: https://github.com/krishna3163/best_shizuku_apps_for_android_no_root · ★225 · MIT · push 2026-12-31 (hoy).
- La regla del archivo: se mide antes de recomendar; la lista es radar, no garantía.
- Los números del párrafo 2 son del 31-oct y se declaran pendientes de re-medición, no se presentan como de hoy.

---

# La Bandita 79 · Cómo funciona Shizuku por dentro (sin ser desarrollador)

*Qué pasa técnicamente cuando arrancas la puerta: el servidor, el binder y el permiso. Con analogías, y con lo que sí está verificado.*

---

## 1 · La idea, con Feynman

Shizuku arranca un **servidor** pequeño dentro del teléfono, con los permisos del shell de ADB (o de root si lo tienes). Ese servidor se queda escuchando. Otras apps le piden que haga cosas, y él las hace **en su nombre** (del sistema), no en el nombre de la app que las pide.

**La analogía**: es un conserje con acceso a las oficinas. Tú (la app) le pides «congela esta app»; él entra con su llave y lo hace. Tú no tienes la llave, pero él actúa por ti mientras se lo permitas.

## 2 · Las tres piezas

1. **El proceso servidor**: un programa que corre con los permisos de `adb shell` (usuario `shell`, UID 2000) o root.
2. **El canal (binder)**: la «ventanilla» por la que las apps hablan con el servidor.
3. **El permiso delegado**: la app que quiere usar la ventanilla pide autorización y tú la concedes una vez.

Al reiniciar, el proceso muere: la ventanilla se cierra hasta que vuelvas a arrancarlo.

## 3 · Shizuku vs. ADB vs. root, de nuevo y en una línea

- **ADB**: un ordenador (o el propio teléfono con depuración) manda comandos como `shell`.
- **Shizuku**: hace eso mismo desde dentro, sin cable, reutilizando ese permiso.
- **Root**: el UID 0: todo, sin intermediarios.

## 4 · Qué puede hacer el usuario `shell` (verificado en esta casa)

Sí puede:
- escribir propiedades `ro.*` de identidad (modelo, marca, device, hardware, `ro.opengles.version`),
- escalas de animación, densidad, tamaño de pantalla, tasa de refresco,
- DNS privado, congelar/descongelar apps (`pm disable-user` / `pm enable`), limpiar caché (`pm trim-caches`),
- leer SoC, GPU, apps, pantalla (`getprop`, `dumpsys`, `pm list packages`).

No puede (sin root):
- escribir `/system`, montar particiones, tocar el kernel o SELinux,
- sustituir el driver de OpenGL ES, forzar Vulkan real,
- falsificar IMEI/serie/MAC (y está prohibido además por principio).

## 5 · Las trampas

- Creer que Shizuku es un módulo de Magisk (no).
- Esperar que sobreviva al reinicio sin root (no).
- Dar el permiso a una app desconocida (es poder real).
- Confundir «app pide Shizuku» con «app es segura».

## 6 · En esta casa (medido)

- La diferencia de permisos de la tabla 4 sale de las mediciones hechas en este entorno (Android 13, API 33).
- Shizuku = permisos de `adb shell`: el texto de la interfaz no puede decir «root».
- Sin vía = rojo y no aplicar nada: un botón que dice «aplicado» sin aplicar es el peor fallo posible.

## 7 · Glosario mínimo

- **ADB**: Android Debug Bridge, el puente de depuración.
- **Binder**: mecanismo de comunicación entre procesos de Android.
- **UID**: identificador de usuario del sistema (0 = root, 2000 = shell).
- **Device Owner**: administrador del dispositivo (Dhizuku).
- **Permiso delegado**: el que un dueño presta y puede retirar.

---

# La Bandita 80 · Cómo se lee esto según tu edad

*Una misma guía, seis maneras de leerla. Sin condescendencia y con lo que de verdad cambia a cada edad.*

---

## Menos de 12 años
No lo instales solo. Pídele a un adulto que lea contigo el Paso 1 (qué es un permiso delegado). Lo que sí puedes hacer es entender la idea: hay una puerta que se abre con permiso y se cierra al salir.
No es un juego: Shizuku presta permisos del sistema.

## 13–17 años
Es el mejor momento para aprenderlo y el peor para hacerlo con prisa.
- Empieza por una sola app, la que de verdad necesites.
- Si no puedes explicar qué permiso diste y para qué, no lo des.
- Documenta: una libreta o nota con fecha de lo que activaste.

## 18–40 años
Tu terreno. Úsalo con la disciplina de un taller: una herramienta a la vez, con su nombre y su fecha.
Lo que vas a ganar no es control sobre el teléfono: es criterio.

## Más de 60 años
No necesitas Shizuku para casi nada, y eso también es una respuesta.
Lo que sí sirve de esta guía: la regla general: si una app te pide permiso para cosas que no tienen que ver con lo que hace, no la instales. Nadie te va a regañar por desconfiar.

## Si administras el teléfono de otra persona
No instales utilidades de permisos delegados sin explicar qué hacen. Lo que se estrella después es la confianza, no el teléfono.
Un permiso que no se puede explicar en una frase, no se concede.

## Si solo eres curioso/a
El mapa mental ya vale: entender que existe una puerta sin llave te hace mejor usuario que quien acepta cualquier APK que le llega por mensajería.

---

La regla común a todas las edades: **un permiso se da cuando sabes qué hace, y se retira cuando no se usa.**

---

# La Bandita 81 · Consejos según quién eres

*La misma utilidad sirve distinto a cada persona. Esto da el consejo que de verdad aplica a tu caso.*

---

## Si apenas empiezas
Instala Shizuku y **una sola app**. Nada más.
Una semana usando una herramienta enseña más que veinte instaladas sin abrir. El permiso no es el oficio.

## Si ya tienes root
Shizuku te va a parecer poca cosa. No lo descartes: hay apps que piden Shizuku y no root, y el día que cambies de teléfono lo vas a agradecer.
Y no uses las dos cosas a la vez sin saber cuál actúa.

## Si eres técnico y auditas código
El proyecto es Kotlin, GPL-3.0 (OmniShizuku) y pequeño. Puedes leerlo. La ficha te da commit, release y fecha para que sepas qué versión exacta auditar.
Regla de la casa: se cita el fichero y la línea reales, no una estructura de memoria.

## Si administras el teléfono de otra persona
No instales nada de permisos delegados sin decir qué hace, en una frase que la persona entienda.
Y antes de instalar: ¿qué pasa si sale mal? ¿se puede deshacer? Si no puedes responder, no lo hagas.

## Si eres el dueño del proyecto medido
Tienes derecho de réplica. Si algo de esta pieza está mal, se corrige y se publica la errata con tu nombre y la fecha.
Es la misma regla que aplicamos con nosotros: si una afirmación propia resulta falsa, se corrige en el mismo hilo.

## Si solo quieres privacidad y no herramientas
La regla corta: menos apps con permisos, menos superficie. Desconfía de lo que pide de más y usa lo que entiendes.

---

## La tabla de bolsillo

| Tú | Haz esto primero |
|---|---|
| n00b | 1 app, 1 semana |
| root | probar una app que exija Shizuku, no root |
| técnico | auditar el árbol de una release concreta |
| cuidador | explicar antes de instalar |
| dueño medido | derecho de réplica, con fecha |
| privacidad | menos permisos, más criterio |

---

# La Bandita 82 · El cajón ordenado: clasificar tus apps de Shizuku por pisos

*Cuando tienes más de tres apps que piden Shizuku, el problema deja de ser instalarlas y pasa a ser saber cuál hace qué. Esto propone un cajón por pisos, de lo inofensivo a lo delicado.*

---

## 1 · La idea, con Feynman

El permiso de Shizuku es una sola llave, pero cada app la usa para una cosa distinta: unas ordenan, otras congelan, otras desinstalan. Si todas están en el mismo cajón, un día coges la del piso peligroso creyendo que era la del piso seguro.

La regla del taller: **un piso, una clase de tarea; lo delicado, arriba y con etiqueta**.

---

## 2 · Los pisos (de menos a más delicado)

### Piso 1 · Leer (inofensivo)
Apps que solo **miran**: listan paquetes, permisos, versiones, estado del sistema.
Comandos típicos que pueden usar: `pm list packages`, `dumpsys`, `getprop`.
Riesgo: casi ninguno (leer no rompe).

### Piso 2 · Ordenar (reversible)
Apps que **cambian cosas que se deshacen solas** o con un toque: congelar/descongelar una app, limpiar caché, ajustar densidad, activar un permiso puntual.
Comandos: `pm disable-user`, `pm enable`, `pm trim-caches`, `settings put`.
Riesgo: bajo si sabes deshacerlo. Apunta lo que cambias.

### Piso 3 · Cambiar el sistema (con cuidado)
Apps que tocan **ajustes del sistema o de identidad**: propiedades `ro.*` de identidad, escalas de animación, DNS privado.
Comandos: `setprop`, `settings put global`.
Riesgo: medio. Las propiedades de identidad se restauran al reiniciar casi siempre; los ajustes persisten.

### Piso 4 · Desinstalar / modificar apps (delicado)
Apps que **quitan o modifican** otras apps: desinstalar para el usuario, deshabilitar de raíz.
Comandos: `pm uninstall -k --user 0`, `pm disable`.
Riesgo: alto para el teléfono si quitas algo del sistema. Antes: respaldo y saber reinstalar (`cmd package install-existing`).

### Piso 5 · Permisos y seguridad (máximo)
Apps que gestionan **otros permisos o el dispositivo entero**: Device Owner (Dhizuku), gestores de permisos, firewalls.
Riesgo: máximo. Aquí se lee quién lo hizo antes de instalar.

---

## 3 · La tabla de decisión

| Pregunta | Si sí | Piso |
|---|---|---|
| ¿Solo lee? | | 1 |
| ¿Se deshace fácil? | | 2 |
| ¿Cambia un ajuste del sistema? | | 3 |
| ¿Quita o modifica apps? | | 4 |
| ¿Otorga permisos o gobierna el dispositivo? | | 5 |

## 4 · Las trampas

- Una app puede hacer varias cosas: si es del piso 4, va al piso 4 aunque también liste (el más alto manda).
- «Solo mirar» puede escribir si el botón está ahí: prueba primero con una app tuya.
- Actualizar una app puede subirle los permisos: revisa después de cada actualización.
- Tener dos apps que hacen lo mismo en pisos distintos: elige una.

## 5 · En esta casa (medido)

- Shizuku presta `adb shell`: lo que puede el shell (leer, `pm disable-user`, `settings`) y lo que no (`/system`, kernel) está tabulado con evidencia en el taller.
- La regla: sin vía = rojo; un botón que dice «aplicado» sin aplicar es el peor fallo posible.
- Dhizuku (Device Owner) es una llave distinta: su piso es el 5 aunque no sea Shizuku.

## 6 · Ejercicio de hoy

Haz tu índice: escribe tus apps que usan Shizuku y ponle piso a cada una:
1. ______ → piso ___
2. ______ → piso ___
3. ______ → piso ___
Si alguna está en el piso 4 o 5 y no sabes qué hace exactamente: desinstálala hoy.

---

# La Bandita 83 · Preguntas de la fila

*Las dudas que aparecen cuando ya tienes el taller montado y no sabes qué instalar primero. Respuestas cortas, con criterio.*

---

## 1 · «¿Cuál instalo primero si solo puedo una?»

Del centro del problema, no del catálogo. Pregúntate qué tarea concreta quieres resolver hoy:
- si quieres quitar una app del sistema → una del piso 4;
- si quieres congelar una app que gasta batería → una del piso 2;
- si solo quieres ver qué hay instalado → una del piso 1.

Una sola, la que resuelve tu tarea de hoy. Mañana, otra.

## 2 · «¿Las que son de pago valen la pena?»

A veces: el pago suele ser por funciones avanzadas o por desarrollo. Antes de pagar: prueba la gratis, mira sus permisos (parte 29), revisa quién la mantiene (parte 17). Pagar por una app abandonada no arregla que esté abandonada.

## 3 · «¿Puedo tener dos a la vez?»

Puedes, pero deberías usar una y entenderla antes de sumar la segunda. Dos congeladores a la vez pueden pelearse por el mismo estado.

## 4 · «¿Por qué una app pide el permiso y después no hace nada?»

Tres causas típicas: (a) no diste el permiso a esa app (Shizuku lo concede por app); (b) la puerta se cerró (reinicio sin root); (c) la app es de otro piso y no encuentra lo que busca. Revisa el estado de Shizuku primero («en ejecución»).

## 5 · «¿Se pierde el permiso al reiniciar?»

Sin root, sí: se cierra la puerta. Hay que volver a abrirla por ADB inalámbrico. Con root, arranca sola.

## 6 · «¿Es seguro usar apps del piso 4?»

Es posible, con respaldo y con la reinstalación a mano (`cmd package install-existing <paquete>`). Si no sabes hacer eso, quédate en el piso 2 hasta aprenderlo.

## 7 · «¿Cómo sé que una app de Shizuku es de fiar?»

- Su repo existe y está vivo hoy (parte 17).
- Su licencia es clara (parte 13).
- Pide solo lo que usa (parte 29).
- Tiene releases versionadas (no un APK suelto).
Ninguna de las cuatro garantiza que sea buena, pero las cuatro juntas descartan lo peor.

## 8 · «¿Y si la app que necesito no existe?»

Escribe la necesidad (no la solución): «quiero ver qué apps del sistema puedo congelar sin romper nada». Con eso, busca en la lista del vecino (parte 78) o pregunta en el Discord del proyecto. Y si sabes programar, ese es un issue para el proyecto: una función pedida con caso de uso.

## 9 · «¿Se puede usar sin PC?»

Sí, si el teléfono permite emparejar depuración inalámbrica consigo mismo (Android 11+). Si no, necesitas un PC una vez para arrancar.

## 10 · «¿Qué hago si dejo el teléfono lento?»

- Revisa qué congela/descongela en bucle (el espejo de procesos: parte 59).
- Desinstala lo que no uses.
- Reinicia (se limpian los permisos delegados que no necesitas).

---

La regla de la fila: **una app, una tarea, una semana de uso antes de la siguiente.**

---

# La Bandita 84 · Glosario de la cosecha

*Las palabras que se repiten en estas piezas, dichas una vez y bien.*

---

- **Shizuku**: app que presta permisos de sistema a otras apps sin root, mediante un servidor local.
- **ADB** (Android Debug Bridge): el puente de depuración del sistema; da un shell con permisos especiales.
- **ADB inalámbrico**: ADB por Wi-Fi con emparejamiento por código (Android 11+).
- **Dhizuku**: app que presta permisos de **Device Owner** (otra llave distinta de root y de Shizuku).
- **Device Owner**: figura administrativa que puede gobernar el dispositivo (gestión de apps, políticas).
- **Permiso delegado**: permiso que un dueño presta a una app y puede retirar.
- **UID**: identificador de usuario del sistema (0 = root, 2000 = shell).
- **Binder**: mecanismo de Android por el que dos procesos se hablan.
- **Root**: control total del sistema (usuario `su`); no es lo mismo que Shizuku.
- **Servidor local**: el proceso que Shizuku arranca dentro del teléfono.
- **SPDX**: identificador estándar de licencia (MIT, Apache-2.0, GPL-3.0…), el que se puede citar sin interpretar.
- **Ausencia firmada**: declarar que no hay licencia, en vez de inventar una.
- **Fork**: copia de un proyecto en otra cuenta, que puede seguir por su cuenta.
- **Release**: versión publicada, con sus APK descargables y su etiqueta.
- **APK**: el paquete instalable de una app Android.
- **Piso** (de esta serie): nivel de riesgo de una app según lo que modifica (1 leer … 5 permisos).
- **Puerta**: metáfora de Shizuku (se abre con ADB o root y se cierra al reiniciar).
- **Puente**: lo que Shizuku es: no da la llave, presta el paso.

---

## La frase que resume el glosario

**Shizuku presta el paso; root da la llave; Dhizuku administra la casa: tres cosas distintas con tres riesgos distintos.**

---

# La Bandita 85 · La varita: lo que Shizuku puede y no puede (con casos reales)

*La metáfora de la varita: parece magia, pero cada hechizo tiene su lista. Esto es la lista, con casos que se pueden probar.*

---

## 1 · La idea, con Feynman

Shizuku es una varita que presta la mano del sistema (`adb shell`): mueve cosas, pero solo las que esa mano alcanza.
La varita no abre puertas que la mano no abriría: hace lo mismo que ADB, pero desde dentro del teléfono y sin cable.

---

## 2 · El hechizo completo: lo que sí puede (verificado)

Con permisos de `shell` (Shizuku/ADB):

| Tarea | Comando | Efecto |
|---|---|---|
| Leer identidad del telefono | `getprop ro.product.model` | muestra el modelo |
| Congelar una app | `pm disable-user <paquete>` | desaparece de la lista hasta descongelar |
| Descongelar | `pm enable <paquete>` | vuelve |
| Ver permisos de una app | `dumpsys package <paquete>` | lista permisos y estado |
| Limpiar caché | `pm trim-caches` | libera espacio de cachés |
| Escala de animación | `settings put global window_animation_scale 0.5` | más fluida (o más rápida) |
| Densidad / tamaño | `wm density` / `wm size` | ajusta pantalla |
| DNS privado | `settings put global private_dns_mode` | configura |
| Leer apps instaladas | `pm list packages` | lista completa |
| Escribir propiedades de identidad | `setprop ro.*` | cambia lo declarado |

## 3 · Lo que NO puede (sin root)

- Escribir en `/system` o montar particiones.
- Tocar el kernel o SELinux.
- Sustituir el driver de OpenGL ES.
- Forzar Vulkan real en una app.
- Falsificar IMEI, número de serie, MAC o Android ID (además de prohibido por principio).

Una app que promete eso sin root está mintiendo o pide root de verdad.

## 4 · Tres casos reales, contados

**Caso A · Desbloat suave.** Congelar una app preinstalada que no usas (`pm disable-user`). Reversible con `pm enable`. Piso 2.

**Caso B · Ajustar la pantalla.** Cambiar densidad para ver más contenido (`wm density`). El sistema lo restaura con un reinicio o `wm density reset`. Piso 2–3.

**Caso C · Desinstalar para el usuario.** `pm uninstall -k --user 0 <paquete>`: la app desaparece para tu usuario y se puede reinstalar (`cmd package install-existing`). Piso 4: si no sabes volver, no lo hagas.

## 5 · Las trampas

- Congelar algo que el sistema necesita (la UI, el teléfono): se congela y no hay vuelta fácil. Respuesta: respaldo y saber lo que haces.
- Cambiar densidad a valores raros: la pantalla queda rara (se arregla con `wm density reset`).
- Dar el permiso a una app del piso 5 sin mirar: poder real.
- Creer que la varita hace magia: hace lo del shell, nada más.

## 6 · En esta casa (medido)

- La tabla de la sección 2 sale de las capacidades verificadas del shell en Android 13 (API 33).
- El principio de honestidad: «una casilla gris explicada es mejor que una casilla que miente»; lo que necesita root se muestra en gris con su motivo.

## 7 · Ejercicio de hoy

Abre el terminal y prueba (con Shizuku activo): `pm list packages | wc -l`.
1. Apps instaladas: ______
2. Una que congelarías: ______
3. Sabes descongelarla: sí/no

Si la 3 es «no», no hagas la 2 todavía.

---

# La Bandita 86 · Los herederos: la familia Shizuku explicada

*Hay muchas apps alrededor de Shizuku. Esta parte ordena quién es quién, con lo medido hoy (31-dic-2026).*

---

## 1 · La familia, en un mapa

```
                    RikkaApps/Shizuku (38.440 estrellas, Apache-2.0, quieto 2025-06-18)
                              │  el original: presta adb shell
              ┌───────────────┼───────────────────┐
     thedjchi/Shizuku     iamr0s/Dhizuku      krishna3163/OmniShizuku
     (7.703 estrellas,    (5.458 estrellas,    (260 estrellas,
      fork vivo)           GPL-3.0)              GPL-3.0)
     el mismo Shizuku     otra llave:          la caja de herramientas
     con cambios          Device Owner        (Shizuku + ADB + Dhizuku)
```

## 2 · Qué es cada uno

- **RikkaApps/Shizuku**: el original. Presta `adb shell`. Su último push fue 2025-06-18: está quieto (no muerto: quieto).
- **thedjchi/Shizuku**: un fork del mismo proyecto que sigue publicando (push 2026-07-15). Un fork no hereda la fama del original: se mide por su propio árbol.
- **iamr0s/Dhizuku**: no es Shizuku. Presta permisos de **Device Owner**, otra figura del sistema para gestionar el dispositivo. Es compatible en espíritu (pueden convivir), no equivalente.
- **krishna3163/OmniShizuku**: una utilidad que reúne flujos de Shizuku, ADB y Dhizuku en un solo sitio; declara soporte para teléfono, Android TV y Wear OS. Su licencia hoy es GPL-3.0 (la pieza vieja midió Apache-2.0: se declara el cambio).

## 3 · Fork, heredero, original: la regla

Un heredero es un fork que **mantiene vivo** el propósito del original. Para saber si lo es, se miran:
1. Su licencia (¿respeta la del original?).
2. Su actividad (¿push reciente?).
3. Sus cambios (¿aporta o solo rebrandea?).
4. Su relación declarada (¿dice de dónde sale?).

Sin las cuatro, es una copia; con las cuatro, un heredero.

## 4 · Las trampas

- Creer que el fork es el original (el original sigue ahí, quizá quieto).
- Instalar dos que compiten por lo mismo.
- Confundir Dhizuku con Shizuku (otra llave).
- Fiarse del nombre: «Shizuku» en el nombre no da permisos.

## 5 · En esta casa (medido el 31-dic)

| Repo | ★ | Licencia | Push |
|---|---:|---|---|
| [RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku) | 38.440 | Apache-2.0 | 2025-06-18 |
| [thedjchi/Shizuku](https://github.com/thedjchi/Shizuku) | 7.703 | Apache-2.0 | 2026-07-15 |
| [iamr0s/Dhizuku](https://github.com/iamr0s/Dhizuku) | 5.458 | GPL-3.0 | 2026-12-28 |
| [krishna3163/OmniShizuku](https://github.com/krishna3163/OmniShizuku) | 260 | GPL-3.0 | 2026-12-31 |

Cada uno con su URL en la parte 76.

## 6 · ¿Cuál elijo?

- Si quieres el puente clásico: el original o su fork vivo, según quien tenga releases recientes.
- Si necesitas Device Owner (gestionar el teléfono de otro): Dhizuku.
- Si quieres una caja que reúna todo: OmniShizuku (y recuerda: no se ha auditado su código).

## 7 · Ejercicio de hoy

Mira la tabla y responde:
1. ¿Cuál tiene más estrellas? ______
2. ¿Cuál se movió hoy? ______
3. ¿Cuál elegirías para congelar apps? ______
4. ¿Cuál para Device Owner? ______
(La 1 no decide: la 2 y las necesidades sí.)


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*
---

# La Bandita 87 · El pulso: cómo se mide la familia Shizuku

*La casa mide antes de recomendar. Esta parte enseña el pulso exacto que se le tomó a la familia el 31-dic-2026, para que cualquiera lo repita con sus propios números.*

---

## 1 · La idea, con Feynman

Medir un proyecto es como pesarse: el número solo sirve si dices la báscula, la hora y si llevas abrigo.
Aquí: la herramienta (API de GitHub), la hora (31-dic) y el qué (estrellas, licencia, último push).

---

## 2 · Los seis datos que se toman

1. **Estrellas** (`stargazers_count`): popularidad, no calidad.
2. **Licencia** (`license.spdx_id`): el permiso.
3. **Último push** (`pushed_at`): la señal de vida.
4. **Temas** (`topics`): qué declara ser.
5. **Última release** (`releases/latest`): qué publica.
6. **Creado** (`created_at`): su edad.

Con los seis se puede escribir una ficha completa (parte 76 la aplica).

## 3 · El comando exacto

```bash
gh api repos/krishna3163/OmniShizuku \
  --jq '.stargazers_count, .license.spdx_id, .pushed_at, .created_at, (.topics|join(","))'
gh api repos/krishna3163/OmniShizuku/releases/latest --jq '.tag_name, .published_at'
```

Repítelo para cada repo de la familia y tendrás la tabla de hoy.

## 4 · Cómo se lee el pulso

- Si el push es de esta semana → vivo.
- Si es de hace meses → lento (no muerto).
- Si es de hace años → abandonado, salvo proyecto terminado.
- Si la licencia no aparece → no hay permiso claro.
- Si la release es vieja pero el push es nuevo → publica poco.
- Si el push es nuevo y no hay release → cambios sin publicar.

## 5 · Las trampas del pulso

- Medir una vez y citar para siempre: las estrellas y el push caducan en semanas.
- Comparar números de días distintos sin decirlo.
- Confundir fork con original (el fork hereda estrellas de su cuenta, no de su padre).
- Creer que `pushed_at` dice que hay release: son campos distintos.

## 6 · El pulso de hoy (31-dic-2026)

| Repo | ★ | Licencia | Push |
|---|---:|---|---|
| [RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku) | 38.440 | Apache-2.0 | 2025-06-18 |
| [thedjchi/Shizuku](https://github.com/thedjchi/Shizuku) | 7.703 | Apache-2.0 | 2026-07-15 |
| [iamr0s/Dhizuku](https://github.com/iamr0s/Dhizuku) | 5.458 | GPL-3.0 | 2026-12-28 |
| [krishna3163/OmniShizuku](https://github.com/krishna3163/OmniShizuku) | 260 | GPL-3.0 | 2026-12-31 |
| [krishna3163/best_shizuku_apps_for_android_no_root](https://github.com/krishna3163/best_shizuku_apps_for_android_no_root) | 225 | MIT | 2026-12-31 |

Veredicto del pulso: la familia está viva (tres con push de hoy), con el original quieto y dos proyectos que cambiaron de licencia respecto a lo medido en octubre.

## 7 · Ejercicio de hoy

Corre el comando de la sección 3 para un repo que te guste y anota:
1. Repo: ______
2. ★: ______ 3. Licencia: ______ 4. Push: ______
¿Coincide con lo que tu memoria decía? Casi nunca coincide del todo.


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*
---

# La Bandita 88 · El taller: montar tus herramientas sin caos

*Una vez que decides usar Shizuku, el siguiente problema es práctico: dónde poner las apps, cómo recordar lo que cambiaste y cómo deshacerlo.*

---

## 1 · La idea, con Feynman

Un taller ordenado es una mesa con cajones etiquetados: no buscas el destornillador, lo tomas.
Sin orden: el permito mágico se convierte en un caos de apps que no recuerdas para qué instalaste.

---

## 2 · El método del cajón (20 minutos, por pisos)

**Piso 1 · una bandeja para leer** (1–2 apps): las que solo muestran datos.
**Piso 2 · una bandeja para ordenar** (1–2): congelar/descongelar, ajustes reversibles.
**Piso 3 · un cajón cerrado** (1): cambios del sistema.
**Piso 4 · un cajón con llave** (solo si de verdad lo necesitas): desinstaladores.
**Piso 5 · una caja fuerte** (nada, salvo proyecto de confianza): permisos/Device Owner.

Regla: **nunca dos apps en el mismo piso haciendo lo mismo**.

## 3 · La libreta del taller

Una nota (o un fichero) con una línea por cambio:
```
2026-12-15 · congelé com.ejemplo.app con X · para descongelar: pm enable com.ejemplo.app
```
Sin libreta, el caos vuelve en tres días. Con libreta, cada cambio es reversible.

## 4 · Deshacer (lo que casi nadie prepara)

- Congelar → `pm enable <paquete>`.
- Densidad → `wm density reset`.
- Ajuste global → devolver el valor original (usual: `settings delete global <clave>`).
- Desinstalado para usuario → `cmd package install-existing <paquete>`.
Antes de tocar: **escribe el comando de vuelta**. Es el criterio de un cambio reversible (parte 82).

## 5 · Las trampas

- Instalar por piso sin revisar qué hace.
- Congelar apps del sistema que el teléfono necesita.
- No anotar los cambios.
- Confundir lo que hace una app con lo que promete su nombre.

## 6 · En esta casa (medido)

- El taller tiene su propio método: una herramienta por tarea, pruebas por herramienta y registro de lo que se hace (este archivo es prueba).
- Los candados evitan que dos procesos escriban a la vez: también es orden del taller.

## 7 · Ejercicio de hoy

Monta tu cajón de verdad:
1. Apps que usan Shizuku: ______
2. Piso de cada una: ______
3. La primera que desinstalarás (repetida o insegura): ______

---

# La Bandita 89 · Seguridad: cómo evaluar una app que pide Shizuku

*Dar el permiso es entregar poder. Esta parte es la lista de comprobación antes de entregarlo, sin alarmismo y sin ingenuidad.*

---

## 1 · La idea, con Feynman

Es como dejar entrar a un técnico: miras su identificación (quién es), qué herramientas trae (qué pide) y si tienes forma de echarlo (cómo se revoca).
Con las tres respuestas, decides.

---

## 2 · Las siete preguntas antes de instalar

1. **¿Quién la hace?** Repo público, autor identificable, historial.
2. **¿Está viva?** Último push, releases (parte 87).
3. **¿Qué licencia?** Sin licencia clara → solo consulta (parte 13).
4. **¿Qué pide al sistema?** Su manifest: ¿solo lo que necesita?
5. **¿Qué hace con el permiso?** README + código si es abierto.
6. **¿Cómo la revoco?** El permiso de Shizuku se quita por app; ¿sé hacerlo?
7. **¿Qué pasa si falla?** ¿Puedo deshacer el cambio?

Si alguna respuesta es «no sé», no instales todavía.

## 3 · Las banderas rojas

- APK suelto, sin repo ni release versionada.
- Firma distinta entre versiones (parte 21).
- Pide permisos sin relación con lo que hace.
- Promete lo imposible sin root: saltar verificación de Google, falsificar IMEI.
- Pide dinero por una función que en el repo es gratis.
- «Actualízate por este enlace de Telegram».

## 4 · Las banderas verdes

- Repo con licencia, releases firmadas y changelog.
- Código legible y pequeño.
- Issues atendidos.
- Permiso mínimo (solo lo que usa).
- Documentación honesta sobre lo que no puede hacer.

## 5 · Cómo se revoca (lo que casi nadie prepara)

1. Abre Shizuku → apps autorizadas.
2. Retira el permiso de la app que ya no uses.
3. Desinstálala si no la necesitas.
4. Reinicia si algo quedó raro (sin root, la puerta se cierra y se limpia).

## 6 · En esta casa (medido)

- Ninguna ficha de esta casa audita binarios: se declara la ausencia antes de que alguien instale.
- La regla de honestidad: un botón que dice «aplicado» sin aplicar es el peor fallo posible.
- La familia se mide hoy: tres repos con push de hoy, uno quieto, dos licencias cambiadas (se declaran).

## 7 · Ejercicio de hoy

Coge una app que uses y pasa las 7 preguntas:
1. Quién: ______ 2. Viva: ______ 3. Licencia: ______ 4. Permisos: ______
5. Qué hace: ______ 6. Revocar: ______ 7. Deshacer: ______
¿Cuántas sabes? Si son menos de 7, ya sabes qué investigar antes de conceder nada.

---

# La Bandita 90 · Cuándo NO usar Shizuku (y qué usar en su lugar)

*La herramienta menos peligrosa es la que no hace falta. Esta parte cierra el tema diciendo cuándo el puente sobra.*

---

## 1 · La idea, con Feynman

Un taller de mecánica no sirve para colgar un cuadro: usa el martillo. Shizuku es un martillo grande; la mitad de las tareas no lo necesitan.

---

## 2 · Las situaciones en que sobra

| Quieres… | No necesitas Shizuku: basta con |
|---|---|
| desinstalar una app normal | Ajustes → Apps → Desinstalar |
| limpiar datos de una app | Ajustes → Apps → Almacenamiento → Borrar datos |
| activar 2FA | su app de autenticación |
| cambiar tu launcher | instalar otro launcher |
| quitar anuncios de una app con pago | la versión de pago |
| ver qué apps tienes | Ajustes → Apps |
| cambiar de app de manga | respaldo y restaurar |

## 3 · Cuándo sí vale la pena

- Deshabilitar apps preinstaladas que no se pueden desinstalar (piso 2–4).
- Ajustes que Android no expone (densidad exacta, tasa de refresco).
- Tareas repetidas sobre muchas apps (con un script que entiendas).
- Leer estado del sistema que Ajustes no muestra.

## 4 · Cuándo NO vale la pena

- Para una sola tarea que Ajustes ya hace.
- Si no sabes deshacerlo.
- Si el permiso acaba en una app que no conoces.
- Si lo haces por moda: el permiso no es el oficio (el meme de la parte 76).

## 5 · El árbol de decisión

1. ¿Ajustes ya lo hace? → Úsalo y ya.
2. ¿Hay una app oficial para eso? → Úsala.
3. ¿Se puede hacer sin permiso delegado? → Hazlo así.
4. ¿Es reversible y entiendes qué hace? → Shizuku, piso 2.
5. ¿No es reversible? → Respaldo + saber reinstalar, o no lo hagas.

## 6 · En esta casa (medido)

- El principio de honestidad: preferimos un error rojo y honesto a un app que miente con un «aplicado».
- La regla de permisos: nunca se usa `sudo`/`su` por cuenta propia; solo cuando el dueño lo pide.

## 7 · Ejercicio de hoy

Piensa en una tarea que querías resolver con Shizuku:
1. Tarea: ______
2. ¿Ajustes ya la hace? ______
3. ¿Necesitas el permiso de verdad? ______
Si la 2 es sí, has ahorrado el permiso.

---

# La Bandita 91 · El futuro de la familia: qué observar en los próximos meses

*Un proyecto vivo cambia. Esta parte dice qué señales mirar para saber si la familia Shizuku sigue sana dentro de tres meses, sin depender de esta pieza.*

---

## 1 · La idea, con Feynman

Una foto envejece; una lista de lo que hay que mirar no. Esto es la lista: si vuelves en marzo y miras las cinco señales, sabrás lo que pasó sin repetir todo el trabajo.

---

## 2 · Las cinco señales (y dónde se miran)

1. **El original sigue quieto o se movió** → `RikkaApps/Shizuku`, último push. Si lleva dos años quieto, el fork es la vía.
2. **El fork publica releases** → `thedjchi/Shizuku`, releases. Un fork sin releases es solo código.
3. **Dhizuku sigue activo** → `iamr0s/Dhizuku`, push. Es la otra llave (Device Owner).
4. **OmniShizuku sigue vivo** → `krishna3163/OmniShizuku`, push y release. Y su licencia (hoy GPL-3.0).
5. **La lista curada no muere** → `best_shizuku_apps…`, push y que sus enlaces sigan vivos (su contenido se re-mide, parte 78).

Con las cinco tienes el pulso completo en dos minutos.

## 3 · Las señales de alarma

- Un repo desaparece o se archiva.
- Cambia de licencia a algo más restrictivo sin aviso.
- Meses sin push en todos a la vez.
- Releases sin changelog (¿qué cambió?).
- El APK cambia de firma entre versiones.

## 4 · Qué haría la casa si pasa

| Si pasa… | La casa… |
|---|---|
| el original se archiva | lo declara y sigue con el fork |
| una licencia se restringe | revisa qué versión usaba y con qué permiso |
| todo se para | migra a alternativas o mantiene lo que funciona |
| una app desaparece | la conserva en el archivo con su fecha |

## 5 · Un consejo para ti

No te ates a una app: ata tu método (respaldo, permiso mínimo, libreta del taller) a ti. Las apps cambian; el método se queda.

## 6 · En esta casa (medido el 31-dic)

- Original: quieto desde 2025-06-18.
- Fork: 2026-07-15.
- Dhizuku y OmniShizuku: hoy.
- La familia está viva hoy; la próxima medición dirá si sigue.

## 7 · Ejercicio de hoy

Anota tu próxima revisión (una fecha, no «algún día»): ____
Y las cinco señales con su valor de hoy para comparar después:
1. ____ 2. ____ 3. ____ 4. ____ 5. ____

---

## 8 · La medición completa en un bloque (cópiala)

```bash
for r in RikkaApps/Shizuku thedjchi/Shizuku iamr0s/Dhizuku krishna3163/OmniShizuku; do
  echo "$r: $(gh api repos/$r --jq '.stargazers_count') estrellas · $(gh api repos/$r --jq '.license.spdx_id') · push $(gh api repos/$r --jq '.pushed_at[:10]')"
done
```

Ese bloque es todo el pulso: cinco líneas (con la lista curada, cinco repos) y su fecha. Guárdalo con la fecha al lado (`$(date -u +%F)`) y en marzo compara: lo que cambió, cambió con nombre y número, no con sensación.

---

## 9 · Qué NO mirar (y por qué)

- Las **estrellas** solas: la popularidad no es salud; un repo famoso puede estar quieto.
- La **portada del README**: puede describir otra versión (pasó: un fork con el README heredado del original).
- Los **comentarios de la tienda**: los escribe cualquiera.
- El **número de forks**: hereda la fama del padre sin decir nada del hijo.

Mira push, licencia y release: los tres datos que no se maquillan fácil.

## 10 · Resumen en una línea

La foto del 31-dic muestra dos repos con push de hoy y Dhizuku con push del 28-dic: el original descansa, un fork empuja, Dhizuku ofrece la otra llave y OmniShizuku reúne las tres. Mide tú mismo con el bloque de arriba y compara en marzo con la fecha al lado, porque lo que no se fecha no se puede auditar.

---

## 🔍 Cómo se verificó

- **Fuente primaria**: API oficial de GitHub, consultada el **2026-12-31**, para cada repo de la familia (estrellas, licencia, último push, temas, release).
- **Licencias**: leídas del árbol (`license.spdx_id` de la API, contrastado con la descripción de cada proyecto).
- **Texto viejo**: extraído de la pieza 109 del archivo (`site/piezas/…omnishizuku…html`, 14.480 caracteres declarados) y reescrito, sin copiar sus cifras sin fecha.
- **Lo que no se midió**: el comportamiento del código de ninguna de las apps. Ninguna ficha de esta casa audita binarios.

## ❓ Preguntas frecuentes

**1 · ¿Shizuku me da root?**
No. Presta permisos de sistema sin tocar el sistema. Es un puente, no una llave maestra.

**2 · ¿Se pierde al reiniciar?**
Sin root, sí: la puerta se cierra y hay que volver a abrirla por ADB inalámbrico.

**3 · ¿Es peligroso?**
Es poder delegado. Peligroso es dárselo a cualquier app sin mirar quién la hizo y qué pide.

**4 · ¿Por qué recomiendas una utilidad con pocas estrellas?**
Porque las estrellas miden popularidad, no mérito. Se recomienda por lo que hace, con la fecha al lado: licencia leída, push de hoy, release publicada, trece temas declarados.

**5 · ¿Y si la utilidad desaparece mañana?**
Por eso se archiva. Lo citado con fecha se puede volver a medir; lo recordado, no.

**6 · ¿Puedo usar dos utilidades a la vez?**
Puedes. Deberías usar una y entenderla antes de sumar la segunda.

**7 · ¿Sirve en Android TV o Wear OS?**
El proyecto lo declara (temas `android-tv`, `wear-os`). No lo he probado en un televisor ni en un reloj: se declara como declaración, no como hecho verificado.

**8 · ¿Por qué hay dos «Shizuku»?**
El original es `RikkaApps/Shizuku` (https://github.com/RikkaApps/Shizuku · ★38.440 · Apache-2.0, quieto desde 2025-06-18); `thedjchi/Shizuku` es un fork vivo (https://github.com/thedjchi/Shizuku · ★7.703 · Apache-2.0). La pieza vieja citaba el fork como «el original»: hoy se distinguen.

**9 · ¿Y Dhizuku?**
Presta permisos de **Device Owner**, otra llave distinta para cosas que Shizuku no alcanza (https://github.com/iamr0s/Dhizuku · ★5.458 al corte · GPL-3.0 · push 2026-12-28).

**10 · ¿Cambió algo desde la pieza de octubre?**
Sí: OmniShizuku https://github.com/krishna3163/OmniShizuku ★10→260 y Apache-2.0→GPL-3.0 (medido 2026-12-31); la lista curada pasó a MIT; Dhizuku 4.066→5.458; y el «original» era un fork. Todo declarado arriba.

## 🧪 Lo que se probó

- Consultas reales a la API de GitHub de los 5 repos (salida usada en las tablas) el 31-dic.
- Lectura del árbol de licencias (SPDX) de cada repo.
- Extracción y lectura completas de la pieza vieja 109 (14.316 caracteres de texto).
- **No se probó**: instalar ninguna app, ni su comportamiento, ni en TV ni en reloj.

## ⚖️ Veredicto

- **Afirmable hoy**: la familia está viva (OmniShizuku y Dhizuku con push de hoy), sus licencias leídas del árbol, y las cifras de la tabla con su fecha.
- **Hipótesis**: que OmniShizuku haga bien lo que dice (no se ha auditado su código).
- **No se sabe**: qué hace exactamente con cada permiso; si TV/Wear funcionan de verdad.

## 🕳️ Huecos declarados

- El contenido de la lista curada no se ha re-medido hoy (cifras del 31-oct citadas con su fecha).
- No se probó en televisión ni reloj.
- No se auditó el código de ninguna utilidad.

## 🔁 Actualización

Medida el **2026-12-31**. Se vuelve a medir la familia antes de citarla otra vez; las cifras de estrellas caducan en semanas. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/RikkaApps/Shizuku
- https://github.com/thedjchi/Shizuku
- https://github.com/iamr0s/Dhizuku
- https://github.com/krishna3163/OmniShizuku
- https://github.com/krishna3163/best_shizuku_apps_for_android_no_root

---

😄 **El meme de la casa**

—Compa, ya tengo el taller completo.
—¿Y qué arreglaste?
—Nada, pero mira to' lo que puedo arreglar.

*(Moraleja: el permiso no es el oficio. Empieza con una app, domínala, y después amplías el taller.)*

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el puente presta el paso; el criterio es tuyo.

---

**Nota del corte (15-dic):** re-hecha desde la pieza 109 del archivo; todas las cifras de repos re-medidas hoy y los cambios declarados.
**Nota pendiente (15-dic):** la lista curada se re-mide en la próxima pasada; su contenido no se ha verificado hoy.


**Nota de la versión privada (15-dic):** 0 enlace(s) se citan por nombre por no ser fuente oficial; la lista completa está en la versión pública.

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
