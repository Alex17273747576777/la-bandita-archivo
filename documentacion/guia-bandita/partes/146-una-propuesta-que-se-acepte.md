# La Bandita 146 · Una propuesta que un mantenedor acepte

*Octava herramienta: el oficio de proponer. No basta con tener razón; hay que hacer fácil el «sí».*

---

## 1 · La idea, con Feynman

Proponer es como pedir un préstamo: el banco no decide si tu idea es bonita, sino si puede confiar en que la devuelves. Aquí: ¿el mantenedor puede confiar en que tu cambio no le costará horas?

## 2 · La estructura de una propuesta aceptable

1. **El problema, reproducido**: no «estaría bien», sino «al hacer X pasa Y» (con versión y pasos).
2. **La causa, medida**: el fichero y la línea (o la tabla real).
3. **La propuesta pequeña primero**: un cambio mínimo que mejora ya.
4. **El plan grande como destino**, no como primer paso.
5. **La prueba que muerde**: cómo se demuestra que el cambio arregla.
6. **Lo que no cubre**: declarado.
7. **El coste**: qué módulos toca, qué rompe.

## 3 · El tono

- Describir, no juzgar: «el CI no ejecuta pruebas», no «el CI es un desastre».
- Reconocer lo que ya está bien.
- Ofrecer el banco de pruebas.
- Respetar su decisión (puede decir no).

## 4 · Las trampas

- Proponer un PR enorme sin issue.
- Citar de memoria (verificar antes).
- Pedir permiso para todo sin aportar nada.
- Discutir cuando te piden más datos: aportarlos.

## 5 · En esta casa (medido)

- ShinKu #68: respuesta con ficheros, líneas y la pieza que falta (5ª opción), sin pedir nada.
- ShinKu #75: 9 hallazgos, cada uno con línea, hipótesis y cómo medir; sin PR.
- AniZen #117: «CI runs no test» con la medición de 0 de 6 workflows.
- Q4→B: se publica la medición y se espera a que pidan código.

## 6 · La plantilla

```
## Problema
...
## Causa (medida)
fichero:línea ...
## Propuesta
- pequeña: ...
- destino: ...
## Cómo se prueba
...
## Lo que no cubre
...
```
