# La Bandita 136 · Leer código ajeno sin miedo

*El código de otro parece un idioma extranjero la primera vez. No lo es: es el mismo idioma que ya hablas, en otra voz. Este es el método para entrar en cualquier proyecto.*

---

## 1 · La idea, con Feynman

Leer código ajeno es como llegar a una ciudad nueva: primero el mapa (README), luego las calles principales (el punto de entrada), luego las casas (los módulos), y solo después los callejones (los detalles).
Nadie entiende una ciudad entera el primer día, y no hace falta.

## 2 · El recorrido de 30 minutos

1. **README y docs**: qué hace, cómo se ejecuta.
2. **El punto de entrada**: busca `main`, `App`, `MainActivity`, `index`.
3. **Sigue un flujo completo**: abre una pantalla o un comando y sigue su camino.
4. **Anota el vocabulario**: nombres de clases que se repiten (Manga, Source, Chapter…).
5. **Busca con grep**, no leyendo todo: `rg "fun nombre"`, `rg "class X"`.
6. **No entiendas todo**: entiende un flujo.

## 3 · Las preguntas que abren puertas

- ¿Dónde entra el usuario? (botón → función)
- ¿De dónde salen los datos? (API, base)
- ¿Dónde se muestra? (pantalla, texto)
- ¿Qué se prueba? (tests)
- ¿Qué es lo más raro? (comentarios, TODO)

## 4 · Las trampas

- Leer fichero por fichero alfabéticamente (perdido en 10 minutos).
- Saltar a los detalles antes del flujo.
- Juzgar el código sin entender su contexto.
- Copiar y cambiar sin entender (llega el bug).
- Miedo a no entender: no hace falta entender todo.

## 5 · Un ejemplo, de la casa

En ShinKu: `App.kt` (entrada) → `SyncManager` (datos) → `SyncPreferences` (ajustes) → `SyncTriggerOptions` (cuándo). Siguiendo cuatro ficheros se entiende la sincronización, sin leer 1.541.

## 6 · En esta casa (medido)

- La lectura del decodificador de páginas (257 líneas) llevó a 9 hallazgos publicados en el #75.
- Cada propuesta cita el fichero y la línea reales: `grep -n` lo confirma.

## 7 · Ejercicio de hoy

Elige un proyecto open source pequeño y haz el recorrido de la sección 2. Escribe:
1. Punto de entrada: ______
2. Un flujo que seguiste: ______
3. Tres nombres del vocabulario: ______
4. Lo que no entendí: ______ (declararlo también es avanzar)
