# La Bandita 52 · Qué es una base de datos y por qué importa

*Tu biblioteca de mangas, tus marcas, tus ajustes… todo vive en una base de datos. Entenderla explica por qué a veces una app «se cierra» o «pierde» cosas.*

---

## 1 · La idea, con Feynman

Una base de datos es un archivo ordenado con reglas: como una biblioteca con fichas, donde cada libro tiene su tarjeta con autor, título y estante, y nadie mueve un libro sin actualizar la tarjeta.
La regla es lo que la hace fiable: si dos personas apuntan a la vez, la biblioteca decide quién escribe primero.

---

## 2 · Las palabras en claro

- **Tabla**: una hoja del archivo (mangas, capítulos, categorías).
- **Fila/registro**: un manga concreto.
- **Columna/campo**: título, autor, estado, fecha.
- **Consulta**: «dame todos los mangas leídos este año».
- **Transacción**: o se hacen los cambios todos, o ninguno (evita medias bases).
- **Índice**: el buscador rápido del archivo (como el índice de un libro).
- **Migración**: el cambio de la estructura cuando la app se actualiza.

## 3 · Por qué importa en tu teléfono

- Tu biblioteca es una base (SQLite, normalmente).
- Los respaldos son copias de esa base en otros formatos.
- Cuando actualizas, la app puede **migrar** la base: si falla a medias, se cierran cosas.
- Los duplicados son filas repetidas en la base.
- Un índice que falta hace las listas grandes lentas.

## 4 · Las trampas

- **Apagar el teléfono a mitad de una migración** → base a medias.
- **Borrar los datos de la app** → se borra la base entera (no «solo caché»).
- **Respaldos viejos de una versión que no entiende la nueva** → restaurar un backup de hace un año puede fallar.
- **Editar la base a mano con otra app** → corrupción.
- **Tener la app abierta dos veces** escribiendo → conflictos.

## 5 · Lo que una base buena garantiza

1. **Atomicidad**: o todo o nada.
2. **Consistencia**: las reglas se cumplen.
3. **Aislamiento**: dos escrituras no se pisan.
4. **Durabilidad**: lo confirmado no se pierde.

Es el famoso ACID. Suena grande; significa: *no deja la biblioteca a medias*.

## 6 · En esta casa (medido)

- el registro de la-bandita son 6.864 fichas JSON validadas contra un esquema: la base de datos explicada en su `docs/CODIGO.md`.
- AniZen y ShinKu usan SQLDelight (`.sq`/`.sqm`): las tablas reales (`mangas.sq`, `chapters.sq`) se citan del árbol, nunca de un fork.
- el respaldo OOM que documenta la casa: cargar el respaldo entero en memoria antes de escribirlo en la base es lo que mata a la app en teléfonos pequeños.

## 7 · Ejercicio de hoy

Abre las notas de tu app de lectura mentalmente y responde:
1. Qué datos son tuyos: ______
2. Dónde viven: ______
3. Cómo los exportas: ______

Si no sabes la 3, haz un respaldo hoy: es la respuesta práctica.
