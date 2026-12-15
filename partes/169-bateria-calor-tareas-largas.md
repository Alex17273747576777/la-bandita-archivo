# La Bandita 169 · Batería, calor y tareas largas

*Un teléfono caliente y sin batería no es «malo»: está haciendo trabajo. La pregunta es cuánto y si vale la pena.*

---

## 1 · La idea, con Feynman

La batería es un depósito y el calor es el humo del motor trabajando. Si el motor trabaja en vacío (una app que gira sin hacer nada), el humo sube y el depósito baja sin beneficio.

## 2 · Qué gasta de verdad

- Pantalla encendida (lo que más).
- CPU sostenida (compilar, descargar).
- Red activa (descargar).
- GPS (casi nunca hace falta en lectura).
- Sensores despiertos (una app mal hecha).

## 3 · Cómo se mide

Ajustes → Batería → Uso por app (el sistema ya lo mide).
En el taller: trabajos largos con la pantalla apagada y el hilado limitado (`--max-workers=1`).

## 4 · Las tareas largas, bien hechas

- Desacopladas (`setsid`) si es un terminal de escritorio.
- Con log y EXIT (para saber si terminaron).
- Con pausas: compilar 20 min a pantalla apagada es mejor que 40 con ella encendida.
- Cargando si la batería está baja.

## 5 · Las trampas

- «Ahorradores de batería» que matan tus apps a mitad.
- Jugar mientras descarga y compila.
- Dejar una app con GPS abierto toda la noche.
- Confundir calor normal con avería: si se calienta haciendo algo pesado, es normal; si se calienta en reposo, es un problema.

## 6 · En esta casa (medido)

La toolchain y los builds corrieron a ratos con la pantalla en segundo plano; los procesos largos se relanzaron (idempotentes) y se comprobó su EXIT.

## 7 · Ejercicio de hoy

1. La app que más batería te gastó hoy: ______
2. ¿La usaste? sí/no 3. ¿La limitarías? ______
