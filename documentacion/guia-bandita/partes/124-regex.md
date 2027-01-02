# La Bandita 124 · Expresiones regulares: buscar patrones sin morir

*Las «regex» son el idioma para decir «busca esto que sigue este patrón». Poderosas y peligrosas: un carácter mal puesto y no encuentra nada.*

---

## 1 · La idea, con Feynman

Una regex es un molde de galletas: describes la forma y solo encajan las que la tienen. `\d+` es el molde «uno o más dígitos»: encaja «42», no «cuarenta».

## 2 · Las piezas básicas

| Símbolo | Significa |
|---|---|
| `.` | cualquier carácter |
| `\d` | un dígito |
| `\w` | letra, número o _ |
| `\s` | espacio |
| `+` | uno o más |
| `*` | cero o más |
| `?` | opcional |
| `[abc]` | uno de esos |
| `[^abc]` | cualquiera menos esos |
| `^` `$` | inicio / fin de línea |
| `(...)` | grupo |
| `\|` | o |

Ejemplo: `^#\s+(.+)` = «una línea que empieza por #, espacio, y algo que se captura».

## 3 · En la práctica (Python)

```python
import re
texto = "Issue #75 abierto el 2026-12-13"
m = re.search(r"#(\d+)", texto)
print(m.group(1))                      # 75
print(re.findall(r"\d{4}-\d{2}-\d{2}", texto))   # ['2026-12-13']
```

Y en el terminal: `grep -E 'patron' fichero`.

## 4 · Las trampas

- Escapar: `\d` en Python dentro de `r"\d"` (raw string) se lee bien; `"\d"` avisa.
- `.` también casa con comillas y paréntesis que no querías.
- `+` es goloso: `a+` coge todo lo posible; con `?` (`a+?`) coge lo mínimo.
- Paréntesis mal cerrados: el error más común.
- Probar con un caso y creer que funciona con todos.

## 5 · El método

1. Escribe el patrón con un ejemplo.
2. Prueba con algo que **debe** casar.
3. Prueba con algo que **no debe** casar.
4. Si falla, recorta el patrón por partes.

## 6 · En esta casa (medido)

- El extractor de URLs: `https?://[^ )"<>]+` encontraba 82; al no quitar el backtick final, 34 «muertas» falsas. Corregido con `sed 's/[`.,;:]*$//'`: 41/41 vivas.
- Los validadores usan `re` con pruebas que muerden: cada patrón tiene su caso válido e inválido.

## 7 · Ejercicio de hoy

Escribe un patrón que encuentre fechas `2026-12-15` y pruébalo:
```python
re.findall(r"\d{4}-\d{2}-\d{2}", "hoy es 2026-12-15 y ayer 2026-12-14")
```
1. Qué devuelve: ______
2. Qué patrón escribirías para fechas `15/12/2026`: ______
