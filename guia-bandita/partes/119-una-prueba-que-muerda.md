# La Bandita 119 · Una prueba que muerde

*Una prueba que nunca ha fallado no ha probado nada: puede estar siempre en verde aunque el código esté roto. La prueba buena se demuestra saboteándola.*

---

## 1 · La idea, con Feynman

Una prueba es un detector de humo: si no sabes si pita cuando hay humo, no sirve de nada. Se prueba el detector con humo de verdad (a propósito) antes de confiar en él.
Eso es «morder»: la prueba debe ponerse roja cuando el código se rompe.

## 2 · Python: unittest o pytest

```python
def suma(a, b):
    return a + b

def test_suma():
    assert suma(2, 3) == 5
    assert suma(-1, 1) == 0
```

Se ejecuta con `pytest -q` o `python -m unittest`.

## 3 · El sabotaje (la prueba de la prueba)

1. La prueba está en verde.
2. Rompe el código a propósito (`return a - b`).
3. La prueba debe ponerse **roja**.
4. Restaura el código.

Si sigue verde con el código roto, la prueba no muerde: se reescribe.

## 4 · Qué prueba una prueba

- El caso normal.
- El borde (vacío, cero, negativo, muy grande).
- El fallo que ya ocurrió (para que no vuelva).

## 5 · Las trampas

- Probar la función con la misma lógica que la función (no prueba nada).
- Pruebas que dependen de internet o de la hora.
- Probar solo el caso feliz.
- Un test que borra ficheros reales (usar `TMPDIR`).

## 6 · En esta casa (medido)

- El validador del molde: 13 pruebas; las primeras versiones tenían fallos propios (mapa, conjuntos, FAQ) que las pruebas cazaron antes de darlo por bueno.
- El kit del archivo: 10/10 en el banco `v2/fed4` con JUnit por consola.
- La regla: `NOCOMPILA` y `SIN DEPENDENCIAS` se distinguen de «no cazado».

## 7 · Ejercicio de hoy

Escribe una función `doble(x)` y su prueba. Después sabotea la función (`x + 1`) y comprueba que la prueba se pone roja. Restaura. Ese viaje de ida y vuelta es el día que aprendiste a probar.
