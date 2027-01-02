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
