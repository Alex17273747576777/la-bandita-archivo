# Evidencia de ALE-67 · qué hay en disco y cómo se rehace

*Los números de `ALE-67-CIERRE-2026-11-28.md` no se piden por favor: se regeneran. Este documento
dice qué artefacto respalda cada cifra, dónde vive y con qué comando se vuelve a producir.*

---

## 1 · Regla de la casa

Un número sin artefacto es una anécdota. En esta tanda, **cada cifra de la tabla de cierre tiene al
menos un archivo generado por el propio runner** (TRX de .NET, XML de JUnit de Gradle, log de
`flutter test`). Ninguno se escribió a mano.

Los artefactos pesan **13 MB** y **no entran al repositorio**: un archivo que crece 13 MB por tanda
deja de ser archivo y pasa a ser depósito. Lo que sí entra es este documento, los conteos y el
verificador reejecutable. La evidencia bruta se queda en la máquina de trabajo, en
`entorno/evidencia-ale67/`, y se rehace con los comandos de §3.

## 2 · Qué respalda a cada cifra

| Cifra publicada | Artefacto que la respalda | Cómo se lee |
| :--- | :--- | :--- |
| Kavita: 169 / 100 / 3 292 / 102 / 132 | 5 archivos `trx/Kavita.*.Tests.trx` | `<ResultSummary><Counters total=… passed=… failed=…>` |
| Kazumi: 255 en verde | `kazumi-test.log` | última línea: `+255: All tests passed!` |
| mihon: 30 tests, 288 tareas | `xml-mihon/*.xml` (3) + `mihon-rerun.log` | suma de `tests` en los XML; el log dice `288 actionable tasks: 288 executed` |
| Suwayomi: 489 · 488 · 1 | `xml-suwayomi/*.xml` (88) | suma de `tests`/`failures`; el fallo trae el mensaje `HTTP error 403` |
| yokai: 20 tests | `xml-yokai/*.xml` (5) | suma de `tests` |
| extensions-source: 158 tests | `xml-extensions-source/*.xml` (13) | suma de `tests` |
| Checksums: 4 de 4 byte a byte | `checksums-byte-a-byte-2026-11-28.json` | campo `sha256_calculado` vs `sha256_api` vs `sha256_proyecto` |

**Total de XML/TRX: 109 archivos**, cada uno con su conteo prueba por prueba. Los logs de build
(`mihon-rerun.log`, `yokai-test.log`, `extensions-source-test.log`) traen además el comando exacto en
su primera línea útil y el resumen final.

## 3 · Cómo se rehace, repo por repo

Todos los comandos se ejecutaron en este orden y con **una sola compilación grande a la vez**: la
máquina tiene 1,9 G de memoria y 2 vCPU, y dos builds simultáneos la tumban.

```bash
# 1 · Kavita (.NET 10)
export DOTNET_ROOT=/var/tmp/tc/dotnet10 PATH=/var/tmp/tc/dotnet10:$PATH
cd /var/tmp/ref/Kavita
for p in Kavita.Common.Tests Kavita.Models.Tests Kavita.Services.Tests Kavita.Database.Tests Kavita.Server.Tests; do
  dotnet test $p/$p.csproj -m:1 -p:UseSharedCompilation=false \
    --logger "trx;LogFileName=$p.trx" --results-directory "$EVID/trx"
done

# 2 · Kazumi (Flutter 3.50.1)
export PATH=/var/tmp/tc/flutter/bin:$PATH PUB_CACHE=/var/tmp/pubcache
cd /var/tmp/ref/Kazumi && flutter test --reporter expanded

# 3 · mihon (Gradle 9.9.2 · JDK 21 · Android SDK 36)
export JAVA_HOME=/usr/lib/jvm/java-21-openjdk-amd64 \
       ANDROID_HOME=/var/tmp/tc/android-sdk ANDROID_SDK_ROOT=/var/tmp/tc/android-sdk
cd /var/tmp/ref/mihon && ./gradlew --no-daemon --rerun-tasks :app:testDebugUnitTest --console=plain

# 4 · Suwayomi-Server
cd /var/tmp/ref/Suwayomi-Server && ./gradlew --no-daemon :server:test --console=plain

# 5 · yokai  (ojo: NO existe testDebugUnitTest; hay dos sabores)
cd /var/tmp/ref/yokai && ./gradlew --no-daemon :app:testStandardDebugUnitTest --console=plain

# 6 · extensions-source (solo el módulo core)
cd /var/tmp/ref/extensions-source && ./gradlew --no-daemon :core:test --console=plain

# 7 · Checksums byte a byte (descarga, calcula, compara y borra)
python3 tools/verificar_checksums_byte.py
```

## 4 · Los tres ajustes de entorno sin los cuales nada de esto corre

Estos tres no son consejos: son la diferencia entre «falla» y «pasa» en esta máquina.

1. **`~/.gradle/gradle.properties`** debe tener `org.gradle.jvmargs=-Xmx2300m -XX:MaxMetaspaceSize=640m`
   (y `org.gradle.parallel=false`, `org.gradle.workers.max=1`). Viene con 1 GiB por defecto y **pisa**
   al `gradle.properties` del proyecto; con 1 GiB, Kotlin aborta con «Not enough memory to run
   compilation» y el mensaje engaña: parece un problema del repo.
2. **Swap de 6 G** (`swapfile`), porque sin él el compilador de Kotlin muere con código 137.
3. **Disco**: antes de empezar, comprobar `df -h /`. Con el disco al 100 % Gradle falla al escribir
   `fileHashes.bin` y el error no menciona el disco por ningún lado.

## 5 · Lo que este documento no hace

No sustituye al acta: la interpretación de los números —qué se afirma, qué no y por qué— está en
`docs/ALE-67-CIERRE-2026-11-28.md`. Aquí solo se dice **dónde está la prueba y cómo se rehace**, que
es la parte que se puede auditar.
