# La Bandita 164 · La bitácora del taller: memoria entre sesiones

*Vigésima quinta herramienta. Lo que no está escrito se pierde entre sesiones. La bitácora es una línea por sesión: qué se hizo, qué falló y qué quedó a medias.*

---

## 1 · La forma

```
2026-12-15 · sesión 12 · se cerró la 08 (50.025) y la 09 (50.083); la 10 en 43.434
   falló: el patrón de ensamblado dejó fuera dos partes (corregido)
   queda: la 10 a 6.566 del mínimo; la 11 por empezar
```

## 2 · Por qué una línea por sesión

- Barato: 1 minuto.
- Recuperable: al volver, lees la última línea y sabes dónde estás.
- Honesto: el fallo queda escrito (el de hoy, el patrón mal, se anotó).

## 3 · Regla

- Se escribe al cerrar, no al recordar.
- Con fecha.
- Con el fallo, si lo hubo (no solo el éxito).

## 4 · Las trampas

- Bitácora que solo apunta éxitos (entonces miente).
- Sin fecha (no sirve para comparar).
- Al final del proyecto (ya no hay memoria).

## 5 · En esta casa (medido)

`espejos/cambios.jsonl`: una línea por cambio de estado, con hora, repo y campo. Y `PROGRAMA-2026-12-13.md`: el programa con sus fases y estados.

## 6 · Ejercicio de hoy

Escribe la bitácora de hoy (una entrada, con un fallo real si lo hubo):
```
______ · ______
  hice: ______
  falló: ______
  queda: ______
```
