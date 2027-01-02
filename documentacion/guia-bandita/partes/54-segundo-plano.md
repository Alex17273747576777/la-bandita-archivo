# La Bandita 54 · Qué es trabajar en segundo plano (y por qué a veces no termina)

*«Se actualiza en segundo plano», «la descarga sigue aunque cierres»… ¿qué es exactamente y por qué a veces muere sin avisar?*

---

## 1 · La idea, con Feynman

Segundo plano es la cocina mientras tú ves la película: trabaja aunque no mires. Primer plano es lo que ves y tocas.
Android deja cocinar un rato, pero si te quedas sin mesa (memoria) o sin fogón (proceso), la comida se enfría.

---

## 2 · Cómo funciona en Android

- **Primer plano**: la app visible.
- **Segundo plano**: la app no se ve; el sistema puede matarla cuando necesita memoria.
- **Servicio en primer plano**: con notificación visible, más difícil de matar (descargas).
- **WorkManager / JobScheduler**: trabajo diferido que el sistema reanuda cuando puede.
- **Workflow en servidor (GitHub Actions)**: sale de tu teléfono: sigue sin ti.

## 3 · Por qué «no terminó»

| Causa | Cómo se reconoce |
|---|---|
| El sistema mató la app por memoria | log 137, o simplemente desaparece |
| El usuario cerró la app | no hay proceso |
| Batería / ahorro agresivo | el fabricante lo limita |
| Red caída | timeout |
| Bug de la app | crash en el log |
| Se reinició el teléfono | todo termina |

## 4 · Qué se puede hacer

- Para descargas: servicio en primer plano (con notificación).
- Para trabajos programados: WorkManager con restricciones (red, batería).
- Para continuidad real entre sesiones: en el servidor (workflow), no en el teléfono.
- Para procesos largos de compilación: `setsid`/desacoplado en un entorno de escritorio; en el móvil, aceptar que el sistema manda.

## 5 · Las trampas

- **Prometer «seguirá aunque cierres»**: a veces sí, a veces no; se dice la verdad.
- **Trabajos sin reanudación**: si muere a mitad, empieza de cero.
- **No guardar estado**: lo que no está en disco se pierde.
- **Confundir «notificación» con «proceso vivo»**: la notificación puede seguir y el proceso no.

## 6 · En esta casa (medido)

- El entorno terminó procesos largos varias veces sin EXIT: se adoptó relanzar (idempotente) y comprobar proceso + log + EXIT antes de afirmar que algo «sigue corriendo».
- La toolchain apt sobrevivió al usar `setsid` desacoplado y terminó con EXIT=0.
- El espejo guarda estado en disco para que una pasada muerta no pierda lo leído.

## 7 · Ejercicio de hoy

Piensa en una tarea larga de tu teléfono (una descarga, una actualización):
1. ¿Tenía notificación? ______
2. ¿Terminó si cerrabas la app? ______
3. ¿Cómo sabes que terminó? ______

La 3 es la importante: si la respuesta es «porque ya no está», no lo sabes: necesitas un estado (hecho/falló).
