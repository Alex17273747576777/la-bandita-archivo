# La Bandita 138 · El espejo: saber qué cambió sin clonar nada

*Una de las herramientas del taller: un espejo de estado que lee 13 repositorios por API y apunta qué cambió desde la última vez, sin descargar el código.*

---

## 1 · La idea, con Feynman

El espejo es un vigilante con libreta: cada día mira la fachada de cada casa (la cabeza de la rama, los issues, la última release) y apunta lo que cambió. No entra a las casas (no clona): solo anota.
Así, al volver de un apagón, sabes en un minuto qué se movió mientras no estabas, en vez de redescubrirlo repo por repo.

## 2 · Qué guarda

- Por repo: HEAD de la rama por defecto, fecha del último push, issues abiertos, última release, fecha de lectura.
- Un historial (`cambios.jsonl`): una línea por cambio, con hora.
- El estado se puede releer sin volver a preguntar.

## 3 · Por qué es fiable

- **Repetir no inventa ruido**: un push nuevo sin HEAD nuevo no cuenta.
- **Un repo que falla no borra lo bueno**: se marca parcial y conserva el último estado.
- **Tiene autoprueba**: 12 comprobaciones, incluida una lectura real de GitHub (una prueba que puede fallar).
- **Respeta el límite**: 13 repos en ~20 s con la cuota calculada, no estimada.

## 4 · Cómo lo usas tú

1. Primera vez: una pasada (registra todo).
2. Cada día: una pasada más.
3. Al volver: `cambios` te dice qué pasó desde una fecha.
4. Antes de analizar un repo: `plano` te dice si tu clon coincide con el original.

## 5 · Lo que NO hace

- No trae el código (para eso se clona el que se va a leer, podado).
- No arregla nada.
- No decide por ti.

## 6 · En esta casa (medido)

- Pasada real: 13 repos, 20,3 s, 10 cambios nuevos la primera vez.
- Una segunda pasada seguida: 0 cambios (no inventa ruido).
- Un repo con 404 se declaró `parcial` en vez de borrarse.
- Corrección de portabilidad: `ESPEJO_TOKENS` y `TMPDIR` en vez de rutas fijas de Linux.

## 7 · Ejercicio de hoy

Elige 3 repos que te importen y haz tu espejo mínimo:
```
repo            head          issues   fecha
______          ______        ______   ______
```
La próxima semana lo repites y comparas: eso ya es un espejo.
