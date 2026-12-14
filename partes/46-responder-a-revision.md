# La Bandita 46 · Cómo responder a una revisión de código

*Alguien se tomó su tiempo en leer tu cambio. La revisión no es un ataque: es la revisión gratuita más valiosa que tendrás.*

---

## 1 · La idea, con Feynman

Es como un corrector de un libro: señala dónde se pierde el lector. El autor que discute cada nota tarda más y aprende menos; el que pregunta «¿por qué?», entiende y mejora.
Regla: la revisión es del código, no de ti.

---

## 2 · Cómo leer una revisión

1. Léela entera sin responder.
2. Separa:
   - **correcto**: lo aplicas;
   - **duda**: preguntas por qué;
   - **en desacuerdo**: explicas con datos (no con «es mi estilo»).
3. Responde en el mismo hilo, comentario por comentario.
4. Aplica en commits pequeños y claros.
5. Pide re-revisión cuando esté.

## 3 · Las trampas

- **Tomárselo personal**: «esto está mal» habla del código.
- **Ignorar comentarios**: el PR se cierra por inactividad.
- **Aceptar todo sin entender**: peor que discutir.
- **Cambiar 20 cosas a la vez tras la revisión**: nadie puede re-revisar eso.
- **Reabrir el debate cerrado**: si el mantenedor decidió, se respeta o se propone otra cosa.

## 4 · Cómo responder a cada tipo

| Comentario | Respuesta |
|---|---|
| «Esto puede ser null» | «Comprobado: no lo es por X; añado un test que lo cubre» |
| «¿Por qué así?» | «Porque Y; la alternativa Z rompía…» |
| «Renombra esto» | aplicado, sin drama |
| «No me convence el enfoque» | propone alternativa o pide criterio |
| «Esto rompe los tests» | «Tienes razón, lo reproduzco y lo arreglo» |

## 5 · El valor oculto

Una revisión que señala un fallo **antes** de publicarse vale más que diez issues de usuarios después.
Aunque el PR no se acepte, la revisión enseña: ese aprendizaje es tuyo.

## 6 · En esta casa (medido)

- ShinKu #43: PR en el fork propio, con funciones probadas y revisadas.
- El #75 es un informe sin PR: cuando se piden datos, se dan; cuando se pide código, se hace; no antes.
- La corrección del #305 se hizo tras la respuesta del mantenedor: se aceptó que él tenía razón cuando la medición lo mostró.

## 7 · Ejercicio de hoy

Recupera el último comentario que recibiste en un PR:
1. Qué decía: ______
2. Qué hice: ______
3. Qué debí hacer: ______

La diferencia entre 2 y 3 es la lección.
