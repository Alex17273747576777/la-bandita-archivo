# La Bandita 100 · Medir antes y después (sin engañarte)

*El antes/después es la base de toda mejora: rendimiento, batería, memoria, tamaño. Y es donde más se miente sin querer.*

---

## 1 · La idea, con Feynman

Medir antes y después es pesarse antes y después de la dieta: sirve si usas la misma báscula, a la misma hora y con la misma ropa. Si cambias de báscula, no sabes si fue la dieta.

## 2 · Las cuatro condiciones

1. **Misma máquina** (o se declara la distinta).
2. **Misma versión de lo demás** (extensión, sistema, red).
3. **Mismo escenario** (con 40.000 entradas, en frío, con la misma serie abierta).
4. **Varias repeticiones** (mínimo 3; mejor 5) y se da mediana y peor caso.

## 3 · El formato

```
Antes:   3,4 s · 2,1 s · 3,0 s  → mediana 3,0 s
Después: 1,9 s · 1,7 s · 2,0 s  → mediana 1,9 s
Mejora medida: 3,0 → 1,9  (×1,58)
Aparato: TECNO BG7 · Android 13 · misma app 2.8.9 → 2.9.0
```

Sin las últimas dos líneas, la mejora no es un dato: es una sensación con decimales.

## 4 · Las trampas

- Medir la primera ejecución como «antes».
- Cambiar dos cosas a la vez (¿cuál ayudó?).
- Elegir el mejor intento de cada lado.
- Medir en un teléfono caliente.
- Olvidar la versión.

## 5 · En esta casa (medido)

- Flutter en el contenedor: intentos de 150–550 s (parecía colgado) frente a 2,9 s cuando se dejó de competir por el candado: la medición encontró la causa.
- El build de ShinKu: 4 OOM medidos con 1.982 MB; con swap pasó a «GC overhead», no al éxito: el antes/después parcial se declara.
- Los enlaces: 82 URLs revisadas; al corregir el extractor, 41/41 de la 01 responden 200.

## 6 · El sabotaje (una prueba que muerde)

Si tu mejora es real, el código viejo debe fallar ante la prueba: se vuelve atrás a propósito, se comprueba que la prueba se pone roja, y se restaura. Si no falla, la prueba no prueba nada.

## 7 · Ejercicio de hoy

Mide algo que hagas hoy (abrir una app, compilar algo) tres veces antes y tres después de un cambio. Escribe mediana y peor caso de cada lado.
