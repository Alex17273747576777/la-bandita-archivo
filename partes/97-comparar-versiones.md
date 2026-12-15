# La Bandita 97 · Comparar dos versiones de una app (sin perderte)

*Actualizaste y algo cambió. ¿Mejoró, empeoró o solo cambió? Esto enseña a comparar versiones con evidencia.*

---

## 1 · La idea, con Feynman

Comparar dos versiones es como comparar dos fotos de la misma calle en días distintos: para saber qué cambió, se miran las dos con la misma luz, no una de día y otra de noche.

## 2 · Qué se compara

| Aspecto | Cómo |
|---|---|
| Versión y fecha | `versionName`/`versionCode`, changelog |
| Tamaño del APK | bytes, antes y después |
| Funciones | lo que hacía y ya no, lo que no hacía y ya hace |
| Fallos | el que te tocó a ti: ¿sigue? |
| Memoria | `dumpsys meminfo` en ambas |
| Estabilidad | ¿se cierra igual? |

## 3 · El método

1. Guarda el APK anterior (si no, no hay con qué comparar).
2. Lee el changelog: lo que el autor declara.
3. Prueba tu caso concreto en ambas versiones.
4. Mide: tamaño, memoria, tiempo de arranque.
5. Anota: «antes hacía X, ahora hace Y».

## 4 · Las trampas

- Comparar de memoria («antes iba más rápido»): sin el APK viejo no hay comparación.
- Una sola versión de prueba no es tendencia: mira releases intermedias.
- El changelog puede omitir cosas (no es mentira, es un resumen).
- Atribuir un fallo a la app cuando es la extensión o la red.

## 5 · En esta casa (medido)

- ShinKu 2.8.8 → 2.8.9: la memoria del proyecto declara OK de compile/tests en `2.8.9` (su propia afirmación, fechada en su documento).
- El issue #70 de ShinKu: en `main` no corre ningún test y hay 16 violaciones de formato: un dato de versión concreta, no una impresión.
- La comparación se cita con el commit cuando se puede.

## 6 · La ficha de comparación

```
App:        ...      Vieja: ... (fecha)   Nueva: ... (fecha)
Tu caso:    ...
Antes:      ...      Ahora: ...
Tamaño:     ... → ...   Memoria: ... → ...
Veredicto:  mejoró / igual / empeoró / no comprobado
```

## 7 · Ejercicio de hoy

Compara la versión que tienes con la última (sin instalar nada aún): lee el changelog y anota tres cosas que cambian y una que no sepas si cambió.
