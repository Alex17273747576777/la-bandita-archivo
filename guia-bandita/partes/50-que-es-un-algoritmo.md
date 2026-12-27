# La Bandita 50 · Qué es un algoritmo (sin matemáticas)

*La palabra suena a matemáticas. En realidad es una receta ordenada: pasos finitos para resolver algo. Lo usas cada día.*

---

## 1 · La idea, con Feynman

Un algoritmo es una receta de cocina: ingredientes (datos), pasos en orden, resultado.
- Hacer café: pasos finitos, resultado claro.
- Buscar tu manga en la biblioteca: mirar una por una (lento) o saltar a la estantería correcta (rápido).
Ambas son algoritmos; la diferencia es el **coste**.

---

## 2 · Tres ejemplos de la vida

1. **Ordenar tu biblioteca**: por título (alfabético), por autor, por leídos. Tres algoritmos, tres órdenes.
2. **Buscar la palabra en un libro**: página por página (búsqueda lineal) o índice alfabético (búsqueda binaria).
3. **Una receta de arepas**: pasos exactos; si cambias el orden, saben distinto.

## 3 · El coste, dicho sin fórmula

- **Lineal**: mirar N cosas una por una. 10.000 mangas → hasta 10.000 miradas.
- **Binaria**: partir a la mitad cada vez. 10.000 → ~14 miradas (log₂).
- **Cuadrática**: comparar cada una con todas. 10.000 → 100 millones (se siente lento).

Eso es todo lo que hace falta saber: el algoritmo decide cuánto trabajo crece con los datos.

## 4 · Qué hace bueno a un algoritmo

1. **Correcto**: da el resultado correcto.
2. **Finito**: termina.
3. **Eficiente**: no hace trabajo de más.
4. **Claro**: otra persona lo puede seguir.

## 5 · Las trampas

- **Confundir algoritmo con programa**: el algoritmo es la idea; el programa, una implementación.
- **«Funciona con mis datos»**: prueba con bordes (vacío, uno, miles, repetidos).
- **Optimizar sin medir**: primero se mide dónde duele.
- **Recursión sin caso base**: el algoritmo que se llama a sí mismo sin parar (infinito).

## 6 · En esta casa (medido)

- el decodificador de ShinKu: elige entre decodificar regiones o el bitmap completo según el formato, y trocea en bandas para no cargar la página entera (un algoritmo de memoria, explicado en el issue #75).
- el espejo: compara 13 cabezas en 20 s porque no descarga los repos (evita el trabajo de más).
- el validador de publicaciones: recorre una vez y comprueba 13 cosas (lineal, no cuadrático).

## 7 · Ejercicio de hoy

Escribe el algoritmo de algo que haces a diario (preparar el desayuno):
1. Pasos, numerados: ______
2. ¿Termina? ______
3. ¿Qué pasa si falta un ingrediente? ______

El punto 3 es el que enseña: un algoritmo sin manejo de errores es una ilusión.
