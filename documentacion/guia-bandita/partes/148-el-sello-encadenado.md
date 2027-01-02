# La Bandita 148 · El sello encadenado: por qué un archivo no se puede cambiar sin que se note

*Novena herramienta. Un sello es la huella del archivo entero; encadenado, es la huella que lleva dentro la del anterior. Así un cambio en el pasado se detecta en el presente.*

---

## 1 · La idea, con Feynman

Imagina un cuaderno donde cada página lleva pegado un sello con el resumen de la página anterior. Si alguien arranca una página del medio, los sellos dejan de encajar: se nota sin leer todo.
Eso es el encadenado: `huella_actual = f(contenido, huella_anterior)`.

## 2 · Cómo lo hace la casa

1. Recorre el árbol y calcula SHA-256 de cada archivo.
2. Escribe un manifiesto (`lote-AAAA-MM-DD.json` + `.tsv`).
3. El manifiesto incluye la huella del lote anterior.
4. Una compuerta compara el árbol con el manifiesto: si falta o sobra un byte, no cuadra.

## 3 · El ejemplo real

`lote-2026-12-12`: 14.538 archivos, huella `4c120685c9e6…`, anterior `aa13b6a2f624…`. Se verificó al empujar (9/9 ficheros por raw+sha256) y la compuerta G5 lo confirmó después.

## 4 · Qué NO prueba el sello

- No prueba que el contenido sea *bueno*: prueba que es *el mismo* que se selló.
- No sustituye a las pruebas: un archivo malo, bien sellado, sigue malo.
- No es una firma de autor (para eso, Sigstore en CI).

## 5 · Las trampas

- Sellar sin acta (prohibido).
- Editar después de sellar y no resellar (el sello se rompe).
- Sellar un árbol incompleto y llamarlo «roto» (la casa distingue «incompleto» de «roto»).

## 6 · Ejercicio de hoy

En tu carpeta:
```bash
find . -type f | sort | xargs sha256sum | sha256sum
```
1. Huella de hoy: ______
2. Toca un archivo y repite: ______
¿Cambió? Eso es un sello, en pequeño.
