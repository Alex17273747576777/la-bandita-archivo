# La Bandita 178 · Modo avión, ahorro de batería y qué apagan de verdad

*Tres interruptores que casi nadie entiende: qué corta el modo avión, qué hace el ahorro de batería y por qué una descarga «se para» cuando la pantalla se apaga.*

---

## 1 · Modo avión

- Apaga: radio celular (datos móviles), Bluetooth, Wi-Fi (según sistema).
- No apaga: pantalla, apps en curso, GPS a veces (según app).
- Uso legítimo: vuelos, para ahorrar, para «desatascar» la red (encender y apagar arregla más de lo que parece).

## 2 · Ahorro de batería

- Retrasa trabajos de fondo, reduce CPU en reposo, limita notificaciones.
- Efecto medido habitual: las apps que descargan en segundo plano **se pausan** (no es un bug: es el ahorro).
- Excepción por app: «sin restricciones» (se gasta más, pero termina).

## 3 · Optimización del fabricante

TECNO, Xiaomi, Samsung… cada uno con su capa que «gestiona» apps.
- Síntoma: la descarga se corta con la pantalla apagada.
- Arreglo: ajustes de la app → batería → sin restricciones; y quitar la app de la lista de «optimizadas».

## 4 · Qué medir

```bash
dumpsys deviceidle | head -5      # estado del doze
dumpsys batterystats | head -20  # consumo
```
O Ajustes → Batería → Uso por app (lo que gasta).

## 5 · Las trampas

- «Ahorradores» que matan tus tareas a mitad.
- Confundir ahorro con avería.
- Dejar el GPS abierto toda la noche.
- Confiar en que «se actualizará sola» con ahorro extremo.

## 6 · En esta casa (medido)

- Los procesos largos de este taller se relanzan (idempotentes) porque el entorno los termina; es el mismo principio que el ahorro agresivo.
- Los builds con pantalla apagada rinden más (no hay pantalla que gaste).

## 7 · Ejercicio de hoy

1. ¿Tienes ahorro de batería activo? ______
2. ¿Alguna app con «sin restricciones»? ______
3. ¿Una descarga que se cortó al apagar la pantalla? ______
Si la 3 tiene nombre de app, ya sabes qué excepción añadir.
