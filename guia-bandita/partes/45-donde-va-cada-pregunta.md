# La Bandita 45 · ¿Discord, GitHub o foro? Dónde va cada pregunta

*Preguntar en el sitio equivocado es la forma más rápida de no recibir respuesta. Cada canal tiene su oficio.*

---

## 1 · La idea, con Feynman

Es como en un pueblo: al médico se le pregunta de salud en su consulta, no en la panadería. Cada canal tiene su función, y respetarla hace que te respondan.
- Chat (Discord/WhatsApp): dudas rápidas, conversación.
- Issues: defectos reproducibles y peticiones concretas.
- Foro/wiki: conocimiento que se queda.
- PR: código propuesto.

---

## 2 · La tabla de canales

| Canal | Para qué | No para |
|---|---|---|
| Discord / WhatsApp del proyecto | «¿cómo hago…?», ayuda rápida, dudas | bugs largos con logs (se pierden en el chat) |
| Issues de GitHub/GitLab | bug reproducible, petición con caso | preguntas de uso general |
| Discussions (si existe) | ideas, preguntas abiertas | reportes de crash |
| Wiki / docs | guías que se consultan | conversación |
| PR | cambio de código propuesto | debate de diseño (va al issue) |
| Foros de terceros (Reddit, XDA) | experiencia de usuarios | reportar al proyecto |
| Correo/seguridad | vulnerabilidades | bugs normales |

## 3 · Cómo decidir en 5 segundos

- ¿Es «cómo se hace»? → chat o docs.
- ¿Es «esto no funciona y puedo reproducirlo»? → issue.
- ¿Es «esto no funciona pero no sé reproducirlo»? → chat primero; si se confirma, issue.
- ¿Es «debería añadirse X»? → issue con caso de uso (o discussions).
- ¿Es «he hecho un cambio»? → PR (si el repo lo acepta).

## 4 · Las trampas

- **Bug crítico en el chat**: se pierde. Va al issue.
- **«Cómo hago» en issues**: se cierra como no válido.
- **Preguntar en cinco canales a la vez**: se repite y se cansa.
- **Pedir ayuda en el PR de otro**: el hilo es del PR.
- **Seguridad en público**: vulnerabilidad → canal privado del proyecto.

## 5 · En esta casa (medido)

- La guía de issues de antigem manda las preguntas «cómo se hace» a Discord/WhatsApp y exige plantilla para los issues.
- ShinKu: los issues en inglés, con plantilla del repo; los «feat» con su caso de uso.
- Nuestra regla: un issue en el repo ORIGINAL, nunca en el clon.

## 6 · Ejercicio de hoy

Tienes tres cosas que preguntar; colócalas en su canal:
1. «¿Cómo importo mi respaldo?» → ______
2. «La app se cierra al importar un respaldo de 200 MB (log adjunto)» → ______
3. «He hecho un cambio en el lector, ¿lo revisan?» → ______
(Solución: chat/docs · issue · PR si el repo acepta.)
