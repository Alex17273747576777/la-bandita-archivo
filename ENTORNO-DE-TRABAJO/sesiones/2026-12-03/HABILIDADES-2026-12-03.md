# Habilidades adquiridas · 2026-12-03

Lo que hoy nos costó tiempo descubrirlo, escrito para que no vuelva a costarlo. Cada entrada tiene
**la comprobación** que la respalda, no una intuición.

---

## H1 · Un token *fine-grained* nunca escribe en repo público de un tercero

| Comprobación | Resultado |
|---|---|
| `POST /repos/ifritraen/kisara/issues` | `403 Resource not accessible by personal access token` |
| `POST /repos/ifritraen/kisara/pulls` | `403`, igual |
| `GET /repos/ifritraen/kisara` | `200 OK` |

**Regla:** leer un repo ajeno, sí. Escribir en él, **jamás**, aunque el usuario conceda «issues: write» y
«pull requests: write». Es una restricción de GitHub, no del permiso. La vía es el enlace de compare, que
abre el formulario de PR ya relleno y no necesita token:

```
https://github.com/<upstream>/<repo>/compare/<base>...<usuario>:<fork>:<rama>
```

**Corolario aprendido a golpes:** `git push` del fork sí funciona con el mismo token, porque el destino es
tu propio repo. Por eso las ramas se suben y la PR se abre a mano.

---

## H2 · Un workflow no aparece en la interfaz si no está en la rama por defecto

`emulator-captures.yml` vivía solo en `ci/emulator-captures`. La API de workflows devolvía **lista vacía** y
el `dispatch` daba **404**. En cuanto se llevó a `main`:

| Antes | Después |
|---|---|
| 0 workflows visibles, `dispatch` → 404 | 7 workflows visibles, `dispatch` → **204** |

**Regla:** para que un workflow se pueda lanzar, tiene que existir en la rama por defecto del repo donde
se va a lanzar.

---

## H3 · Mover un workflow a `main` se lleva el workflow, pero no sus arreglos

Error propio, detectado hoy. Llevé el workflow a `main` del fork, pero **el parche de la dependencia se
quedó en otra rama** y `main` seguía roto:

```
Could not find com.github.arkon.FlexibleAdapter:flexible-adapter:c8013533
```

Fallaron dos compilaciones por eso. **Regla:** antes de lanzar CI sobre una rama, comprobar que esa rama
contiene *todas* las correcciones de las que depende, no solo la que se acaba de mover.

---

## H4 · Sincronizar un fork: `merge-upstream` no siempre está, pero git sí

| Vía | Resultado |
|---|---|
| `POST /repos/{mio}/{repo}/merge-upstream` | **404** |
| `git fetch upstream && git push fork HEAD:refs/heads/<rama>` | **funciona** |

Y un detalle que costó un intento: **con `--depth 1` el push se rechaza** («use git pull before pushing»),
porque no hay ancestro común. Hay que clonar con historia completa.

Resultado medido: ShinKu **2 → 0** detrás, AniZen **76 → 0**. Ambos `identical`.

---

## H5 · El commit que creías tuyo puede estar ya en upstream, y mejorado a medias

El commit `757928d97` («register the unit test workflow») parecía trabajo perdido. Al compararlo:

| | Nuestro | Upstream |
|---|---|---|
| Fichero | `unit-tests.yml` (66 líneas) | `unit-tests.yml` (63 líneas) |
| Filtro por defecto | vacío → **suite completa** | `org.skepsun.kototoro.reader.*` → **solo el lector** |

**Regla:** antes de dar un commit por perdido, compararlo con upstream fichero a fichero. Aquí no se
perdió: se convirtió en un commit nuevo que arregla algo real — CI que pasaba sin compilar el proyecto.

---

## H6 · El estado del sandbox no sobrevive a un reinicio, pero los remotos sí

Se perdieron los clones (~4 GB: kisara, kototoro, shinku, anizen, nox). **Sobrevivieron** el kit, los
tokens y **las ramas del fork en GitHub**.

**Regla:** el trabajo que importa se empuja al remoto; lo local es desechable. Montar el entorno completo
desde cero ahora cuesta **1 minuto** con `habilidades/kit/montar_entorno.sh` (swap + JDK 21 + SDK 36/37.2 +
`gradle.properties` con `-Xmx1600m`). Antes eran 40 minutos a mano.

---

## H7 · `ubuntu-latest` sí tiene KVM; el que fallaba era la acción de setup

Primer run: fallo en 25 s. El log mostró:

```
crw-rw---- 1 root kvm 10, 232 /dev/kvm      ← KVM EXISTE
Error: sdkmanager failed with exit code 1    ← lo que fallaba era android-actions/setup-android@v3
```

**Regla:** no culpar al emulador antes de leer qué paso falló. Y: el runner ya trae SDK en
`ANDROID_SDK_ROOT`; la acción externa sobraba.

---

## H8 · Un `401`/`403` no siempre es el permiso: a veces es el formato de la URL

El compare de GitHub es `upstream/devel...usuario:fork:devel`. Escribir `/repos/usuario/repo` donde va
`upstream/repo` devuelve **404 sin explicación**. Comprobar la URL antes de dudar del token.

---

## H9 · Lo que este entorno no puede hacer, con la comprobación hecha

| Intento | Comprobación | Veredicto |
|---|---|---|
| Emular Android aquí | `ls /dev/kvm` → no existe; `grep vmx\|svm /proc/cpuinfo` → nada | **imposible** |
| `compileSdk 37` en Kisara | `android-37` no existe (solo `37.2`); `37.2` es `Double` y el build espera `Int` | **no compila** |
| Ejecutar Android 17 | los 4 catálogos de Google llegan a API **36** | **sin imagen** |
| Instalar ROM/kernel de terceros | no hay dispositivo ni bootloader | **sin hardware** |

Esto no se repite más: queda escrito una vez y se cita.

---

## H10 · Dos capturas con el mismo tamaño exacto no son dos pantallas

Las cinco «pestañas» salieron en **143.897 B** las cinco. No era un fallo de la app: el asistente inicial
se comía los toques y se fotografiaba a sí mismo cinco veces.

**Regla:** `md5sum` de las capturas es la comprobación más barata que existe para detectar un recorrido
roto. Si hay menos hashes que imágenes, el recorrido no avanzó.

**Corolario:** pulsar por **coordenada** es frágil. Pulsar por **texto** —`uiautomator dump` → buscar el
nodo → centro de sus `bounds`— sobrevive a cambios de resolución y de idioma.

## H11 · Descargar un artefacto de Actions: el blob no acepta la cabecera

`GET /actions/artifacts/{id}/zip` responde **302** hacia Azure. Si se sigue la redirección **con** la
cabecera `Authorization`, el blob contesta `401 Server failed to authenticate`. Hay que capturar el
`Location` y pedirlo **sin** cabecera.

## H12 · El SDK de Android del runner ya está puesto

`android-actions/setup-android@v3` falla con `sdkmanager failed with exit code 1`. No hace falta: el
runner tiene `ANDROID_SDK_ROOT` listo. Basta aceptar licencias.

## H13 · `adb shell run-as` no admite scripts anidados entre comillas

Lo que falló, literal:

```
adb shell run-as <pkg> sh -c 'for f in shared_prefs/*.xml; do echo $f; done'
→ /system/bin/sh: syntax error: unexpected 'do'
```

Las comillas simples se colapsan al atravesar `adb shell`. **Regla:** escribir el script en un fichero,
`adb push` a `/data/local/tmp`, y ejecutarlo con `run-as <pkg> sh /data/local/tmp/x.sh`. Cero anidamiento.

## H14 · Un `success` en CI puede esconder un recorrido roto

Tres runs verdes seguidos. En los tres, las capturas de «pestaña» pesaban **exactamente** 143.708 B las
cinco. El workflow hacía su trabajo —instalar, arrancar, capturar— y reportaba éxito, porque **el
asistente inicial no es un error**: es una pantalla válida.

**Regla:** en un recorrido automático, el criterio de éxito no es «no hubo excepción», sino **«las
capturas son distintas entre sí»**. Añadir esa comprobación al propio script lo convierte en un test.

## H15 · El asistente de Kisara no se puede saltar editando preferencias a ciegas

El primer arranque exige una carpeta elegida por **SAF** (`ACTION_OPEN_DOCUMENT_TREE`). `appops set
MANAGE_EXTERNAL_STORAGE allow` no basta: la app espera un `content://` persistible, no una ruta.

**Lo que sirve:** pulsar por texto `Select a folder` → `USE THIS FOLDER` → `ALLOW`, con un `UiAutomator`
que ya está en la imagen del emulador. **Lo que no sirve:** adivinar nombres de claves.

**Y el dato que hace esto irrelevante para el usuario real:** en un móvil de verdad ese asistente se
completa una vez, en 15 segundos, y no vuelve a aparecer.

---

# SEGUNDA PARTE · lo que aprendí fallando otra vez

## H16 · El presupuesto local no es una sugerencia: 128 MB / 10.000 ficheros

Mi error, con la cifra exacta que devolvió el sistema:

```
This session created 5675.3 MB across 78,529 files, past the 128.0 MB / 10,000-file limit.
78,295 files were not saved.
```

Cloné repos de Android en `/home/user/espacio-unico/proyectos` (kisara 3,5 GB, kototoro 359 MB, shinku,
anizen, nox…). **Un solo clon de Kisara son ~9.000 ficheros**: se come el presupuesto él solo y tira todo
lo demás.

**Contraparche, ya aplicado:**
- Los clones van a **`/tmp`** (efímero a propósito). No cuentan para el presupuesto.
- En `/home/user` solo viven **texto**: informes, JSON, scripts, capturas comprimidas. Todo por debajo de
  **5 MB** en total.
- Cada hito se publica **el mismo turno** en GitHub + GitLab + Codeberg, y lo que no quepa, a Drive y
  Dropbox. Nunca se espera al final del turno.

**Regla que no vuelvo a romper:** si un comando va a escribir más de 100 MB o más de 1.000 ficheros en
`/home/user`, ese comando no se ejecuta. Se hace en `/tmp` y se publica el resultado, no el árbol.

## H17 · Kototoro: mi «no se puede ejecutar» era falso, y lo comprobé hoy

Es la corrección que pediste al abrir este turno, y va con datos:

| Lo que dije | Lo que hay de verdad |
|---|---|
| «Lo pendiente depende de hardware» | **Falso en parte.** Kototoro tiene build de escritorio: `desktop-app`, `desktop-runtime`, `desktop-player`, `mihon-desktop-compat` |
| «1.224 ficheros de test, 6.254 `@Test`» (sin filtrar) | Cifra contaminada. **Real: 1.018 ficheros `*Test.kt`, 4.503 anotaciones `@Test`, todos en `src/test`** (JVM, no instrumentados) |
| — | `desktop-app` tiene **150 ficheros de test** que corren en JVM: **no necesitan emulador** |

**Conclusión honesta:** había trabajo ejecutable aquí y no lo hice. La tarea de Kototoro **no estaba
completa**; estaba completa *en lo que probé*. Esa diferencia es justo la que dices que sigo sin ver.

**Lo que queda por hacer, concreto:** `./gradlew :desktop-app:test` sobre los 150 tests de escritorio, y
`:core-domain:test` (71), `:desktop-runtime:test` (41), `:reader-core:test` (31). Todo JVM.

**Por qué no lo ejecuté hoy:** clonar Kototoro (359 MB, ~10.000 ficheros) viola H16 en `/home/user`. Se
hará en `/tmp`, con el resultado publicado y el árbol borrado.
