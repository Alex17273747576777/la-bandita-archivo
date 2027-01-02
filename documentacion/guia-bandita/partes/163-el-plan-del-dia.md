# La Bandita 163 · El plan del día: lo de hoy, no lo de anteayer

*Vigésima cuarta herramienta. Un plan que no tiene fecha es una lista de deseos. El plan del día dice qué toca hoy, qué quedó y qué se movió desde ayer.*

---

## 1 · Qué contiene

- Lo pendiente de ayer (con estado).
- Lo de hoy (priorizado).
- Lo cambiado desde la última pasada (el espejo lo detecta: commits, issues, releases).
- Lo bloqueado, con su razón.

## 2 · Por qué no vale el plan de anteayer

- Un repo puede haberse movido (issues cerrados, releases nuevas).
- Un pendiente puede estar ya resuelto (o empeorado).
- El plan viejo repite trabajo hecho y omite lo nuevo.

## 3 · Cómo se regenera

1. Lee el estado vivo (API, con fecha).
2. Compara con el plan anterior.
3. Marca: hecho / sigue / nuevo / bloqueado.
4. Ordena por impacto.

## 4 · Las trampas

- Plan sin fecha.
- Marcar «hecho» sin salida de herramienta.
- Copiar el de ayer.

## 5 · En esta casa (medido)

- El plan de hoy: `plan.py` no resucita issues cerrados (autoprueba 13 comprobaciones).
- Holt, AniZen tenía 36 abiertos y ShinKu 6, contado por API, no de memoria.

## 6 · Ejercicio de hoy

```
Plan de hoy (fecha: ______)
[ ] ______ (estado: ______)
[ ] ______ (estado: ______)
Bloqueado: ______ (razón: ______)
```
