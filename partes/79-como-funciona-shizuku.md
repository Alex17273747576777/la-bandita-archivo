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
