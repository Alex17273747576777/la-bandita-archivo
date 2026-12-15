# La Bandita 154 · El índice maestro: que una carpeta se pueda navegar

*Decimoquinta herramienta. Cuando hay decenas de informes, el índice deja de ser un lujo: sin él, el trabajo existe y no se encuentra.*

---

## 1 · Qué es

Un solo documento que dice, por cada informe: qué repo, qué tamaño, qué estado de auditoría y dónde está. Como el índice de un libro: no es el libro, pero sin él el libro es un montón de páginas.

## 2 · Cómo se mantiene

- Se actualiza al cerrar cada repo (no al final).
- Cada fila: repo · tamaño · estado · enlace al informe.
- Los hallazgos numerados a continuación, con su estado.
- Las limitaciones de la sesión, al final.

## 3 · Por qué vale

Hoy: 14 repos de la cuenta + antigem + ShinKu oficial, y una decena de publicaciones. Sin índice, encontrar «el informe de kisara» es abrir 20 ficheros. Con él, una línea.

## 4 · La trampa

Un índice que miente (dice «auditado» cuando fue inventariado) es peor que no tenerlo: se confía y se pasa por alto. Cada fila debe distinguir **inventariado** de **auditado a fondo**.

## 5 · En esta casa (medido)

`_informes/00-INDICE.md`: tabla por repo con estado real (estructural/profunda) y los 7 hallazgos consolidados.

## 6 · Ejercicio de hoy

Haz el índice de tus notas:
```
- notas de X · 12-dic · hecho / pendiente
- ...
```
