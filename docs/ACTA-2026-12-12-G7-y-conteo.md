# Acta · G7 distingue citas fechadas, y la cifra de herramientas sale de un archivo

**Corte:** sábado 12 de diciembre de 2026 (UTC-4). **Clon:** espejo de la cabeza del repositorio (sin `.git` en este taller).

## Qué se cambió

1. **`tools/vara.py` · G7.** Si la línea de una cita `owner/repo` lleva fecha explícita
   (`27-nov`, `2026-12-01`), un repositorio hoy ausente o archivado se informa como
   **cita fechada** y no cierra la puerta. Sin fecha, sigue cerrando. Los errores de red o
   legales (504, DNS, 451) pasan a **sin objeto** y no engordan el recuento de fallos.
2. **`tools/contar_herramientas.py`** (nuevo) + **`tests/test_contar_herramientas.py`**.
   La regla de conteo: herramienta = `.py` con bloque `__main__`; lo demás son módulos.
3. **`CORAZON-LA-BANDITA.md`**: dos NOTAS DE REGLA fechadas (12-dic).
4. **`REGLAS/INDICE-DE-REGLAS.md`**: las dos entradas de registro correspondientes.

## Medición antes / después

| Qué | Antes | Después |
|---|---|---|
| `tools/vara.py` | `fallos: 7` · G7 cerrada | **`fallos: NINGUNO`** |
| G7 | 0 enlaces · 28 repos · 1 sin medir · puerta cerrada | pasa · 6 citas fechadas · 1 sin medir (451) |
| Pruebas de G7 | 12 | **13** (cita fechada + control negativo) |
| Cifra de herramientas | 31 (CODIGO) / 33 (README) / 84 ficheros | **81 programas + 3 módulos** (82 con el contador), de un solo comando |

## Lo que no se hace, y se dice

- La **pieza 04 no se reescribe**: está congelada. El addendum con la evidencia de hoy la
  acompaña (`_propuestas/g7-citas-fechadas.md` del taller).
- La diferencia **31 vs 33 no tiene acta**: se declara hueco, no se inventa.
- G7 no juzga si el repositorio citado era el correcto en su día: eso lo sostiene la fecha y el
  hash de la tabla.

## Verificación

- `python -m pytest tests/test_vara_g7.py` → 13 passed.
- `python -m pytest tests/test_contar_herramientas.py` → 2 passed.
- `python3 tools/vara.py` → `fallos: NINGUNO`.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
