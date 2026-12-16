# La Bandita 75 · La semilla: qué es Shizuku (y qué no)

*Antes de instalar nada: qué concede exactamente esta puerta.*

---

## 1 · La idea, con Feynman

Shizuku es un **puente local**. No es root, no es un módulo, no es magia.

Es una app que arranca un servidor pequeño dentro del teléfono y le **presta** a otras apps el permiso de sistema que normalmente solo se consigue con ADB o con root. Tú das el permiso una vez. Las apps lo usan mientras tú quieras. Y se acaba.

**La analogía**: es la diferencia entre dejar que el técnico entre a tu casa con tu permiso (y salga cuando digas) y darle una copia de la llave para siempre (root).

## 2 · Shizuku, root y Dhizuku: tres llaves distintas

| | Qué es | Qué puede | Qué no puede |
|---|---|---|---|
| **Root** (`su`) | control total del sistema | todo | se pierde la garantía; cualquier app mal hecha puede romperlo |
| **Shizuku / ADB** | permisos de `adb shell` prestados | congelar apps, ajustes, leer estado | escribir `/system`, tocar el kernel |
| **Dhizuku** | permisos de **Device Owner** | gestionar el dispositivo como administrador | lo que hace root |

**Lo importante**: Shizuku **no es root**. Una app que dice «modo root» cuando solo tiene Shizuku te está diciendo una media verdad.

## 3 · Cómo se arranca la puerta

Dos caminos, y solo dos honestos:

1. **Con root**: arranca sola al encender.
2. **Sin root**: Opciones de desarrollador → Depuración inalámbrica → *Emparejar dispositivo con código* (Android 11+), desde la app de Shizuku o por ADB.

Al reiniciar el teléfono, la puerta se cierra y hay que volver a abrirla. **Eso no es un defecto: es el precio de no tener root.**

## 4 · Qué NO hace Shizuku

- No salta la verificación de Google.
- No desbloquea el gestor de arranque.
- No instala módulos de Magisk.
- No da acceso a `/system`.

Ninguna app seria promete eso.

## 5 · En esta casa (medido)

- Shizuku original https://github.com/RikkaApps/Shizuku · ★36.801 · Apache-2.0 · último push 2025-06-18 (callado).
- `thedjchi/Shizuku` (fork) https://github.com/thedjchi/Shizuku · ★7.430 · Apache-2.0 · push 2026-07-15 (vivo).
- La casa aplica: Shizuku = `adb shell`, no root; el texto de la interfaz no puede decir «root».


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*