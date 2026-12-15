# Publicación 07 · Shizuku y OmniShizuku: el puente sin root, medido hoy

La Bandita · 15 de diciembre de 2026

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

**Qué es.** La re-verificación y ampliación de la pieza sobre la utilidad que habla con Shizuku: el puente que presta permisos de sistema a otras apps sin root. Todo re-medido el 15-dic-2026 contra la API oficial.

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

- Shizuku original https://github.com/RikkaApps/Shizuku · ★36.726 · Apache-2.0 · último push 2025-06-18 (callado).
- `thedjchi/Shizuku` (fork) https://github.com/thedjchi/Shizuku · ★7.417 · Apache-2.0 · push 2026-07-15 (vivo).
- La casa aplica: Shizuku = `adb shell`, no root; el texto de la interfaz no puede decir «root».

---

# La Bandita 76 · La familia y la ficha de hoy, medidas el 15-dic-2026

*Cada número de esta tabla se consultó hoy en la API oficial. El que cambió desde la pieza anterior lleva su nota.*

---

## 1 · La familia, hoy

| Repo | Estrellas hoy | Licencia (del árbol) | Último push | Nota |
|---|---:|---|---|---|
| `RikkaApps/Shizuku` (original) | 36.726 | Apache-2.0 | 2025-06-18 | https://github.com/RikkaApps/Shizuku · el original, callado desde hace un año |
| `thedjchi/Shizuku` (fork) | 7.417 | Apache-2.0 | 2026-07-15 | https://github.com/thedjchi/Shizuku · vivo; la pieza vieja lo citaba como «el original» |
| `iamr0s/Dhizuku` | 4.983 | GPL-3.0 | 2026-12-15 | https://github.com/iamr0s/Dhizuku · el apoderado; vivo hoy |
| `krishna3163/OmniShizuku` | **143** | **GPL-3.0** | 2026-12-15 | https://github.com/krishna3163/OmniShizuku · **★10 → 143 y Apache-2.0 → GPL-3.0** respecto a la pieza vieja |
| `krishna3163/best_shizuku_apps_for_android_no_root` | 202 | **MIT** | 2026-12-15 | **https://github.com/krishna3163/best_shizuku_apps_for_android_no_root · la pieza vieja decía «sin archivo; README CC BY-SA»** |

**Los dos cambios se declaran, no se esconden:** las licencias de OmniShizuku y de la lista curada no coinciden con lo medido el 31-oct. O el proyecto las cambió, o la medición vieja leía otra cosa (la propia pieza contaba que su medidor se corrigió por leer un «MIT» de una tabla). Hoy manda la lectura del árbol de hoy.

## 2 · La ficha de OmniShizuku, medida hoy

- `krishna3163/OmniShizuku` https://github.com/krishna3163/OmniShizuku · ★143 · GPL-3.0 · creado 2026-10-24 · rama `main`
- Último push: **2026-12-15** (hoy)
- Lenguaje: Kotlin · 13 temas declarados: adb, android, android-app, android-tv, device-owner, dhizuku, kotlin, shizuku, shizuku-adb, shizuku-android, shizuku-start, wear-os, wireless-adb
- Release `latest` publicada el 2026-12-10 con varios APK: `01-omnishizuku-latest-universal-release.apk`, `…arm64-v8a…`, `…armeabi-v…` (entre otros)
- Descripción: «An open-source Android utility for Shizuku, ADB, and Dhizuku workflows…»

Lo que **no** se ha auditado: su código. No se sabe qué hace exactamente con cada permiso que pide. Se dice antes de instalarlo, no después.

## 3 · Lo que cambió desde la pieza vieja (declaración de cambios)

| Dato | Pieza vieja (31-oct) | Hoy (15-dic) |
|---|---|---|
| OmniShizuku (estrellas) | 10 | **143** |
| OmniShizuku licencia | Apache-2.0 | **GPL-3.0** |
| Shizuku «original» citado | `thedjchi` 6.642 | el original real es `RikkaApps` 36.726; `thedjchi` es el fork 7.417 (URLs en la tabla de arriba) |
| Dhizuku (estrellas) | 4.066 | 4.983 |
| Lista curada (estrellas) | 158 | 202 |
| Lista curada licencia | «sin archivo; README CC BY-SA» | **MIT** |

Re-medir no es desconfiar de lo anterior: es la única forma de que lo publicado siga siendo cierto.

## 4 · Cómo lo compruebas tú

```bash
gh api repos/krishna3163/OmniShizuku --jq '.stargazers_count, .license.spdx_id, .pushed_at'
gh api repos/RikkaApps/Shizuku --jq '.stargazers_count, .pushed_at'
```

Si tus números no coinciden con los de la tabla, la tabla está vieja y se corrige: es la regla.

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

OmniShizuku publica sus APK en sus releases (`latest` del 2026-12-10, con universal, arm64-v8a, armeabi-v7a…). Descarga el **release**, no el debug, salvo que vayas a depurar algo. Elige la arquitectura de tu teléfono (casi siempre `arm64-v8a`).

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

El 31-oct-2026 se midió: **1.273 repositorios citados**, de ellos **42 muertos (404)** y **234 sin licencia declarada**. Hoy (15-dic) la lista curada está viva (https://github.com/krishna3163/best_shizuku_apps_for_android_no_root · ★202 · MIT · push de hoy), pero **su contenido no se ha re-medido** en esta pasada: esas cifras llevan la fecha del 31-oct y se citan como tales.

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

- La lista curada: https://github.com/krishna3163/best_shizuku_apps_for_android_no_root · ★202 · MIT · push 2026-12-15 (hoy).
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

## 🔍 Cómo se verificó

- **Fuente primaria**: API oficial de GitHub, consultada el **2026-12-15**, para cada repo de la familia (estrellas, licencia, último push, temas, release).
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
El original es `RikkaApps/Shizuku` (https://github.com/RikkaApps/Shizuku · ★36.726 · Apache-2.0, quieto desde 2025-06-18); `thedjchi/Shizuku` es un fork vivo (https://github.com/thedjchi/Shizuku · ★7.417 · Apache-2.0). La pieza vieja citaba el fork como «el original»: hoy se distinguen.

**9 · ¿Y Dhizuku?**
Presta permisos de **Device Owner**, otra llave distinta para cosas que Shizuku no alcanza (https://github.com/iamr0s/Dhizuku · ★4.983 hoy · GPL-3.0 · push 2026-12-15).

**10 · ¿Cambió algo desde la pieza de octubre?**
Sí: OmniShizuku https://github.com/krishna3163/OmniShizuku ★10→143 y Apache-2.0→GPL-3.0 (medido 2026-12-15); la lista curada pasó a MIT; Dhizuku 4.066→4.983; y el «original» era un fork. Todo declarado arriba.

## 🧪 Lo que se probó

- Consultas reales a la API de GitHub de los 5 repos (salida usada en las tablas) el 15-dic.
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

Medida el **2026-12-15**. Se vuelve a medir la familia antes de citarla otra vez; las cifras de estrellas caducan en semanas. Vigencia del dato: 30 días.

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
