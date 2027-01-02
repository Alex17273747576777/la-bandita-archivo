# La Bandita 127 · Código limpio: el que se puede leer mañana

*Limpio no es bonito: es el que otro (o tú en un mes) entiende sin esfuerzo. Reglas cortas, con porqué.*

---

## 1 · La idea, con Feynman

El código se escribe una vez y se lee cien. Limpio es como una cocina ordenada: no por estética, para encontrar el cuchillo sin abrir todos los cajones.

## 2 · Las reglas que más pagan

1. **Nombres que dicen qué es**: `tiempo_espera`, no `t`.
2. **Funciones cortas**: una cosa cada una.
3. **Sin números mágicos**: `MAX_INTENTOS = 3`, no un 3 perdido.
4. **Sin duplicar**: si lo copiaste dos veces, es una función.
5. **Estructura antes que comentario**: si necesitas explicar el código, prueba a simplificarlo.
6. **Errores explícitos**: `try/except` que dice qué pasó, no uno vacío.
7. **Una sola indentación profunda**: si hay 4 niveles, algo se puede extraer.

## 3 · El antes / después

Antes:
```python
def f(l):
    r = []
    for x in l:
        if x > 0:
            r.append(x*2)
    return r
```

Después:
```python
def dobles_positivos(numeros):
    return [n * 2 for n in numeros if n > 0]
```

Mismo comportamiento, más claro. (La prueba decide: se ejecuta con [-1,0,2] → [4].)

## 4 · Las trampas

- Limpiar sin pruebas: rompes sin saber.
- Comentarios que mienten (dicen lo que el código ya no hace).
- Refactorizar y cambiar comportamiento a la vez.
- Nombres en spanglish mezclados.

## 5 · En esta casa (medido)

- La regla: cualquier cambio con su prueba, y el antes/después medido.
- El validador del molde: 13 pruebas y varias correcciones propias (nombres y lógica) antes de estar verde.

## 6 · Ejercicio de hoy

Toma una función que escribiste hoy y renómbrala:
1. Antes: ______
2. Ahora: ______
3. ¿Cambió alguna prueba? ______ (si no, el nombre solo era feo; si sí, el nombre mentía)
