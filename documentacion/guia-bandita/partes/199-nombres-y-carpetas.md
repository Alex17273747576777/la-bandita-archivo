# La Bandita 199 · Nombres y carpetas: una convención que sobrevive

*La biblioteca más grande se pierde con nombres malos. Una convención sencilla y consistente vale más que cualquier app.*

---

## 1 · La idea, con Feynman

Los nombres son etiquetas de estantería: si hoy pones «One Piece», mañana «onepiece_final» y pasado «OP (2)», nadie encuentra nada.
Una convención: qué, quién, cuándo — y siempre igual.

## 2 · La convención de la casa

```
Serie - Tomo 01 [Autor] (Estado).cbz
Serie - Tomo 01 [Autor] (Estado).jpg      # portada del tomo
Galeria/
  2026-12-15 - Tema - Autor/
```

- Mayúscula inicial de cada palabra clave.
- Tomo con dos dígitos (01, 02… 10).
- Sin acentos en el nombre de fichero (que no dé problemas en cualquier sistema).
- Fecha ISO al principio (ordena sola: 2026-12-15 antes que 2026-12-16).
- Un espacio alrededor de los guiones, consistente.
- Sin caracteres prohibidos: `/ \ : * ? " < > |`.

## 3 · Las trampas

- Misma serie con dos nombres distintos: se duplica.
- «final», «final2», «FINAL_final»: no hay convención.
- Caracteres raros que rompen scripts.
- Carpetas por persona y por tema mezcladas.

## 4 · Renombrar sin perder

1. Copia de seguridad primero.
2. Script de renombrado con vista previa (`--simular`).
3. Nunca renombrar con la app abierta.
4. Verifica: cuenta ficheros antes y después.

## 5 · En esta casa (medido)

- Los ficheros del taller llevan fecha o número en el nombre (`lote-2026-12-12`, `informe-2026-12-13.json`): se ordenan solos y se citan sin ambigüedad.
- Las publicaciones: `NN-tema.md` con NN de dos dígitos.

## 6 · Ejercicio de hoy

Renombra (en una carpeta de prueba) tres ficheros con la convención de la casa:
1. Antes: ______ → Después: ______
2. Antes: ______ → Después: ______
3. Antes: ______ → Después: ______
