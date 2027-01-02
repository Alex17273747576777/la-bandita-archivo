# La Bandita 42 · Cómo se documenta un arreglo

*Un arreglo sin documentación se olvida y reaparece. Documentar no es burocracia: es lo que impide que el mismo bug vuelva dos veces.*

---

## 1 · La idea, con Feynman

Un arreglo es una vacuna: si no dejas la ficha (qué era, por qué, cómo se probó), nadie sabrá por qué esa línea existe y alguien la borrará «por limpieza»… y el bug vuelve.
La ficha del arreglo tiene cuatro preguntas: **qué estaba mal, por qué, qué se cambió, cómo se comprueba**.

---

## 2 · El registro mínimo (en el commit y en el issue)

Commit:
```
fix(duplicados): comparar por identificador, no por subcadena

Causa: el LIKE '%…%' ofrecía Naruto: Boruto como duplicado de Naruto.
Cambio: se compara (título normalizado, autor) con umbral medido.
Prueba: v2/shinku-dup, 11 pruebas, sabotaje que vuelve al LIKE pone 3 en rojo.
```

Issue (comentario de cierre):
- versión que lo trae;
- cómo comprobar;
- qué no se pudo probar.

## 3 · Qué se documenta y qué no

Sí:
- la **causa** (no el síntoma);
- el **antes y el después** medidos;
- las **pruebas** que muerden;
- los **efectos colaterales** (lo que se tocó de paso);
- lo que **no** se arregló.

No:
- el diario de cada intento;
- el ruido de los errores de compilación que ya pasaron;
- «arreglado» sin más.

## 4 · Las trampas

- **Documentar solo el «qué»**: dentro de tres meses, el «por qué» es lo que hace volver.
- **No enlazar el issue**: el arreglo queda huérfano.
- **No decir la versión**: el usuario no sabe si su app lo tiene.
- **Arreglo que arregla el síntoma**: «he quitado el mensaje de error». La causa sigue.
- **Cambiar varias cosas a la vez**: si algo falla, no sabes qué fue.

## 5 · En esta casa (medido)

- la nota de regla del CORAZON: cada regla lleva la vez que se rompió y cómo se detecta hoy. Es documentación de arreglos, no de intenciones.
- el 12-dic se documentó un arreglo de la-bandita-archivo con acta, notas en CORAZON, índice y resello (`lote-2026-12-12`), y se empujó con verificación de lectura (9/9).
- En el taller, el arreglo del candado del sincronizador se documentó y se probó (segundo proceso: bloqueado).

## 6 · Plantilla de comentario de cierre

```
Arreglado en <sha> (versión X.Y.Z).
Causa: ...
Cambio: ...
Prueba: <comando y salida>
No verificado: ...
Si sigues con el problema: comenta con la versión nueva y el log.
```

## 7 · Ejercicio de hoy

Toma un cambio tuyo reciente (de cualquier cosa):
1. Qué estaba mal: ______
2. Por qué: ______
3. Cómo lo comprobé: ______

Si alguna queda en blanco, ese cambio no está documentado todavía.
