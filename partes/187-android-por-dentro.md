# La Bandita 187 · Android por dentro: las capas que explican los comportamiento

*Cuando algo se cuelga, saber las capas ayuda a saber dónde mirar: ¿el sistema, la app o el hardware?*

---

## 1 · Las capas, de abajo arriba

1. **Hardware**: el teléfono.
2. **Kernel** (Linux): habla con el hardware.
3. **HAL** (drivers): piezas que el sistema usa.
4. **Servicios del sistema** (`system_server`): el gestor que sostiene Android (paquetes, actividad, ventanas, batería).
5. **Runtime** (ART): ejecuta el código de las apps.
6. **Apps** (tu lector, tus ajustes).

Cuando una app «se cuelga»: puede ser la app (5→6), el sistema (4) o el hardware (1-2).

## 2 · Cómo distinguirlo

- Se cuelga solo una app → capa 6.
- Se cuelga el sistema (la pantalla de inicio) → capa 4.
- Se reinicia el teléfono → capa 1-2 (hardware/kernel).

## 3 · Los nombres que verás en logs

- `ActivityManager`, `PackageManager`, `WindowManager`: servicios del sistema.
- `zygote`: el que crea los procesos de apps.
- `ART`: compilador/intérprete.
- `dmesg`: el kernel.

## 4 · En esta casa (medido)

- El 137: el sistema mató el proceso (capa 4 con kernel) → memoria.
- El daemon de Gradle que no arranca en el sandbox: una capa de virtualización del entorno, no el proyecto.
- Flutter «colgado»: contención del candado (procesos), no la app.

## 5 · Las trampas

- Culpar a la app de un fallo del sistema (o al revés).
- Reinstalar cuando el problema es de memoria.
- Ignorar `dmesg` en un crash del proceso.

## 6 · Ejercicio de hoy

La próxima vez que algo falle, clasifícalo:
1. Solo una app / el sistema / se reinicia: ______
2. Capa probable: ______
3. Dónde mirarías (logcat, dmesg, Ajustes): ______
