# La Bandita 43 · El tono correcto con un mantenedor ocupado

*Un mantenedor de un proyecto open source casi siempre es alguien con trabajo, familia y poco tiempo libre. El tono correcto no es cortesía vacía: es respeto por su tiempo con datos.*

---

## 1 · La idea, con Feynman

Imagina que alguien llama a tu puerta un domingo: si trae un problema con todos los datos y una propuesta, le ayudas; si grita «no funciona» desde la calle, cierras la ventana.
Un mantenedor hace lo mismo con los issues: el que facilita el trabajo recibe respuesta.

---

## 2 · Lo que un mantenedor agradece

- Un issue reproducible (plantilla entera, error literal, versión).
- Un duplicado evitado (buscaste antes).
- Una respuesta corta que ahorra preguntas.
- Un «lo probé y sigue» con versión nueva, no un «ya te dije».
- Un «gracias» cuando cierra algo, aunque no fuera perfecto.

Lo que le cansa:
- «funciona en mi teléfono» / «no funciona» sin datos.
- Reabrir lo mismo cinco veces.
- Peticiones de función sin caso de uso.
- Exigir fechas («¿cuándo sale?») sin ofrecer ayuda.
- Discutir el diseño sin medir.

## 3 · El esquema de un mensaje respetuoso

1. Gracias por su tiempo (una vez, sin adular).
2. El problema, con datos.
3. Lo que ya probaste.
4. Lo que ofreces (prueba, log, ayuda con la doc).
5. Una pregunta concreta, no cinco.

## 4 · Las trampas

- **La amabilidad excesiva** que envuelve una exigencia («querido mantenedor, sería tan amable de…» + urgencia).
- **El «solo pregunto»** repetido cada semana.
- **Culpar**: «esto lleva meses roto» (cierto o no, no acelera nada).
- **El idioma equivocado**: sigue el idioma del repo (ShinKu y antigem, inglés).
- **La plantilla ignorada**: se nota, y hace más lento todo.

## 5 · En esta casa (medido)

- #305: respuesta seca del mantenedor → medimos más, reconocimos su acierto y publicamos la corrección. Resultado: el problema quedó diagnosticado.
- #68: respuesta técnica con ficheros y líneas, sin pedir nada.
- #70: el propio autor del issue corrigió sus afirmaciones al re-medir. Es el mejor tono que existe: el que se corrige a sí mismo.

## 6 · Plantilla de comentario

```
Gracias por el trabajo en <proyecto>.

Contexto: <versión, teléfono, pasos>.
Lo que veo: <error literal>.
He probado: <qué> y <qué resultado>.
No he podido verificar: <qué>.
¿Te sirve <logs/benchmark> si lo adjunto?
```

## 7 · Ejercicio de hoy

Coge el último mensaje que mandaste a un proyecto:
- ¿Tenía versión y pasos? ______
- ¿Buscaste duplicado? ______
- ¿Preguntabas una cosa concreta? ______

Si marcaste dos de tres, ya estás en el buen tono.
