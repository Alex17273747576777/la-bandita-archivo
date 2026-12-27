# La Bandita 116 · Primer programa en Python, línea a línea

*El primer programa no se copia: se entiende. Cada línea con su porqué.*

---

## 1 · El programa

Abre el terminal y escribe:

```bash
python -c 'print("hola, bandita")'
```

Sale: `hola, bandita`.

Y ahora el mismo programa en un fichero:

```bash
printf 'print("hola, bandita")\n' > hola.py
python hola.py
```

## 2 · Línea a línea

- `print(...)` es una **función**: una orden con nombre que hace algo (aquí, mostrar).
- `"hola, bandita"` es un **texto** (entre comillas): el argumento que le pasas.
- Los paréntesis son la llamada: sin ellos, `print` sería solo el nombre de la función.
- `python hola.py` significa: ejecuta el fichero `hola.py` con el programa `python`.

## 3 · Tu primer bug (a propósito)

```bash
python -c 'print(hola)'
```

Sale: `NameError: name 'hola' is not defined`.

Lee el error: "no está definido". ¿Por qué? Porque `hola` sin comillas es una **variable** (un nombre), y no existe. Las comillas convierten un nombre en un texto. Ese es el primer error entendido de la ruta, y vale más que veinte copiados.

## 4 · Un programa que hace algo

```python
nombre = "Bandita"
print("hola,", nombre)
veces = 3
for i in range(veces):
    print(i + 1, "vez")
```

- `nombre = "Bandita"`: guarda un valor en un nombre (variable).
- `print("hola,", nombre)`: muestra el texto y el valor de la variable.
- `for i in range(3):`: repite 3 veces (i = 0, 1, 2).
- La **indentación** (los espacios) es obligatoria en Python: marca qué está dentro del bucle.

Ejecútalo:
```bash
python hola.py
```

## 5 · Las trampas del primer día

- Copiar sin ejecutar: lo que no corre, no se entiende.
- El error es tu amigo: dice qué línea y qué palabra (léelo).
- La indentación no es estilo: en Python es sintaxis.
- Las comillas: `"texto"` no es `texto`.

## 6 · Ejercicio de hoy

Cambia el programa para que diga tu nombre y cuente hasta 5. Después rompe algo a propósito (quita los paréntesis de `print`) y lee el error. Eso último es lo que más enseña.
