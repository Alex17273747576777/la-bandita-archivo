# La Bandita 111 · Cuánto puedes confiar (intervalos sin fórmulas)

*«Tarda 2 s» es una medida; «tarda 2 s ± 0,5» es una medida honesta. La incertidumbre no es debilidad: es parte del dato.*

---

## 1 · La idea, con Feynman

Una medida es un tiro al blanco: un número es el centro del disparo, la incertidumbre es el círculo que abarca los demás. Sin círculo, no sabes si el siguiente tiro cae lejos.
Decir «2 s» sin el círculo es afirmar que todos los tiros dieron en el centro: casi nunca es verdad.

## 2 · De dónde sale la incertidumbre

- Variación natural (cada ejecución tarda algo distinto).
- El aparato (unos teléfonos más rápido que otros).
- Lo que se dejó fuera (medido con la app abierta o cerrada).
- Redondeo.

## 3 · Cómo se comunica (simple)

- «Mediana 2 s, peor caso 3,4 s, en 5 intentos, en este teléfono».
- «Entre 1,5 y 2,4 s según la serie abierta».
- «No medido: cuánto tarda con 40.000 entradas».

Tres formas, todas honestas, sin fórmulas.

## 4 · Las trampas

- Dar el mejor caso como si fuera el típico.
- Comparar dos números ± grandes sin decir que se solapan.
- Ocultar la varianza con un decimal de más.

## 5 · En esta casa (medido)

- Build de Gradle: intentos de 150–550 s; el daemon nunca arrancó: se declara el rango, no un número.
- Flutter: 2,9 s medido (con `time`: 2,939).
- Enlaces: 41/41 vivos al corte (cero incertidumbre en el conteo, fecha con hora).

## 6 · Ejercicio de hoy

Mide 3 veces algo que tardes en hacer y escribe el resultado con el formato de la sección 3.
1. ______ 2. ______ 3. ______
Mediana: ______ Peor: ______
