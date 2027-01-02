# La Bandita 139 · El vigía: buscar el commit que cierra, no el síntoma

*Segunda herramienta del taller. Un issue cerrado no es un issue arreglado; el vigía busca la prueba: el commit que lo cierra.*

---

## 1 · La idea, con Feynman

El vigía es como un detective que no se fía del cartel «resuelto» pegado en la puerta: busca quién lo arregló, cuándo y dónde. Un issue puede cerrarse por inactividad, por duplicado o por error; el commit es la prueba.

## 2 · Cómo trabaja

1. Lee los issues abiertos del repo por API.
2. Busca en el árbol de hoy si el problema sigue.
3. Clasifica: «probablemente arreglado» (si hay commit que lo cierra), «revisar» (si no hay prueba), «sin símbolos» (si no se puede buscar).
4. Nunca dice «arreglado» por suposición.

## 3 · El resultado real de una pasada

25 issues contrastados → 9 «probablemente arreglado», 15 «revisar», 1 «sin símbolos». 15 comprobaciones, 0 fallos. El vigía ya no da medias verdades.

## 4 · Por qué importa

- Un issue abierto sin ser cierto hace perder tiempo al mantenedor.
- Un issue cerrado sin arreglo engaña al usuario.
- El vigía deja los dos casos con evidencia.

## 5 · Lo que no hace

- No arregla: informa.
- No adivina: marca «revisar» cuando no hay prueba.
- No resucita cerrados: el plan no lo permite.

## 6 · En esta casa (medido)

- El vigía usa `vigia_issues.py` con autoprueba (16 comprobaciones).
- La regla: se cree al commit, no al estado del issue.
- Un dato de hoy: ShinKu tiene 6 abiertos, AniZen 36 (22 propios), medido por API.

## 7 · Ejercicio de hoy

Elige un issue de un repo que uses: ¿está cerrado? ¿hay commit que lo cierre? Si no lo hay, escribe «cerrado sin prueba» y por qué crees que se cerró.
