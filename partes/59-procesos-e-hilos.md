# La Bandita 59 · Procesos e hilos: por qué una app «se congela»

*«Se congela» y «se cierra» no son lo mismo, y la diferencia está en procesos e hilos. Esta parte lo explica en simple.*

---

## 1 · La idea, con Feynman

Un **proceso** es una fábrica: tiene su espacio y su memoria (la app entera). Un **hilo** es un trabajador dentro de la fábrica: hace una tarea.
- Si la fábrica se queda sin luz → **se cierra** la app (el proceso muere).
- Si un trabajador se queda atascado en una tarea larga → **se congela** la pantalla (el hilo principal está ocupado).

---

## 2 · El hilo principal (main/ui)

Es el trabajador que atiende la puerta (tus toques, la pantalla, el dibujo). Si le mandas una tarea larga (descargar, comprimir, leer un respaldo enorme), la puerta deja de atender: la pantalla se congela.
Regla de oro: el trabajo pesado va a otros hilos (IO, background).

## 3. Síntomas y su significado

| Síntoma | Probable causa |
|---|---|
| Se congela unos segundos y vuelve | trabajo pesado en el hilo principal |
| Se congela para siempre | bloqueo (lock) o bucle |
| Se cierra | proceso muerto (memoria, crash) |
| Va lento pero responde | muchos hilos compitiendo o CPU al límite |
| «ANR» (Application Not Responding) | el hilo principal no responde en ~5 s |

## 4 · Qué significa para ti

- Una app que congela al actualizar cientos de extensiones → trabajo en main (issue real de la casa: AniZen #122).
- Una app que se cierra al restaurar un respaldo → memoria (parte 55).
- Una app lenta con la biblioteca enorme → consultas/índice (parte 52).

Son tres problemas distintos con tres arreglos distintos.

## 5 · Qué puede hacer el desarrollador

- Mover trabajo a Dispatchers.IO / Default.
- Cancelar el trabajo que ya no se necesita (al salir de la pantalla).
- Evitar locks híbridos en el hilo principal.
- Medir con perfiladores (macrobenchmark, traces).

## 6 · En esta casa (medido)

- El daemon de Gradle: un proceso Java que intenta nacer dentro de otro proceso y no completa. No es un hilo colgado: es un proceso que no arranca en este sandbox.
- Flutter «colgado»: era el candado de su caché retenido por intentos previos (contención), no un bucle infinito. Se diagnosticó comparando procesos vivos + tiempo de CPU.
- El sincronizador: se le puso un candado de directorio para que dos ejecuciones no se pisen (dos procesos a la vez = carrera).

## 7 · Ejercicio de hoy

Cuando una app te vaya mal, clasifícala:
1. ¿Congela o se cierra? ______
2. ¿Cuándo (al abrir, al descargar, al actualizar)? ______
3. ¿Lo hace siempre o a veces? ______

Con esas tres respuestas ya distingues memoria, hilo y red.
