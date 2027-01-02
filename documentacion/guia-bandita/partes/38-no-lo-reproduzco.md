# La Bandita 38 · Cuando te dicen «no lo reproduzco»

*Has reportado un fallo con datos y el mantenedor responde: «en mi equipo funciona». No es una negación: es el principio de la parte más útil del diagnóstico.*

---

## 1 · La idea, con Feynman

Un fallo que no se reproduce es como una gotera que solo aparece con lluvia fuerte: no es que no exista, es que falta la condición.
Tu trabajo no es insistir «a mí sí me pasa»: es encontrar la condición que falta (versión, teléfono, archivo, tamaño, red).

---

## 2 · Qué significa de verdad «no lo reproduzco»

- «No me pasa con mi versión/teléfono» → puede ser entorno.
- «No me pasa con mis datos» → puede ser un archivo grande, un carácter raro, una serie concreta.
- «No me pasa nunca» → puede que ya se arregló, o que sea intermitente.

En los tres casos: **falta información**, no sobra el reporte.

---

## 3 · La secuencia correcta cuando te lo dicen

1. Agradece y no discutas: el mantenedor ha probado.
2. Aporta el entorno exacto: app + versión, Android, teléfono, tamaño de la biblioteca.
3. Aporta el caso mínimo: si con un archivo grande falla, intenta con el más pequeño que falle.
4. Aporta el log literal (no la descripción).
5. Ofrece una prueba de ida y vuelta: «si me pasas X, te digo qué sale».
6. Si sigue sin repetirse, queda abierto con la etiqueta «needs info» y tú decides si seguir.

---

## 4 · Cómo reducir un fallo a su mínimo

- ¿Falla siempre o a veces? (frecuencia)
- ¿Con cualquier serie o con una? (dato)
- ¿Con cualquier red o solo una? (entorno)
- ¿Después de qué acción? (secuencia)
- ¿Desde cuándo? (versión)

Cada respuesta «solo con…» es una pista que vale más que veinte «me pasa otra vez».

---

## 5 · Las trampas

- **Insistir sin datos**: molesta y no ayuda.
- **Reabrir un issue cerrado sin evidencia nueva**: las reglas de cada repo lo dicen.
- **Cambiar el tema del issue**: un problema, un issue.
- **Aceptar «será tu teléfono» y rendirse sin probar**: puede ser cierto, pero se prueba (otra versión, otro archivo).
- **Fingir que se reprodujo**: peor que el fallo original.

---

## 6 · En esta casa (medido)

- #305 (Flutter): la respuesta fue «funciona en mi teléfono». En vez de discutir, se midió más: el cuelgue era contención del candado por mis propios intentos, y el SDK carecía de adb y build-tools. Corregido eso, `flutter doctor`: «No issues found!». La corrección se publicó reconociendo que el mantenedor tenía razón.
- #68 (ShinKu): se respondió con lo que el código hace, no con lo que se creía.
- ShinKu #70: el propio autor del issue corrigió sus afirmaciones anteriores cuando volvió a medir («dos de mis afirmaciones eran falsas»): así se hace.

---

## 7 · Plantilla para responder

```
Contexto: app X versión Y, Android Z, teléfono W, biblioteca de N series.
Pasos: 1) … 2) … 3) …
Esperado: …
Obtenido: … (error literal: …)
Frecuencia: siempre / a veces / una vez
He probado: …
No he podido verificar: …
Log: …
```

Si con esto sigue sin reproducirse, no es que el fallo no exista: es que falta una condición que quizá nunca se sabrá. Se declara y se sigue.

---

## 8 · Ejercicio de hoy

Toma un issue tuyo que esté «needs info» y rellena la plantilla de arriba, aunque nadie la lea hoy: mañana te sirve a ti.
