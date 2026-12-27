# La Bandita 39 · Cómo se cierra un issue con evidencia

*Un issue no se cierra porque se cansó de él: se cierra cuando hay una prueba de que el problema terminó (o una razón declarada de que no se arreglará).*

---

## 1 · La idea, con Feynman

Un issue es una deuda: «esto está roto». Cerrarla sin prueba es como decir «ya pagué» sin recibo: nadie te cree, y si no pagaste, vuelve a aparecer.
La evidencia es el recibo: un commit, un release, una salida de herramienta, una captura.

---

## 2 · Las formas válidas de cerrar

1. **Arreglado con commit**: se enlaza el commit que lo cierra y se dice qué versión lo trae.
2. **Arreglado por release**: se enlaza la release y se pide al autor que pruebe.
3. **Duplicado**: se enlaza el issue principal, y se cierra el otro.
4. **No se arreglará** (won't fix): con el motivo («no es del alcance de la app»).
5. **No válido** (invalid): con el motivo («no sigue la guía de issues»).
6. **Sin respuesta**: tras el plazo declarado por el repo (a veces 7 días), con aviso previo.

## 3 · Cómo se cierra BIEN un issue de bug

```
Arreglado en <commit sha> (versión X.Y.Z).
Qué cambia: …
Cómo comprobarlo: pasos …
Si sigue pasando: comenta aquí con la versión nueva y el log.
```

- Se nombra **el commit**, no «ya está».
- Se dice **la versión** que lo trae (el usuario puede tener una vieja).
- Se dice **cómo comprobar**.
- Se deja abierto al usuario un tiempo si es de otra persona: se cierra cuando responde o vence.

## 4 · La trampa del «cerrado sin arreglo»

Un issue cerrado no significa arreglado. Antes de celebrar:
- busca el commit que lo cierra;
- lee ese commit: ¿toca el código?
- si no existe, está cerrado pero no arreglado.

Eso pasó de verdad en esta casa: un issue se cerró como arreglado y el arreglo real llegó después en otro commit. El cierre no era prueba; el commit sí.

## 5 · Cuando cierras un issue de otra persona

- Primero pide que confirme si puede.
- Si su versión no tiene el arreglo, indícale dónde actualizar.
- Si dice que sigue, **reabre** o abre uno nuevo con el log nuevo (según las reglas del repo).

## 6 · En esta casa (medido)

- los registros de la casa usan `NOCOMPILA`, `SIN DEPENDENCIAS` y «no cazado» como estados distintos: cerrar un issue por «no cazado» cuando era «sin dependencias» es una media verdad.
- la unidad de cierre de la-bandita-archivo se terminó con acta, sello y push: no se cerró nada sin su prueba, y el push se leyó de vuelta (9/9).

## 7 · Plantilla rápida

```
Causa: ...
Arreglo: <commit / release>
Verificación: <comando o pasos con salida>
Pendiente: <lo que no se pudo probar>
```

## 8 · Ejercicio de hoy

Elige un issue tuyo (abierto o cerrado):
- ¿Tiene commit enlazado? ______
- ¿Dice la versión? ______
- ¿Se puede comprobar? ______

Si falta algo, ese issue está «cerrado a medias»: complétalo.
