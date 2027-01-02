# La Bandita 137 · Los diez mensajes de error más comunes (y qué hacer)

*Casi todos los errores del primer año son diez. Reconocerlos ahorra horas.*

---

1. **`SyntaxError: invalid syntax`** (Python) / **`expecting ')'`** (Kotlin)
   Falta un paréntesis, dos puntos o coma. Mira la línea que dice (y la anterior).

2. **`IndentationError`**
   La sangría no es uniforme. En Python el bloque debe estar alineado.

3. **`NameError: name 'x' is not defined`**
   Usaste una variable sin crearla (o mal escrita).

4. **`TypeError: can only concatenate str (not "int") to str`**
   Mezclaste texto y número: `str(n)` o `int(t)`.

5. **`IndexError: list index out of range`**
   Pediste la posición 5 de una lista de 3.

6. **`KeyError: 'campo'`**
   La clave no existe: usa `.get("campo")`.

7. **`FileNotFoundError`**
   La ruta no existe (¿espacios? ¿$/TMPDIR?).

8. **`ModuleNotFoundError`**
   Falta el paquete (`pip install`) o el `sys.path` no incluye la carpeta.

9. **`NullPointerException` / `Null can not be a value`** (Kotlin)
   Algo valía null. Usa `?.`, `?:` o comprueba antes.

10. **`OutOfMemoryError` / killed 137**
    Memoria: reduce el tamaño, trocea, o mira el heap.

---

## La regla de oro

El mensaje no es un castigo: es la pista más concreta que tendrás.
1. Léelo entero.
2. Ve a la línea que dice (y a la anterior).
3. Comprueba la hipótesis con una prueba pequeña.
4. Solo después, busca en el buscador (con el mensaje exacto).

## En esta casa (medido)

- `NameError` del primer programa de la ruta: se corrigió leyendo, no copiando.
- `ModuleNotFoundError: sistema_experto`: se arregló con un `conftest.py` que añade la carpeta al path (13 pruebas en verde).
- El daemon de Gradle que no arranca: no es un error de código, es de memoria del entorno (límite medido).

## Ejercicio de hoy

Provoca tres errores a propósito (un `NameError`, un `TypeError` y un `IndexError`), lee cada mensaje y corrígelo. Tres errores entendidos valen más que treinta copiados.

Y un consejo de cierre: guarda una libreta con los errores que más te costaron. En un mes tendrás tu propio manual, con los diez errores que a TI te pasan, que vale más que cualquier lista genérica porque está medido en tu taller. Un error anotado es un error que no vuelves a pagar dos veces.

Y si un error no está en la lista, no pasa nada: anótalo con su mensaje exacto y su línea; en la próxima pasada será uno de los tuyos.
