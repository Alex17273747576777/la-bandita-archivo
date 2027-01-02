# La Bandita 183 · Los sensores: qué mide cada uno y quién los usa

*Tu teléfono percibe el mundo con una docena de sensores. Saber qué mide cada uno explica por qué la pantalla gira, por qué se apaga al llamar, o por qué una app te pide «actividad física».*

---

## 1 · La tabla

| Sensor | Mide | Quién lo usa |
|---|---|---|
| Acelerómetro | movimiento | rotación de pantalla, podómetros, juegos |
| Giroscopio | rotación | juegos, realidad aumentada, estabilización |
| Magnetómetro | campo magnético | brújula |
| Luz | luminosidad | brillo automático |
| Proximidad | algo cerca | apaga la pantalla al llamar |
| Gravedad | orientación | rotación |
| Barómetro | presión (altitud) | algunos GPS |
| Huella | tu dedo | desbloqueo |
| Ritmo cardíaco | pulso (algunos) | salud |
| NFC | etiquetas/pagos | pagos, tarjetas |
| GPS/GNSS | posición | mapas; solo con permiso |
| Micrófono/cámara | audio/imagen | apps con permiso |

## 2 · Verlos

```bash
dumpsys sensorservice | head -20
```

Lista los sensores del teléfono de verdad (no los de la caja).

## 3 · Permisos y sensores

Una app sin cámara no puede usar la cámara; sin ubicación, no el GPS. Los permisos son las llaves de los sensores (parte 173).

## 4 · Las trampas

- Una app de linterna con acelerómetro: sospecha (¿para qué?).
- Podómetro que pide ubicación: a veces innecesario.
- Sensor de proximidad sucio: la pantalla queda negra al llamar.
- Brújula rara por imán cerca (funda).

## 5 · En esta casa (medido)

- La regla: un permiso solo si se entiende para qué.
- Los sensores del taller: los expone el sistema con `dumpsys`, no la memoria.

## 6 · Ejercicio de hoy

`dumpsys sensorservice | head -20` y anota:
1. ¿Tienes brújula? ______ 2. ¿Barómetro? ______ 3. ¿Algún sensor raro? ______
