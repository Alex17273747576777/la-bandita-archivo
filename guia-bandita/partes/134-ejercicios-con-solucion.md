# La Bandita 134 · Ejercicios con solución (el músculo)

*Diez ejercicios cortos, de menos a más, con su solución al final. Se hacen en el teléfono.*

---

## 1 · Los ejercicios

1. **Saludo**: función que reciba un nombre y devuelva «hola, X».
2. **Par o impar**: función que diga si un número es par.
3. **Mayor de tres**: el máximo de a, b, c.
4. **Cuenta de vocales**: cuántas vocales tiene un texto.
5. **Invertir**: un texto al revés.
6. **Lista de pares**: de una lista, los que son pares, en orden.
7. **Suma de lista**: sin usar `sum`.
8. **Palíndromo**: ¿se lee igual al revés? (ignorando mayúsculas y espacios)
9. **FizzBuzz**: del 1 al 15: múltiplo de 3 «Fizz», de 5 «Buzz», de ambos «FizzBuzz», si no el número.
10. **Fichero**: leer un fichero y contar sus líneas sin cargarlo entero.

## 2 · Soluciones (para comparar, no para copiar antes)

```python
def saludo(n): return f"hola, {n}"
def par(n): return n % 2 == 0
def mayor(a,b,c): return max(a,b,c)
def vocales(t): return sum(1 for c in t.lower() if c in "aeiou")
def invertir(t): return t[::-1]
def pares(l): return [x for x in l if x % 2 == 0]
def suma(l): return sum(l)
def palindromo(t):
    t = "".join(c.lower() for c in t if c.isalnum())
    return t == t[::-1]
def fizzbuzz(n):
    for i in range(1, n+1):
        print("FizzBuzz" if i%15==0 else "Fizz" if i%3==0 else "Buzz" if i%5==0 else i)
def lineas(f):
    with open(f, "rb") as fh:
        return sum(t.count(b"\n") for t in iter(lambda: fh.read(1<<20), b""))
```

La 10 es la interesante: lee por trozos en vez de cargar todo (como una app bien hecha).

## 3 · Cómo se corrigen

Para cada uno: prueba con el caso normal, con el vacío, con el borde. Si tu solución y la de arriba difieren, decide cuál es más clara (no cuál es más corta).

## 4 · En esta casa (medido)

- Ejercicio 10 = el mismo patrón que un backup en streaming: leer por bloques, no todo de golpe.
- Ejercicio 8 = el mismo patrón que el normalizado de títulos que hoy vive en un LIKE: por eso se reportó.

## 5 · Ejercicio de hoy

Haz los 10 (o los 5 que puedas), con sus pruebas. El 8 y el 10 valen doble.
