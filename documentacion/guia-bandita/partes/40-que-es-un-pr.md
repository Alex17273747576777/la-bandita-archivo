# La Bandita 40 · Qué es un PR y cuándo NO enviarlo

*Un PR (pull request) es una propuesta de cambio. Bien usado, es la mejor forma de contribuir; mal usado, es ruido que cansa a los mantenedores.*

---

## 1 · La idea, con Feynman

Un PR es como entregar un trabajo: lo revisará alguien antes de aceptarlo. Por eso:
- pequeño y enfocado (un problema, un cambio);
- con su explicación (qué, por qué, cómo se probó);
- con sus pruebas (si el proyecto las tiene);
- con respeto (el mantenedor decide, no tú).

## 2 · Cuándo NO enviarlo

- **El repo dice que no:** muchos proyectos (AniZen, por ejemplo) piden **no** abrir PR y se integra por ramas. Su regla manda.
- **No hay issue (y el proyecto lo exige):** muchos piden issue → aprobación → código.
- **No sabes si funciona:** un PR sin compilar es una promesa. Mejor un issue con la idea y la evidencia.
- **Es un cambio enorme y sin acordar:** primero se propone.
- **Es solo formato o renombres sin beneficio medido:** se rechaza casi siempre.
- **Es para un repo ajeno sin que nadie te lo haya pedido y no aporta:** se analiza y se sugiere, no se impone.

## 3 · Cómo se hace bien

1. Fork (o rama, si eres colaborador).
2. Rama con nombre claro: `fix/duplicates-rank`.
3. Cambio mínimo con su prueba.
4. Ejecuta las pruebas del proyecto **como las pida** (a veces `./gradlew :app:testDebugUnitTest`).
5. PR con:
   - título: qué hace, en una frase;
   - cuerpo: `Closes #N`, qué cambia, cómo se probó (teléfono/versión si aplica), capturas si es pantalla;
   - lo que no verificaste.
6. Responde a la revisión; no reabras el mismo debate.

## 4 · Las trampas

- **PR gigante con 20 cambios**: imposible de revisar; se divide.
- **PR sin issue**: en repos que lo exigen, se cierra sin leer.
- **PR que reescribe todo el estilo**: se rechaza aunque funcione.
- **Discutir en el PR**: los debates van al issue.
- **Abandonar el PR tras comentarios**: 14 días sin respuesta y se cierra.

## 5 · En esta casa (medido)

- Decisión vigente (Q4→B): **no se prepara PR al original** hasta que el mantenedor lo pida. Se publican las mediciones.
- ShinKu #43: un PR propio (en el fork, del que se es admin) con las funciones implementadas y probadas.
- El #75 de ShinKu es solo un informe, sin PR: como debe ser.

## 6 · Alternativas al PR que también ayudan

- Un issue con diagnóstico y propuesta.
- Un comentario con la tabla real del proyecto.
- Una prueba manual de una release.
- Una traducción por el sistema oficial (Weblate).
- Un banco de pruebas en tu clon, ofrecido en el issue.

## 7 · Ejercicio de hoy

¿Tienes un cambio pendiente en algún proyecto?
1. ¿Respeta sus reglas (PR sí/no)? ______
2. ¿Tiene issue? ______
3. ¿Está probado? ______

Si las tres son sí, adelante. Si no, la mejor contribución hoy es el issue.
