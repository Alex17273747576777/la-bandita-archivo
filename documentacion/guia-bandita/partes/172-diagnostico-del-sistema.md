# La Bandita 172 · Diagnóstico con herramientas del sistema

*Qué mirar cuando algo va mal, con los comandos que ya existen, sin instalar nada.*

---

## 1 · La caja de herramientas básica

| Quiero saber… | Comando |
|---|---|
| qué procesos hay | `ps -ef` |
| qué consume CPU | `top -n 1 -b | head` |
| cuánta memoria | `free -m` |
| espacio en disco | `df -h` |
| qué ocupa | `du -sh * | sort -rh | head` |
| qué versión | `uname -a`, `getprop ro.build.version.release` |
| la red | `ping`, `curl -sI` |
| qué abrió un fichero | `lsof fichero` (si existe) |
| qué hay en un log | `tail -50 log`, `grep -i error log` |

## 2 · El orden del diagnóstico

1. ¿Qué cambió? (antes funcionaba: ¿qué tocaste?)
2. ¿Cuándo? (versión, hora).
3. ¿Qué dice el error? (literal).
4. ¿Qué recurso? (CPU, memoria, disco, red: los cuatro).
5. Reproduce, aísla, corrige, verifica (parte 120).

## 3 · Los cuatro recursos

- CPU: `top` alto.
- Memoria: `free -m` bajo · 137.
- Disco: `df -h` lleno.
- Red: `curl` lento.
Con uno de los cuatro identificado, el problema se reduce a la mitad.

## 4 · Las trampas

- Mirar el último error, no el primero.
- Reinstalar sin diagnóstico (pierdes la pista).
- Culpar al sistema sin mirar.
- Cambiar cinco cosas a la vez.

## 5 · En esta casa (medido)

- El daemon de Gradle: 2 procesos java vivos, CPU subiendo, sin log → estaba trabajando, no colgado.
- La toolchain: proceso muerto sin EXIT → relanzar idempotente.
- El 137 del build: `dmesg` con oom-kill → memoria.

## 6 · Ejercicio de hoy

Ejecuta los cuatro recursos y anótalos:
1. CPU: ______ 2. Memoria: ______ 3. Disco: ______ 4. Red: ______
