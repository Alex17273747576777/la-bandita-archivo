# La Bandita 109 · Redondeos y unidades: el centavo que no cuadra

*Las cuentas que «no cuadran» casi siempre son redondeos o unidades mezcladas. Esta parte enseña a sumar sin perder centavos.*

---

## 1 · La idea, con Feynman

Redondear es recortar: como doblar un mapa por el borde, queda más chico pero se perdió una franja. Si doblas muchas veces, la pérdida suma.

## 2 · Los dos errores clásicos

1. **Redondear antes de sumar**: 1,4 + 1,4 + 1,4 → redondeado cada uno: 1+1+1 = 3; sin redondear: 4,2 → 4. Diferencia: 1.
2. **Mezclar unidades**: 1 GB (1.000 MB) no es 1 GiB (1.024 MiB). Un APK de «50 MB» puede ser 50.000.000 B o 52.428.800 B.

## 3 · La regla

- Suma con todos los decimales; redondea al final.
- Escribe la unidad siempre (`MB`, `MiB`, `segundos`, `%`).
- Si presentas un porcentaje, di de qué total.

## 4 · En esta casa (medido)

- El APK mínimo: 874.416 B = 0,874 MB decimales o 0,834 MiB: el mismo archivo, dos números.
- RAM: «3,8 GB» (decimal) o «3.611 MiB» según la unidad; por eso se cita la salida de `free -m` (1.982 MB disponibles).
- Tiempo: `real 2,939s` de `time` frente a «unos 3 segundos»: el decimal es la medida.

## 5 · Ejercicio de hoy

1. Suma 0,1 + 0,2 en tu calculadora: ______
2. ¿Es exactamente 0,3? ______
3. Explica en una frase por qué: ______
(Es el ejemplo más famoso del redondeo en los ordenadores.)
