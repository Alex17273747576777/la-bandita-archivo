# La Bandita 129 · JSON y APIs en Python (tu primer cliente)

*Casi todos los datos del mundo viajan en JSON por una API. Con 10 líneas de Python puedes leerlos tú.*

---

## 1 · El cliente mínimo

```python
import json, urllib.request

url = "https://api.github.com/repos/antigem/antigem"
with urllib.request.urlopen(url, timeout=30) as r:
    datos = json.load(r)
print(datos["full_name"], "·", datos["stargazers_count"], "estrellas")
```

- `urlopen` hace la petición (GET).
- `json.load` convierte el texto en un diccionario de Python.
- `datos["campo"]` accede.

## 2 · Leer una lista

```python
with urllib.request.urlopen("https://api.github.com/users/Alex17273747576777/repos?per_page=100") as r:
    repos = json.load(r)
for x in repos[:5]:
    print(x["name"], x["pushed_at"][:10])
```

## 3 · Escribir JSON

```python
import json
json.dump({"app": "marea"}, open("estado.json", "w"), ensure_ascii=False, indent=1)
```

- `ensure_ascii=False`: guarda las tildes legibles.
- `indent=1`: legible para humanos.

## 4 · Los códigos HTTP

| Código | Significa |
|---|---|
| 200 | bien |
| 404 | no existe |
| 403 | prohibido (o límite) |
| 500 | el servidor falló |

Se comprueban con `r.status` antes de leer.

## 5 · Las trampas

- No poner timeout (se queda colgado).
- Suponer que el campo existe (`.get("campo")` es más seguro).
- Guardar tokens en el código.
- Abusar de una API sin clave (límite).
- Leer la respuesta como texto y no parsearla.

## 6 · En esta casa (medido)

- `espejo.py`: 13 repos leídos por API en ~20 s, guardando código HTTP y fecha.
- El verificador de enlaces: 141 URLs con HEAD/GET y su código.
- Un 404 se trata como «parcial», no como «borrar lo que sabía».

## 7 · Ejercicio de hoy

```python
import json, urllib.request
with urllib.request.urlopen("https://api.github.com/repos/krishna3163/OmniShizuku") as r:
    d = json.load(r)
print(d["stargazers_count"], d["license"]["spdx_id"], d["pushed_at"][:10])
```
1. Lo que te salió: ______
2. Compáralo con la tabla de la parte 87: ¿coincide? ______
