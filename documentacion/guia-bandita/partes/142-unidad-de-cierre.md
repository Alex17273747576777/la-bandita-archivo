# La Bandita 142 · La unidad de cierre: los cuatro pasos que no se saltan

*Quinta herramienta del taller. Terminar algo no es «guardarlo»: es una unidad cerrada que no deja el archivo a medias.*

---

## 1 · La idea, con Feynman

Cerrar bien es como salir de casa: no basta con cerrar la puerta; hay que apagar la luz, cerrar la llave del agua y llevarse las llaves. Un cambio sin sus cuatro pasos deja la casa encendida.

## 2 · Los cuatro pasos

1. **Nota en CORAZON**: qué cambió y por qué (la regla queda escrita).
2. **Acta**: el documento que registra la decisión y su evidencia.
3. **Índice**: el mapa de reglas se actualiza (si no, la nota es invisible).
4. **Resello**: el sello se rehace y se encadena (si no, el archivo no cuadra).

Y después: commit, push y CI en verde.

## 3 · Por qué los cuatro juntos

- Solo la nota: la decisión se olvida.
- Solo el acta: sin regla escrita ni sello.
- Sin resello: el sello se rompe (el árbol cambió).
- Sin push: el trabajo vive en un disco que se borra.

Es «todo junto o no es cierre» (la misma regla del Lote 01–70 de la casa).

## 4 · El ejemplo real

El 12-dic se cerró la unidad de G7 y del desfase documental: nota en el CORAZON (2 notas fechadas), acta (`docs/ACTA-2026-12-12-G7-y-conteo.md`), 2 entradas en el índice, resello (`lote-2026-12-12`, 14.538 archivos, huella 4c120685… ← aa13b6a2…), y push verificado 9/9 por raw+sha256.

## 5 · Las trampas

- Resellar sin acta (prohibido por la casa).
- Acta sin sello.
- Push doble «para ver si pasa» (cancela el CI).
- Cerrar con pendientes «que se arreglan luego».

## 6 · Ejercicio de hoy

Piensa un cambio que hiciste hoy y responde:
1. ¿Está escrito en algún sitio? ______
2. ¿Tiene prueba? ______
3. ¿Está subido? ______
4. ¿Se puede deshacer? ______
Si falta alguno, no está cerrado.
