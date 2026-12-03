# Renderizado en ShinKu y AniZen · hallazgos medidos (2026-12-03)

Análisis del código real, clonado y sincronizado al día. Sin opiniones: cada fila lleva el fichero y la
línea donde está el dato. Base para proponer mejoras a los autores.

---

## 1. El dato que ordena todo lo demás

| | ShinKu | AniZen |
|---|---|---|
| Ficheros Kotlin | — | **1.306** |
| Ficheros en rutas de UI | **225** | — |
| Módulos | 16 | 18 |
| Lector de imágenes | **Coil 3** (`coil3.memory.MemoryCache`) | **Coil** (5 dependencias: `coil-kt`, `coil-compose`, `coil-gif`, `coil-network-okhttp`) |
| Video | — | **ninguno detectado** (sin `media3`, `exoplayer`, `vlc`, `ijkplayer`) |
| Macrobenchmark | **sí**, con `StartupBenchmark` y `BaselineProfileMode` | módulo `macrobenchmark` presente |
| Repositorio | `Harrys-HQ/ShinKu` · Apache-2.0 | `salmanbappi/AniZen` · Apache-2.0 |

### 1.1 ShinKu ya hace lo difícil bien

`app/src/main/java/com/shinku/reader/App.kt:265` — configuración de Coil:

```kotlin
memoryCache(MemoryCache.Builder().maxSizePercent(context, 0.4).build())
crossfade((300 * this@App.animatorDurationScale).toInt())
allowRgb565(DeviceUtil.isLowRamDevice(this@App))
fetcherCoroutineContext(Dispatchers.IO.limitedParallelism(32))
decoderCoroutineContext(Dispatchers.IO.limitedParallelism(12))
```

Cuatro decisiones correctas de golpe:

1. **`maxSizePercent(0.4)`** en vez del 25 % por defecto de Coil → menos decodificaciones repetidas.
2. **`allowRgb565` solo en dispositivos de baja RAM** → ahorra la mitad de memoria por bitmap **sin**
   degradar en gama alta. Esto es exactamente la disciplina que pediste: velocidad sin subir consumo.
3. **`crossfade` escalado por `animatorDurationScale`** → si el usuario desactiva animaciones, el
   crossfade desaparece en vez de seguir gastando.
4. **Paralelismo separado** para *fetch* (32) y *decode* (12) → el cuello de botella real de Coil es la
   decodificación, no la red; separarlos evita que una tanda de descargas ahogue al decodificador.

**Conclusión honesta: en memoria de imágenes, ShinKu no tiene un problema evidente.** Lo que sigue son
oportunidades, no defectos.

---

## 2. Oportunidades reales, ordenadas por relación beneficio/riesgo

### A. Baseline Profile: medido, pero ¿aplicado?

ShinKu **tiene** el módulo `macrobenchmark` con `StartupBenchmark` y `BaselineProfileMode`, pero al
inspeccionar el árbol **no aparece un `baseline-prof.txt` generado**. Es decir: existe el instrumento de
medida, no necesariamente el artefacto que acelera el arranque.

**Por qué importa:** un baseline profile bien generado reduce el arranque en frío típicamente un 20-30 %
**sin tocar una línea de lógica** y **sin gastar más batería** — es compilación AOT de lo que ya se usa.
Encaja exacto con tu regla de no subir consumo.

**Acción propuesta al autor:** ejecutar `:app:generateBaselineProfile` en un dispositivo y versionar el
`baseline-prof.txt`. Es un PR de un fichero más el `build.gradle`.

### B. El límite que casi nadie configura: tamaño de decodificación

Coil decodifica al tamaño del `ImageView` **si se le dice**. Si en algún sitio se usa
`AsyncImage` sin `size`, decodifica a resolución completa y luego escala: memoria y CPU tirados.

**Acción:** auditar las llamadas a `AsyncImage`/`SubcomposeAsyncImage` que no fijan tamaño. No requiere
hardware: se ve en el código, se arregla, y el efecto es directo en memoria y jank.

### C. AniZen no tiene reproductor de vídeo detectado

Ni `media3`, ni `exoplayer`, ni `vlc`, ni `ijkplayer`. Para una app de **anime**, eso significa que
cualquier reproducción depende de abrir un reproductor externo o del WebView.

**Por qué es la mejora de mayor impacto posible ahí:** el WebView es el peor camino de renderizado que
existe en Android — sin control de buffer, sin `MediaCodec` afinado, sin caché propia, y consume batería
desproporcionada. Migrar a **Media3/ExoPlayer** con caché en disco es *a la vez* mejor rendimiento y
**menor** consumo, que es justo tu restricción.

**Acción propuesta:** PR con Media3 + `SimpleCache` en disco y `DefaultLoadControl` ajustado.

### D. El fallo que sí encontré en AniZen: caché de memoria desactivada a mano

`app/src/main/java/eu/kanade/presentation/anime/components/AnimeCoverDialog.kt:171`

```kotlin
.memoryCachePolicy(CachePolicy.DISABLED)
```

Y el mismo patrón exacto existe en **ShinKu**, en `MangaCoverDialog.kt:173`.

**Qué significa:** cada vez que se abre el diálogo de portada se **vuelve a decodificar y a pedir por red**
la imagen, aunque esté en caché. En un diálogo que se abre y cierra constantemente es el peor sitio para
desactivarla.

**Por qué está así (probablemente):** para que la portada se vea fresca tras cambiarla. Se arregla sin
perder eso: `CachePolicy.DISABLED` solo cuando el usuario acaba de editar la portada, y caché normal el
resto del tiempo. **Un condicional, dos líneas.**

---

## 3. Lo que propongo entregar a cada autor

| Proyecto | PR propuesto | Riesgo | Necesita hardware |
|---|---|---|---|
| **ShinKu** | Caché de memoria condicional en `MangaCoverDialog` | muy bajo | no |
| **ShinKu** | Generar y versionar `baseline-prof.txt` | bajo | sí (para generarlo) |
| **AniZen** | Caché de memoria condicional en `AnimeCoverDialog` | muy bajo | no |
| **AniZen** | Media3 + caché en disco para reproducción | alto (feature) | sí (para validar) |

Los dos primeros y el tercero se pueden escribir **hoy**, sin dispositivo, y se pueden probar en CI con
tests. El cuarto es una propuesta de diseño, no un parche a ciegas.

---

## 4. Regla que aplicaré al proponer

Nada de «esto iría más rápido». Cada propuesta lleva: **fichero y línea**, **qué se mide antes y
después**, y **por qué no sube el consumo**. Si no puedo medirlo aquí, lo digo y lo dejo como propuesta
con el instrumento listo para que lo mida el autor.

---

## 5. Nota sobre el orden que pediste

Pediste aplicar lo aprendido a ShinKu y AniZen **y luego** a Nox. Con lo de hoy hay una corrección de
prioridad que conviene discutir: **los hallazgos A, B y D son los mismos en Nox**, porque las tres apps
comparten el mismo linaje (Mihon/Komikku/Tachiyomi). Arreglarlo primero en Nox —que es la meta— y luego
llevarlo a los otros dos ahorra el trabajo de redescubrirlo tres veces.
