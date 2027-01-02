# La Bandita 141 · El acta: registros que no se pueden inflar

*Cuarta herramienta del taller. El acta es la lista de lo hecho, con su estado y su prueba detrás. Su valor: no se puede marcar «cumplido» sin la salida de herramienta.*

---

## 1 · La idea, con Feynman

El acta es como el cuaderno de un médico: cada visita, su fecha, su diagnóstico y su receta. Un cuaderno que dice «todo bien» sin recetas no sirve.
Aquí cada entrada tiene estado: CUMPLIDO · EN CURSO · PENDIENTE · BLOQUEADO.

## 2 · Las reglas

1. Una entrada sin salida de herramienta no es CUMPLIDO.
2. Lo que no se puede hacer aquí: BLOQUEADO con su razón medida al lado (no «pendiente» para siempre).
3. Si un estado llega a 0, su fila no se borra: 0 es información.
4. La tabla debe cuadrar consigo misma (se re-cuenta).

## 3 · Un fallo real del acta

`acta.py` borraba la fila de PENDIENTE cuando llegaba a 0, y la comprobación siguiente fallaba porque no la encontraba. La herramienta se contradecía a sí misma.
Arreglo: la fila se queda aunque sea 0, y una autoprueba de 8 comprobaciones lo cubre. Se arregla la herramienta, no el documento.

## 4 · Los estados del acta de hoy (de tu workspace)

61 entradas · 57 CUMPLIDO · 3 BLOQUEADO · 1 PENDIENTE (de tu fuente, citado con origen; no re-medido aquí).

## 5 · Por qué no se infla

- Cada cumplido tiene salida detrás.
- Los bloqueos llevan su causa.
- El re-cuento automático caza discrepancias.

## 6 · Ejercicio de hoy

Haz el acta de tu día:
```
[ ] tarea 1 · prueba: ...
[ ] tarea 2 · prueba: ...
```
Y al final: ¿cuántas tienen prueba de verdad? Esa es tu cifra honesta.
