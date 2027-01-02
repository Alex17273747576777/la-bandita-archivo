# La Bandita 145 · Cuando el entorno miente (falsos positivos medidos)

*Séptima herramienta. Un rojo que no es rojo, un verde que no es verde: los peores errores son los del que mide.*

---

## 1 · La idea, con Feynman

Es el reloj que se atrasa: si no lo compruebas, crees que llegas tarde cuando vas bien. Un detector roto hace lo mismo: te hace corregir lo que no estaba mal… o creer bueno lo que no lo está.

## 2 · Los casos medidos de esta casa

| Falso positivo / negativo | Cómo se descubrió | Arreglo |
|---|---|---|
| «34 enlaces muertos» en la 01 | era el backtick pegado a la URL | limpiar la extracción → 41/41 vivos |
| `aapt2` «no responde» | no tiene `--version` | usar `aapt2 version` |
| «Git 4 % del registro» (G2) | la compuerta contaba mal | arreglar la compuerta |
| Flutter «se cuelga» | era contención de candado | medir sin otros procesos: 2,9 s |
| «0 kt en main» en AniZen | `find` mal escrito | 1.220 medidos |
| `NOASSERTION` = «sin licencia» | GitHub no la reconoce | leer el archivo |
| C9 «la mejor ayuda posible» | español normal, no marketing | afinar el patrón |

## 3 · La regla

Antes de «arreglar» algo por un rojo, se pregunta: **¿está bien medido?** Un rojo se reproduce dos veces y se mide con otra vía antes de tocar el objeto.

## 4 · Las trampas

- «Arreglar» debilitando la regla para que pase (lo peor).
- Confiar en un solo detector.
- Cambiar el objeto cuando el error era del instrumento.

## 5 · En esta casa (medido)

- Los casos de la tabla se corrigieron en el mismo turno y se declararon.
- La regla escrita: medir la causa, no el mensaje.

## 6 · Ejercicio de hoy

Recuerda un «no funciona» que luego era otra cosa (cable, red, dedo en el sitio equivocado):
1. Lo que parecía: ______
2. Lo que era: ______
3. Cómo lo descubriste: ______
