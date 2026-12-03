# Capturas reales de Kisara · run 47140914928

Lo primero: **no son capturas simuladas**. Son de un emulador real (API 36, `google_apis`, x86_64,
1080×2400) que compiló el APK, lo instaló en `com.raen.kisara.dev`, lo arrancó y capturó la pantalla.
El workflow terminó en **verde**.

## Qué se demostró, sin adornos

| Hecho | Evidencia |
|---|---|
| El APK compila y es instalable | `adb install -r` sin error |
| La app arranca sin caerse | pantalla renderizada, `logcat` recogido |
| Renderiza correctamente | captura 1080×2400 con el asistente inicial completo |
| El build con `eu.davidea:flexible-adapter:5.1.0` funciona | CI compiló antes de instalar |

## La primera pantalla real de Kisara, leída del `uiautomator`

Esto es lo que pedía el issue #1 — la lista de opciones **copiada de la app**, no descrita a mano:

```
Welcome!
Let's set some things up first. You can always change these in the settings later too.
Light            Dark             System
Default          Dynamic          Custom Theme
Next
Select a folder where Kisara Dev will store chapter downloads, backups, and more.
A dedicated folder is recommended.
Selected folder: No storage location set
Select a folder
Updating from an older version and not sure what to select? Refer to the storage guide.
Storage guide
```

Tres cosas que este texto revela y que nadie habría escrito de memoria:

1. **La app se identifica como «Kisara Dev»** en el asistente — confirma que el `applicationIdSuffix`
   `.dev` llega hasta la interfaz.
2. **Tiene tres ejes de tema** (claro/oscuro/sistema) **por tres estilos** (Default, Dynamic, Custom
   Theme) → nueve combinaciones, no «un modo oscuro».
3. **El asistente incluye la guía de almacenamiento** en el primer arranque: la app avisa del cambio de
   almacenamiento *antes* de que el usuario se choque con él.

## Memoria medida en el primer arranque

```
** MEMINFO in pid 2915 [com.raen.kisara.dev] **
  Native Heap   4794 KB Pss    Dalvik Heap   8224 KB Pss    Dalvik Other  7610 KB
  Stack         1212 KB        Ashmem          12 KB
```

Cifras del arranque en frío, con el asistente en pantalla. Sirven de línea base: cualquier cambio de
renderizado se compara contra esto.

## El defecto que encontró el propio runner

Las cinco capturas de «pestaña» salieron **con el mismo tamaño byte a byte** (143.897 B). Eso no es un
fallo de la app: es que el primer arranque se queda en el asistente y los toques por coordenada caían
sobre él. **El recorrido estaba mal escrito, y las capturas lo delataron.**

Corregido: ahora el script pulsa **por texto** (`uiautomator` → centro del nodo), atraviesa el asistente
y solo después recorre la app. Relanzado como run posterior.

Moraleja que ya está en `HABILIDADES-2026-12-03.md`: si dos capturas pesan exactamente lo mismo, no son
dos pantallas. Es la comprobación más barata que existe para detectar un recorrido roto.

## Ficheros

Están en `espacio-unico/capturas/`:

| Fichero | Qué es |
|---|---|
| `01-arranque.png` | asistente inicial completo |
| `01-arranque.xml` | árbol de accesibilidad de esa pantalla |
| `textos-detectados.txt` | inventario de textos (el del bloque de arriba) |
| `memoria-y-gpu.txt` | `dumpsys meminfo` + `gfxinfo` |
| `logcat.txt` | 256 KB de log del arranque |
| `02-pestana-*.png` | **las cinco idénticas** — evidencia del recorrido roto |
