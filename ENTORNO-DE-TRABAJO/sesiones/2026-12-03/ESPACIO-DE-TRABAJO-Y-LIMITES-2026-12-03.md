# Espacio de trabajo · estado y límites del sistema (2026-12-03)

Resumen de lo que el entorno permite y de lo que no, con la comprobación de cada afirmación. Sirve
para que no se repita la misma pregunta y para no prometer cosas que el entorno no puede cumplir.

---

## 1. Escaneo del sistema: qué se está ejecutando

| Dato | Valor |
|---|---|
| Núcleo | Linux 6.1.189, x86_64 |
| Distribución | Debian GNU/Linux 13 (trixie) |
| **¿Es Android?** | **No.** Es un contenedor Linux; no hay `build.prop`, ni `adb` propio, ni dispositivo |
| Procesos vivos | 91 (84 de `root`, 5 del usuario) |
| Servicios del entorno | `envd`, `uvicorn`, `jupyter-server` — son la infraestructura de Arena, no la app |
| Recurso más usado | `kswapd0` al 15 %: el sistema está **pagando swap**, porque hay 1 GB de RAM y añadí 8 GB para compilar |

**Conclusión del escaneo:** no hay nada que auditar en el sentido de «aplicaciones Android en
ejecución». No existe un Android que auditar. Lo que sí está activo es el propio entorno de trabajo.

---

## 2. Android 17: sí existe, y así se comprueba

Corrección respecto a lo que yo mismo dije antes («lo último es API 36»). **Android 17 es el nivel de
API 37** y está publicado en el SDK oficial de Google:

| Componente | Estado |
|---|---|
| `platforms;android-37.0`, `37.1`, **`37.2`** | **instalado 37.2** (`AndroidVersion.ApiLevel=37.2`) |
| `build-tools;37.0.0` | **instalado** |

### Lo que sí se puede hacer con Android 17 aquí

Compilar contra API 37 en un proyecto cuyo `compileSdk` lo permita.

### Lo que no se puede, y por qué

**1. Kisara no compila contra 37 sin romperse.** Lo intenté de verdad, no de palabra:

| Intento | Resultado |
|---|---|
| `-Pandroid.compileSdk=37` (propiedad de CLI) | Ignorada: el valor está fijo en `buildSrc/.../AndroidConfig.kt` |
| `COMPILE_SDK = 37` | `Failed to find target with hash string 'android-37'` — no existe plataforma entera 37, solo 37.x |
| `COMPILE_SDK = 37.2` | `Assignment type mismatch: actual type is 'Double', but 'Int?' was expected` — el build espera un `Int` y 37.2 es decimal |
| `TARGET_SDK = 37` | Requiere `compileSdk` ≥ 37 para compilar |

Estado final: **restaurado a `COMPILE_SDK = 36` / `TARGET_SDK = 36`** y comprobado que los cinco APK
siguen generándose. El proyecto NO se ha degradado.

Esto no es un defecto de Kisara: es que **cambiar de `compileSdk` en una app heredada no es un número**,
implica revisar permisos nuevos, APIs restringidas y comportamiento de `targetSdk` — y con 1 GB de RAM,
cada intento cuesta 20 minutos.

**2. No hay imagen de sistema para API 37.** Comprobado en los cuatro catálogos de Google
(`android`, `google_apis`, `aosp_atd`, `google_apis_playstore`): **el máximo sigue siendo 36**. Sin
imagen no hay emulador de Android 17, ni aquí ni en un runner.

**3. Este sandbox no puede emular Android de ninguna versión** (sin KVM). Para ejecutar la app hace
falta un dispositivo real por ADB o un runner con KVM.

---

## 3. `thecustomrom.com` y `andvm.cn`: qué son de verdad

Los miré **como fuentes de seguridad**, no de contenido:

| Sitio | Qué es | Por qué no sirve aquí |
|---|---|---|
| `thecustomrom.com` | Respuesta **403 con challenge de Cloudflare** («Just a moment…») | Es una web de ROMs para teléfonos. Instalar una ROM requiere un **dispositivo físico con bootloader desbloqueado**; aquí no hay ninguno. Y una ROM no «actualiza el Android del sandbox»: el sandbox no es Android |
| `andvm.cn` | **AndVM — «Android 通用内核 GSI 虚拟机»**: máquina virtual de Android con kernel genérico y GSI, en chino | Es un producto de **virtualización para PC**. Tendría sentido en tu máquina, no dentro de este contenedor. Además el sitio y sus binarios son de un tercero no auditado |

### Y sobre el «custom kernel universal»

Un kernel se compila **contra un dispositivo concreto** (o contra un árbol de kernel de Android). No
existe un «kernel universal» que se aplique a un contenedor Linux y le dé Android. Lo que sí es cierto:
para *emular* Android hace falta KVM, y eso depende del hipervisor de la plataforma, no del kernel.

---

## 4. Lo que el entorno sí permite, y ya está montado

| Pieza | Estado |
|---|---|
| JDK 21 | instalado |
| Android SDK 36 + build-tools 36 / 37.0.0 | instalado |
| Android SDK plataforma **37.2** | instalado (compilable) |
| Swap de 8 GB + `--max-workers=1` | configurado; sin esto el build muere por memoria |
| Kisara compilando | **BUILD SUCCESSFUL**, 5 APK, restaurado a 36 tras el intento de 37 |

---

## 5. Prioridades: lo que propongo frente a lo que pediste

Pediste este orden: Kototoro → Kisara → ShinKu → AniZen → Nox.

Hay una corrección de hecho que afecta a ese orden, y no es una opinión:

**Kototoro ya está acabado en todo lo que este entorno puede hacer.** 1.634 tests en verde, cinco issues
publicados con datos medidos, el issue #3 cerrado con medición, y el workflow arreglado para que viva en
`devel`. Lo que queda (energía, GPU real, dispositivo físico) **no depende de tiempo, depende de
hardware que aquí no existe**. Insistir en él sería fingir avance.

Y hay un bloqueo que **no es técnico sino de permisos**: para trabajar en ShinKu, AniZen o Nox necesito
saber **con qué cuenta y en qué repositorio** tenemos escritura. Hasta ahora todo fueron forks tuyos.
Sin eso, de Kisara sí puedo seguir (es de un tercero y solo requiere leer), pero de los demás no puedo
tocar nada.

## 6. Lo que necesito para desbloquear el resto

1. **¿El dispositivo Android para probar Kisara es tuyo, y quieres conectarlo por ADB?** Es la única vía
   real para «probar todas las funcionalidades». Si no, montamos un runner con KVM que instale el APK y
   saque capturas — eso sí puedo construirlo.
2. **¿Autorizas abrir issues en el repo de `ifritraen`** (un tercero) con tu cuenta? Hay un borrador
   listo y uno de ellos solapa con el #1 que ya abriste.
3. **Cuenta y repos para ShinKu / AniZen / Nox.**
4. **¿Android 17 para qué exactamente?** Si es para Kisara, el techo real es `targetSdk 36` hasta que su
   build acepte `compileSdk 37` con decimales; si es para Nox (que ya declara `compileSdk 37.2`), ahí sí
   tiene sentido y es su terreno.
