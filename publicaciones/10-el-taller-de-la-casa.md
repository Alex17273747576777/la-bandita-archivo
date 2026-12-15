# Publicación 10 · El taller de la casa: herramientas que piensan

La Bandita · 15 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🪞 El espejo
├── 🧾 Lo que se probó
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La décima guía: cómo funciona el taller con el que esta casa verifica lo que publica. Las herramientas que piensan (espejo, vigía, compuertas, acta) explicadas para que cualquiera las entienda y las pueda copiar.

**Qué se verifica aquí.** Cada herramienta se describe por lo que hace medido, no por lo que promete: su salida es la prueba.

**Qué se aprende.** Qué es un espejo de estado, por qué un vigía busca el commit y no el síntoma, qué hace una compuerta, y por qué el acta con salida detrás vale más que un informe bonito.

**A quién le sirve.** A quien quiera montar su propio sistema de verificación, y a quien lea nuestras piezas y quiera saber con qué se hicieron.

**Qué NO encontrarás.** Infraestructura mágica: son scripts pequeños, con pruebas, que se pueden copiar (y su código está en el taller).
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

---

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-15 con la parte 138, medida con `wc -m`.
- El espejo de la casa se ejecutó hoy con su autoprueba (12 comprobaciones, 0 fallos) y una pasada real de 13 repos.
- Se valida con `validar_publicacion.py` en cada pasada.

## ❓ Preguntas frecuentes

**1 · ¿Qué es un espejo de estado?**
Un registro de lo que declara cada repo (cabeza, issues, release) con su fecha, que sirve para saber qué cambió sin descargar nada.

**2 · ¿Puedo copiar estas herramientas?**
Sí: su código está en el taller del repositorio (con su licencia).

**3 · ¿Necesito un servidor?**
No: son scripts que corren en el teléfono o en un runner.

**4 · ¿Qué es una compuerta?**
Una comprobación que detiene la línea: si no pasa, no se publica.

**5 · ¿Por qué el acta es importante?**
Porque cada cosa hecha tiene su salida de herramienta detrás: sin eso, es una promesa.

**6 · ¿Qué hago si una herramienta falla?**
Se lee su salida, se anota el fallo con su causa y se corrige: su rojo desmiente sin discusión.

## ⚖️ Veredicto

- **Afirmable**: el espejo y su autoprueba funcionan hoy (medido).
- **Hipótesis**: que copiarlas sirva en otros teléfonos.
- **No se sabe**: cuántos las usarán; no se promete.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan el vigía, las compuertas y el acta.
- No se ha probado en otros aparatos.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/antigem/antigem (la casa)
- https://github.com/Alex17273747576777/entorno-de-herramientas-de-trabajo (el taller)

---

—¿Y si el espejo se equivoca?
—Se corrige con la salida de la herramienta, no con la memoria.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: un espejo que no miente vale más que un informe que promete.

---

**Nota del corte (15-dic):** décima publicación, abierta con la parte 138; crece hasta el rango de la casa.
