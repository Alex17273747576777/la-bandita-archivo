# La Bandita 160 · La sonda de sincronización: una prueba que muerde en el espejo

*Vigésima primera herramienta. La sonda comprueba que el espejo de estado sabe distinguir un cambio real de un ruido: sin eso, el espejo podría decir «cambió» siempre (o nunca).*

---

## 1 · Qué comprueba (6 comprobaciones)

- Un HEAD nuevo cuenta como cambio.
- Un `pushed_at` nuevo **sin** HEAD nuevo NO cuenta (evita falsos cambios).
- Un repo que falla se anota como fallo (no «sin cambios»).
- La pasada que tiene fallos se declara parcial.
- Leer dos veces seguidas no duplica.
- Una línea corrupta del historial no invalida las demás.

## 2 · Por qué importa

Un espejo que inventa ruido hace que nadie lo lea; uno que no distingue el fallo del éxito miente. La sonda es el sabotaje permanente del espejo.

## 3 · Su forma

- Se ejecuta con `sonda_sync.py --autoprueba`: 6 comprobaciones, 0 fallos.
- Es una prueba de la prueba: si el espejo se rompe, la sonda se pone roja.

## 4 · Las trampas

- Sonda que siempre pasa (no muerde).
- Probar con datos falsos que no se parecen a los reales.
- No actualizarla cuando el espejo cambia.

## 5 · En esta casa (medido)

`autoprueba sonda_sync: 6 comprobaciones, 0 fallos` (hoy).

## 6 · Ejercicio de hoy

Piensa en algo que compruebes a menudo (¿está subido? ¿cabe?) y escribe su sonda:
1. Qué comprueba: ______
2. Cómo sabes que muerde (un caso malo): ______
