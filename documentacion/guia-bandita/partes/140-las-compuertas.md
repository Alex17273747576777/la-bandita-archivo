# La Bandita 140 · Las compuertas: por qué un rojo no siempre es error

*Tercera herramienta del taller. Una compuerta detiene la línea si algo no pasa. Pero un rojo puede ser un fallo real, un límite del entorno o un falso positivo, y distinguirlos es el arte.*

---

## 1 · La idea, con Feynman

Una compuerta es la puerta de un avión: no despega si algo falla. Las hay de mil formas: «¿los enlaces responden?», «¿el sello coincide?», «¿las cifras cuadran?».
Y como la puerta, tiene tres estados: abierta (verde), cerrada (rojo) o «no se pudo comprobar» (sin medir).

## 2 · Los tres estados, que no se confunden

| Estado | Significa | Qué se hace |
|---|---|---|
| Verde | se comprobó y pasa | seguir |
| Rojo | se comprobó y falla | arreglar |
| Sin medir | no se pudo comprobar | declararlo, reintentar |

**La regla:** «no pude mirar» no es «no existe», ni «no compila» es «no funciona». Confundirlos es la media verdad más común.

## 3 · Compuertas de esta casa (ejemplos reales)

- G7 · enlaces: repos citados vivos (o citas fechadas).
- G5 · integridad: el sello coincide.
- G18 · citas de la ley: las rutas citadas existen.
- G19 · retiro: lo declarado retirado está retirado.
- G25 · cotejo: cada cifra de una pieza está en su medición.

Hoy, con el clon completo: **fallos: NINGUNO** (tras corregir G7 con citas fechadas).

## 4 · Las trampas

- Un rojo por un falso positivo (una URL con un backtick pegado) que se «arregla» debilitando la regla: se corrige el detector, no la compuerta.
- Un verde vacío: la compuerta que no mira nada.
- Un rojo ignorado («ya lo arreglaré»): se convierte en verde mentiroso.

## 5 · La regla de la casa

Una compuerta sin prueba se puede vaciar sin que nadie lo note. Cada compuerta entra con su prueba que muerde (se sabotea a propósito y debe ponerse roja).

## 6 · Ejercicio de hoy

Define una compuerta para algo que hagas a diario (por ejemplo, «no publico sin respaldo»):
1. Qué comprueba: ______
2. Cómo se ve el verde: ______
3. Cómo se ve el rojo: ______
4. Cómo se sabotea: ______
