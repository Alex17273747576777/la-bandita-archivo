# La Bandita 175 · Desbloquear el gestor de arranque: lo que se pierde de verdad

*Instalar root casi siempre empieza por desbloquear el bootloader. Esto dice lo que eso implica, sin alarmismo y sin promesas.*

---

## 1 · Qué se hace

- Activar depuración y OEM unlocking.
- `fastboot oem unlock` (borra TODOS los datos del teléfono).
- Instalar lo que quieras (Magisk, Kernelsu…).

## 2 · Qué se pierde (en general)

- La garantía del fabricante (a menudo).
- La verificación de arranque (SafetyNet/Play Integrity): algunas apps (bancos, pagos) dejan de funcionar o requieren más trabajo.
- La actualizaciones OTA a veces.
- Los datos: **todo** se borra al desbloquear.

## 3 · Lo que NO se puede esperar

- Saltarse la verificación de Google con root (algunas apps lo detectan igual).
- Que todo siga funcionando como antes.
- Que sea reversible sin consecuencias (a veces lo es, a veces no).

## 4 · Qué ganas

- Control real: modificar el sistema, quitar apps, cambiar ajustes que no se pueden.
- Riesgo: un error puede dejar el teléfono sin arrancar (soft-brick), recuperable a veces.

## 5 · La alternativa sin root

Para la mayoría de tareas (congelar, ajustes, leer), **Shizuku/ADB** basta: sin borrar datos, sin garantía perdida, y se revoca al reiniciar. Es la recomendación de esta casa.

## 6 · Las trampas

- Desbloquear sin respaldo (se borra todo).
- Seguir un tutorial de otro modelo (cada fabricante distinto).
- Instalar módulos de origen desconocido.

## 7 · Ejercicio de hoy

Pregúntate:
1. ¿Qué tarea necesito hacer? ______
2. ¿Se hace con Shizuku? ______
3. ¿De verdad necesito root? ______
Si la 2 es sí, no desbloquees.

*(No se dan comandos de desbloqueo aquí: no es reversible y depende de tu modelo. Se explica, no se receta.)*
