# La Bandita 186 · El kernel: por qué tu teléfono no se toca ahí

*Linux está dentro de Android, pero el kernel de tu teléfono es de tu fabricante. Esta parte explica qué es y por qué «tocar el kernel» es el final del camino, no el principio.*

---

## 1 · Qué es

El kernel es el núcleo: habla con el hardware (memoria, discos, red, batería) y da servicios a las apps. Todo pasa por él.

## 2 · Qué puedes y qué no

- Read-only: `uname -r` (versión), `cat /proc/version`.
- No: escribir en él sin root y sin conocimientos (un error = no arranca).
- Con root: módulos (Magisk/KernelSU), kernels personalizados; riesgo alto y garantía fuera.

## 3 · Por qué se evita

- Un kernel mal cargado deja el teléfono inservible (brick) o inestable.
- Las actualizaciones del fabricante se rompen.
- Las funciones de seguridad (verificación de arranque) se alteran.

## 4 · Qué hacer en su lugar

- Usar los ajustes que el sistema expone (densidad, animaciones, DNS).
- Usar Shizuku/ADB para lo que no necesita kernel.
- Reportar un bug de kernel al fabricante con el log.

## 5 · La tabla rápida

| Quiero… | ¿Necesita kernel? |
|---|---|
| cambiar animaciones | no (settings) |
| congelar apps | no (Shizuku) |
| leer sensores | no (dumpsys) |
| overclock | sí (root, kernel) |
| gobernadores de CPU | a veces (root) |

## 6 · En esta casa (medido)

- `uname -r` en el contenedor Ubuntu: 6.17.0-PRoot-Distro (kernel del host Android, contenedor encima).
- En Termux: el kernel del teléfono, que no se toca.

## 7 · Ejercicio de hoy

```bash
uname -r; cat /proc/version | cut -c1-80
```
1. Kernel: ______ 2. ¿Qué NO tocarías sin saber?: ______
