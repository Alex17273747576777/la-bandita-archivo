# La Bandita 117 · Variables, funciones y errores: el segundo día

*Con lo del primer día ya puedes hacer algo: guardar valores, repetir, mostrar. Hoy toca lo que lo hace útil: funciones, condiciones y los tres errores de siempre.*

---

## 1 · Variables y tipos

```python
edad = 26          # entero
nombre = "Can"     # texto
altura = 1.80      # decimal
vivo = False       # booleano
```

El **tipo** importa: `"26" + 1` falla; `26 + 1` da 27. Se convierte con `int("26")`.

## 2 · Condiciones

```python
if edad >= 18:
    print("adulto")
else:
    print("menor")
```

- `if` pregunta; `else` es el resto.
- `==` compara (¡no `=`!, que asigna).
- La indentación define el bloque.

## 3 · Funciones

```python
def saludo(nombre):
    return "hola, " + nombre

print(saludo("bandita"))
```

- `def` define, `return` devuelve.
- Una función hace **una** cosa y tiene nombre claro.
- Se prueba con valores raros: vacío, cero, negativo.

## 4 · Los tres errores de siempre

1. **SyntaxError**: algo mal escrito (falta `:`, paréntesis). Se lee la línea que dice.
2. **NameError**: usaste un nombre que no existe (variable sin crear o mal escrito).
3. **TypeError**: operaste tipos distintos (`"1" + 1`).

Los tres se leen abajo: el error dice la línea y el tipo.

## 5 · Las trampas

- `=` vs `==` (el más común).
- Comparar texto con número.
- Olvidar `return`.
- Funciones que hacen demasiado.

## 6 · En esta casa (medido)

- El validador del molde pasó por tres correcciones de su propio código antes de estar en verde (los errores propios, corregidos y declarados).
- La regla: un error no se esconde; se lee, se corrige y se prueba.

## 7 · Ejercicio de hoy

Escribe `maximo(a, b)` que devuelva el mayor. Pruébala con (1,2), (5,3), (2,2) y (-1,-9). Si falla con alguno, ya estás programando.
