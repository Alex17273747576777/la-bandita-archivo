# Borradores de issue para `ifritraen/kisara`

Regla que me he puesto: **solo lo que he reproducido yo**, con la comprobación escrita y el arreglo
propuesto. Nada de «no funciona» ni de listas de deseos. Y en su idioma de trabajo: el repo está en
inglés, sus issues también.

Antes de publicar: **`ifritraen` no es Felipe ni Awerkori** (cuenta de 2021, 68 repos). Es un tercero.
Y ya tiene un issue abierto (#1, de tu cuenta, sobre el README) **con dos comentarios** — conviene leer
qué contestó antes de abrir más.

---

## Issue A — el build no compila desde `main` (bloqueante)

**Título:** `build: main does not resolve its FlexibleAdapter dependency, so a fresh clone cannot build`

```markdown
## What happens

A fresh clone of `main` (`d121a8d`) fails before compiling any Kotlin:

    Could not find com.github.arkon.FlexibleAdapter:flexible-adapter:c8013533
    Required by: project ':app'

Declared at `gradle/libs.versions.toml:72`.

## Why it cannot be fixed by retrying

JitPack reports the pinned commit as **`Error — No build artifacts found`**:

    $ curl https://jitpack.io/api/builds/com.github.arkon/FlexibleAdapter/c8013533
    { "version": "c8013533", "status": "Error",
      "message": "No build artifacts found", ... }

The artifact simply does not exist for that commit, so no repository configuration will find it.

There is a second, independent problem: the coordinate is malformed. JitPack publishes this library as
`com.github.arkon:FlexibleAdapter` (groupId `com.github.arkon`, artifactId `FlexibleAdapter`), not
`com.github.arkon.FlexibleAdapter:flexible-adapter`.

## What I verified

With `com.github.arkon:FlexibleAdapter:844a070` — a commit JitPack reports as `ok` — `:app:compileDebugKotlin`
resolves and compiles, and `:app:assembleDebug` produces all five APKs. So the only blocker is the
dependency coordinate, not the code.

## Suggested fix

Upstream Komikku already dropped the JitPack pin for the official artifact:

    eu.davidea:flexible-adapter:5.1.0

That removes the JitPack build from the critical path entirely, which is more robust than pinning a
different JitPack commit that could also be rebuilt or removed.

## Environment (for reproduction)

Debian 13, OpenJDK 21, Android SDK 36, Gradle 9.3.1 (wrapper), 8 GB swap because the build asks for
`-Xmx4096m`. Nothing project-specific beyond the dependency change.
```

---

## Issue B — el README no permite saber qué es la app

**Título:** `docs: README is still Komikku's, so nobody can tell what Kisara changes`

```markdown
## What happens

`README.md` contains **zero** occurrences of the string "Kisara". It is Komikku's README verbatim:
its badges, its Discord invite, its download links, its license line. Someone arriving from the repo
name learns what Komikku is, not what Kisara is.

## Why it matters and why it is cheap

The repository also carries `AGENTS.md`, which tells any AI agent working here how to build, branch and
localise — but a *person* has no equivalent. The cheapest possible fix is a short section listing what
this fork changes relative to Komikku, pointing at `AGENTS.md` for the workflow, and correcting the
download/Discord links so they do not send readers to another project.

## What I am not asking for

Not a roadmap, not a feature list of what is planned. Only what exists today.
```

> Nota para nosotros: este **solapa con el issue #1 que ya abriste tú** («list the options that actually
> exist in the app»). No hay que duplicarlo: si él responde allí, este borrador sobra. Es el mismo tema
> desde otro ángulo y publicarlo aparte sería ruido.

---

## Issue C — los APK de debug pesan 187–579 MB

**Título:** `build: debug APKs are 187–579 MB, and 579 MB exceeds what most distribution paths accept`

```markdown
## Measured

`:app:assembleDebug` on `main` (with the dependency fix from the other report) produces:

| Variant | Size |
|---|---|
| app-arm64-v8a-debug.apk | 213 MB |
| app-armeabi-v7a-debug.apk | 187 MB |
| app-x86-debug.apk | 221 MB |
| app-x86_64-debug.apk | 230 MB |
| app-universal-debug.apk | **579 MB** |

## Why it is worth a look before release

The universal APK is above the 100 MB single-file limit that most upload and sharing paths enforce, and
it is also larger than a debug build needs to be. The likely contributors are the per-ABI native
libraries and uncompressed assets being packaged into one universal artifact.

## What I have not verified

I have not profiled *which* entries account for the size, so I am not claiming a specific cause. If it
is useful, I can produce the per-entry breakdown (`unzip -l` grouped by top-level directory and by
`lib/<abi>`) and attach it here.
```

---

## Lo que NO voy a publicar todavía, y por qué

| Candidato | Por qué espera |
|---|---|
| «El README está desactualizado» duplicado con #1 | Ya está abierto por ti; duplicarlo resta |
| Quejas de UI o de comportamiento en uso | **No he ejecutado la app**: este sandbox no tiene KVM ni emulador. Sin log ni captura, sería una opinión |
| Versión desfasada respecto a Komikku | Requiere un diff real contra el upstream actual, y eso es trabajo, no una frase |
| Roturas de R8 en release | Su `docs/r8_extension_breakage_analysis.md` ya lo documenta; un issue nuestro solo repetiría su propio análisis |

## Antes de publicar cualquiera

1. **Leer los 2 comentarios del issue #1** (los dejó él o alguien de su parte).
2. **Confirmar que abrimos issues en el repo de un tercero con tu cuenta** — es tu reputación, no la mía.
3. Decidir el idioma: están en inglés, así que en inglés.
