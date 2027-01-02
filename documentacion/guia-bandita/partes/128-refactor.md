# La Bandita 128 · Refactor sin miedo: cambiar por dentro sin cambiar por fuera

*Refactorizar es ordenar la casa sin cambiar quién vive en ella: el comportamiento es el mismo, el código queda mejor. Sin miedo, con red.*

---

## 1 · La idea, con Feynman

Refactor es como reorganizar la cocina: los mismos ingredientes, el mismo plato, pero ahora encuentras la sal sin abrir cinco cajones.
La prueba de que es refactor y no cambio: **el plato sabe igual** (las pruebas pasan).

## 2 · La red de seguridad

1. Pruebas del comportamiento actual (las que ya hay o las que escribas).
2. Un cambio pequeño cada vez.
3. Ejecutar las pruebas tras cada cambio.
4. Commit por paso (se puede deshacer).

Sin pruebas, no es refactor: es reescritura a ciegas.

## 3 · Los refactors más seguros

- Renombrar (una variable, una función): el IDE o un sed con pruebas.
- Extraer función (un bloque con nombre).
- Eliminar duplicado (dos bloques iguales → una función).
- Mover a su módulo (una función a su sitio).
- Simplificar condición (`if a and not b` → nombre propio).

## 4 · Las trampas

- Refactor + funcionalidad nueva en el mismo commit.
- Cambiar varias cosas a la vez.
- Refactorizar lo que no se entiende (primero se entiende).
- Optimizar sin medir (el refactor no siempre es más rápido).

## 5 · En esta casa (medido)

- El validador: se cambió la comprobación de C8 (por línea en vez de ventana) y de C11 (encabezado) con sus pruebas en verde: refactor con red.
- La herramienta de conteo se creó para acabar el desfase 31/33: refactor de documentación con medida.

## 6 · Ejercicio de hoy

Elige una función larga y haz UN cambio: extrae un bloque con nombre. Ejecuta pruebas. Si no hay pruebas, primero escribe una que capture el comportamiento actual.
