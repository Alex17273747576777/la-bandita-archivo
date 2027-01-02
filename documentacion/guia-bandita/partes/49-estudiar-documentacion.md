# La Bandita 49 · Cómo estudiar documentación ajena

*La documentación de un proyecto ajeno es su manual de instrucciones. Leerla bien ahorra días; leerla mal los quema.*

---

## 1 · La idea, con Feynman

Estudiar documentación es como leer el mapa de una ciudad que no conoces: primero buscas dónde estás, después la calle que necesitas, y solo al final el barrio entero.
El error de novato: leer el mapa entero de arriba abajo. El acierto: ir con una pregunta.

---

## 2 · El orden que funciona

1. **README**: qué es, cómo se instala, cómo se usa.
2. **La guía de inicio** (getting started): el primer camino feliz.
3. **El índice** (docs/): qué hay y dónde.
4. **La página de TU problema** (no antes): busca la función o el error.
5. **El código**: cuando la documentación no alcanza, el código es la verdad.
6. **Los issues/changelog**: si algo cambió, está ahí.

## 3 · Leer con un lápiz

- Apunta las preguntas antes de leer: «¿cómo se configura?», «¿qué versión?».
- Subraya lo que responde.
- Anota lo que NO encuentras (esos son los huecos que luego reportas).
- Al final: escribe la respuesta con tus palabras. Si no puedes, no lo entendiste.

## 4 · Las cinco preguntas que siempre responden

1. ¿Qué versión documenta? (¿la mía?)
2. ¿Qué requisitos tiene?
3. ¿Cuál es el ejemplo mínimo que funciona?
4. ¿Dónde falla habitualmente? (FAQ, troubleshooting)
5. ¿Cómo sé que lo hice bien?

## 5 · Las trampas

- **Documentación desactualizada**: contrasta con el código (versión).
- **Ejemplos que no funcionan**: suelen ser de otra versión. Pega el error.
- **Documentación oficial vs. tutoriales de terceros**: primero la oficial, luego la comunidad.
- **Leer sin hacer**: la mitad se olvida. Haz el ejemplo.
- **Confundir la doc del proyecto con la de la herramienta que usa**: cada una tiene la suya.

## 6 · En esta casa (medido)

- ShinKu tiene `docs/` (arquitectura, diseño, FAQ, benchmarks) y `PROJECT_MEMORY.md` como punto de entrada; su AGENTS pide leer primero la memoria y ver el estado real antes de auditar.
- Antigem tiene `ISSUE_GUIDE.md`, `CONTRIBUTING.md` y `docs/`; su `AGENTS.md` limita lo que un agente debe tocar.
- La regla de la casa: se cita el fichero y la línea reales, nunca una estructura de memoria.

## 7 · Ejercicio de hoy

Elige una herramienta que uses (por ejemplo git) y busca en su documentación oficial:
1. El comando que resuelve algo que haces a mano: ______
2. Un ejemplo oficial que hayas probado: ______
3. Algo que no entendiste y anotaste: ______

Con tres respuestas, has estudiado más que leyendo veinte páginas sin pregunta.
