# La Bandita 273 · Cómo se reporta un fallo de esta app (y que lo arreglen)

*Si grabaste y no se oye, o la app se cerró: esto es el reporte que sirve.*

---

## 1 · Dónde
En el repo de la app (https://github.com/kitsumed/ShizuCallRecorder), no en el de Shizuku.

## 2 · El molde
```
App y versión:      ShizuCallRecorder X.Y.Z
Teléfono / Android: TECNO BG7 · Android 13 (API 33)
Shizuku:            activo (en ejecución) / inactivo
Qué haces:          1) llamada a … 2) altavoz … 3) grabar …
Esperado:           un fichero audible
Obtenido:           qué pasó (error literal)
Frecuencia:         siempre / a veces
Fichero:            existe sí/no · duración · tamaño
Log:                (texto, no captura)
```

## 3 · Lo que hace que lo arreglen
- El log literal.
- Si el fichero existe y no se oye (no es lo mismo que no existir).
- Si pasa en una llamada y no en otra.
- La versión exacta de Android.

## 4 · Lo que no ayuda
- «No funciona».
- Reportarlo en el repo de Shizuku.
- Capturas del log.
- Reabrirlo diez veces.

## 5 · Después
- Prueba la versión nueva cuando salga.
- Confirma en el hilo si se arregló.

## 6 · En esta casa (medido)

Los reportes de la casa incluyen versión, pasos y error literal; y cuando un mantenedor corrige, se reconoce (el caso del #305 de Flutter: se admitió el acierto del mantenedor).

## 7 · Ejercicio de hoy

Rellena el molde con un fallo real (de esta app u otra) aunque no lo envíes:
1. App/versión: ______ 2. Error literal: ______ 3. Frecuencia: ______
