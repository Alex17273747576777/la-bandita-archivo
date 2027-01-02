# La Bandita 298 · La instalación, paso a paso (todo lo que puede pasar)

*El recorrido completo de instalar un APK un día normal, y con la verificación, en un dispositivo donde ya rige la política.*

---

## 1 · Caso A: app registrada (lo más común)

1. Descargas el APK.
2. Toca «instalar».
3. El verificador comprueba: desarrollador verificado y paquete registrado.
4. Instala.
5. Fin (sin pasos extra).

## 2 · Caso B: app no registrada, usuario con flujo avanzado

1. Descargas.
2. Toca «instalar».
3. El sistema avisa: «desarrollador no verificado».
4. Tocas «instalar de todas formas».
5. Instala… si el flujo avanzado está activo.
6. Si no está activo: te manda a configurarlo (24 h).

## 3 · Caso C: app no registrada, sin flujo avanzado

1. Descargas.
2. El sistema bloquea.
3. Opciones: activar el flujo (24 h) o usar ADB.
4. Mientras: no se instala.

## 4 · Caso D: ADB

```bash
adb install app.apk
```
Instala sin verificación ni espera (para desarrollo y pruebas).

## 5 · La tabla de decisión

| Situación | Qué ves | Qué haces |
|---|---|---|
| Registrada | instala | nada |
| No registrada + flujo activo | aviso | «instalar de todas formas» |
| No registrada sin flujo | bloqueo | flujo (24 h) o ADB |
| Sin GMS | instala | nada |

## 6 · Las trampas

- Creer que el aviso desaparece al instalar: sigue.
- Confundir «no verificado» con «malware»: es un aviso, no una condena.
- Activar el flujo y desactivarlo: las apps no registradas necesitan el flujo activo para actualizar.

## 7 · En esta casa (medido)

Este recorrido se construye con la FAQ del 2026-12-17; el flujo avanzado no se ha probado en un dispositivo desde aquí.
