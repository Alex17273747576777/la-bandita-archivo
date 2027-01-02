# La Bandita 72 · Permisos de Android 13+: qué cambió y qué te piden

*En Android 13 (y 14, 15, 16…) los permisos cambiaron: ya no se da «almacenamiento» entero, sino acceso a fotos, audio o archivos concretos. Entenderlo evita el «no me deja descargar».*

---

## 1 · La idea, con Feynman

Antes, el permiso de almacenamiento era la llave de toda la casa: entrabas a todas las habitaciones. Ahora Android te da la llave de una habitación: fotos, música o documentos, solo eso.
La app que quiere guardar tu manga descargado necesita la llave correcta; si pide la de fotos, no puede.

---

## 2 · Lo que se pide hoy (Android 13+)

| Permiso | Para qué | Ejemplo |
|---|---|---|
| `READ_MEDIA_IMAGES` | leer fotos | galería de portadas |
| `READ_MEDIA_VIDEO` | leer videos | reproductor |
| `READ_MEDIA_AUDIO` | leer música | reproductor |
| `POST_NOTIFICATIONS` | notificaciones | aviso de capítulo nuevo |
| `READ/WRITE_EXTERNAL_STORAGE` | viejo (Android ≤12) | descargas antiguas |
| `MANAGE_EXTERNAL_STORAGE` | todos los archivos (peligroso) | gestores de archivos reales |
| `REQUEST_INSTALL_PACKAGES` | instalar APK | actualizador propio |

**Regla de oro:** la app pide solo lo que necesita; si pide de más, se le niega.

## 3 · El caso de las descargas

Una app puede escribir en:
1. su carpeta privada → sin permiso, pero no la ves en el gestor;
2. `Downloads` con MediaStore → con permiso, la ves;
3. cualquier carpeta con MANAGE_EXTERNAL_STORAGE → permisos amplios (se justifica).

Por eso «descargué pero no la encuentro» casi siempre es el caso 1: la app guardó en su carpeta privada.

## 4 · Las trampas

- Dar todos los permisos «para que funcione».
- Conceder MANAGE_EXTERNAL_STORAGE a una app de lectura (no se justifica).
- Notificaciones negadas y luego «no me avisa» (es por eso).
- Conceder «solo esta vez» y luego cerrar la app: se pierde el acceso.
- Confundir «denegado» con «no existe».

## 5 · Cómo se revisa (30 segundos)

Ajustes → Apps → [app] → Permisos:
- ¿cuáles tiene? ______
- ¿cuáles no necesita? ______
- quítalos y prueba: si funciona, no eran necesarios.

O desde terminal:
`aapt dump permissions app.apk`

## 6 · En esta casa (medido)

- AniZen: 18 permisos en el manifest (medido hoy): se revisan uno a uno, no se condena por el número.
- AntiGem: usó termux-api para compartir archivos con el sistema, en vez de pedir todo el almacenamiento.
- El script del taller fallaba al escribir en `/tmp` (no existe en Android); se cambió a `TMPDIR`.

## 7 · Ejercicio de hoy

Con tu app de manga:
1. Permisos que tiene: ______
2. Permiso que le quitarías: ______
3. ¿Sigue descargando sin él? sí / no
