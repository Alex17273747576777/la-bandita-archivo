# Kisara · clonación, compilación y primeros hallazgos

Fecha: 2026-12-03. Todo lo de aquí está comprobado ejecutando, no leyendo.

## 1. Qué es Kisara (confirmado, no supuesto)

| Hecho | Dato |
|---|---|
| Repo | `ifritraen/kisara`, Apache-2.0, HEAD `d121a8d` del **2026-08-30** |
| Qué es | **Aplicación completa** (lector de manga), fork de **Komikku** → Mihon + TachiyomiSY |
| Tamaño | 4.095 ficheros, 97 MB, 16 módulos Gradle |
| Paquetes | `com.raen.kisara` (+ `.beta`, `.alpha`, `.dev`, `.rt`, `.foss`); `namespace eu.kanade.tachiyomi` |
| Versión | `versionCode 12120`, `versionName 1.21.20` |
| Tipo de variantes | **`buildTypes`** (`debug`, `release`, `releaseTest`, `foss`, `preview`, `alpha`, `benchmark`), **no flavors** |
| Tests | 9 ficheros en todo el repo |

### El README está desactualizado, como sospechabas

Contiene **0 menciones a «Kisara»**: es literalmente el README de Komikku sin tocar, con sus insignias,
su Discord y su licencia. No hay documentación de qué cambia respecto a Komikku, ni de cómo compilarlo.

**Lo que sí tiene** es un `AGENTS.md` de 53 líneas con reglas obligatorias (rama por tarea, i18n por
módulo `KMR`/`MR`/`SYMR`, marcadores `// KMK -->`, y **prohibido correr builds o spotless sin pedirlo**).

---

## 2. Compilación en este entorno: qué hace falta y qué falla

### El entorno no valía de entrada

| Requisito | Estado inicial | Acción |
|---|---|---|
| JDK 17+ | solo **JDK 11** | instalado OpenJDK **21** (Debian 13 no tiene 17 en repos) |
| Android SDK | **ninguno** | instalado `cmdline-tools`, `platforms;android-36`, `build-tools;36.0.0`, `platform-tools` |
| Memoria | **1 GB RAM, 2 vCPU** | añadido **swap de 8 GB**; el build pide `-Xmx4096m` y el daemon moría |

Con eso, `:app:compileDebugKotlin` **pasa**. Este es el techo real de este sandbox: compila, pero no
corre un emulador (sin KVM) ni ejecuta la app.

### Hallazgo 1 — dependencia imposible de resolver (bloquea el build tal cual)

```
Could not find com.github.arkon.FlexibleAdapter:flexible-adapter:c8013533
```

Declarado en `gradle/libs.versions.toml:72`. Comprobado contra JitPack:

| Commit | Estado en JitPack |
|---|---|
| `c8013533` (el que pide Kisara) | **`Error` — «No build artifacts found»** |
| `844a070` | **`ok`** — el artefacto existe |

Y además el **coordinate está mal formado**: JitPack publica `com.github.arkon:FlexibleAdapter:844a070`
(groupId `com.github.arkon`, artifactId `FlexibleAdapter`), mientras el fichero pide
`com.github.arkon.FlexibleAdapter:flexible-adapter`.

Verificado: con `com.github.arkon:FlexibleAdapter:844a070` la compilación de Kotlin **termina sin
errores de resolución ni de código**.

**Consecuencia práctica:** el repositorio, tal como está en `main`, **no se puede compilar sin tocarlo**.
Cualquiera que lo clone se atasca aquí. Es un issue de primera categoría y no una opinión.

### Nota de contexto: Komikku, su upstream, ya lo resolvió de otra forma

`komikku-app/komikku` (rama `master`) usa hoy `eu.davidea:flexible-adapter:5.1.0`, del Maven Central. Es
decir: el fork se quedó con un pin de JitPack de un commit que ya no se construye, mientras su origen
tiró por la dependencia oficial. Esa es la corrección de fondo, no solo cambiar el hash.

---

## 3. Sobre la identidad (dato, no especulación)

- `FelipeGFA` (id **79549074**, creado 2021) y `Awerkori` (id **118941394**, creado 2022) son **dos
  cuentas distintas**. La hipótesis «Felipe = Awerkori» no se sostiene como cuenta de GitHub.
- `FelipeGFA` tiene **20 repos públicos**, varios de ellos origen de la organización:
  `fonte-extensoes` es suyo (no fork) y `ProjectNox-org/manga-fonte-extensoes` **es fork de ese repo**.
  `extensoes` es a su vez fork de `keiyoushi/extensions`.
- **La autoría real de las 1.792 extensiones no es de la organización**: los últimos commits son de
  `FranPratama`, `hazptr`, `FiorenMas`, `24bit192kHz`… y `github-actions[bot]` con mensajes
  **«Sync upstream»**. La organización **mantiene un fork sincronizado**, que es un trabajo distinto
  (y perfectamente válido) al de escribir las extensiones.
- Eso **refuerza el argumento de licencias**: el código de `manga-fonte-extensoes` viene de
  `keiyoushi/extensions` (AGPL-3.0) y está atribuido en `NOTICE`/`LICENSE-APACHE`. Cualquier copia a la
  app (Apache-2.0) arrastra esa cadena.

---

## 4. Qué falta para «probar todas las funcionalidades»

Este sandbox **no puede ejecutar la app**: no hay KVM, así que no hay emulador. Las salidas reales son:

1. **Compilar aquí** (hecho: pasa con el parche de la dependencia) y **ejecutar los 9 tests** que trae.
2. **Instalar el APK** en un dispositivo Android real por ADB, o en un móvil Windows/WSA.
3. **Runner con KVM** (GitHub Actions `ubuntu-latest` lo tiene) para un emulador real, igual que se hizo
   con las mediciones de Kototoro.

Lo que **sí** se puede hacer sin dispositivo, y ya está en marcha: auditoría estática con datos —
dependencias que no resuelven, `proguard-rules.pro` frente a la lista de R8 del propio autor, rutas de
red sin `Usage-Agent`, permisos del manifiesto, y el contraste con Komikku upstream para ver qué se
quedó atrás.

---

## 5. Antes de abrir issues en su perfil: dos filtros

Un issue tiene que ser algo que **le sirva a él**, no una demostración nuestra.

| Filtro | Qué significa |
|---|---|
| **Reproducible por un tercero** | «No compila en `main`» lo es: cualquiera lo verifica en 3 minutos. Un fallo visual en un dispositivo concreto, sin captura ni log, no. |
| **Con causa raíz o, al menos, con la comprobación hecha** | «La dependencia X no existe en JitPack, aquí está el informe del build y el commit que sí existe» es accionable. «No funciona» no. |

Y una regla de cortesía que también es de eficacia: **su `CONTRIBUTING.md` y su `AGENTS.md` mandan**.
Si piden rama por tarea y PR, se hace así; si piden no tocar `main`, no se toca. El objetivo es que el
trabajo le sirva a Felipe, y eso se consigue entrando por su puerta.
