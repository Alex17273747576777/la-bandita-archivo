# La Bandita 69 · Cómo se inventaría un repositorio (para auditarlo)

*Auditar empieza por saber qué hay. Un inventario honesto es una lista de todo lo que existe, con su tamaño y su tipo, sin adornos. Es el paso que casi nadie hace bien.*

---

## 1 · La idea, con Feynman

Inventariar es como abrir la maleta al llegar al hotel y ver qué traes: cuántas camisas, cuántos libros, si falta el cepillo.
Sin inventario, «traje todo lo que quise» es una sensación; con inventario, es una lista.

---

## 2 · Qué se cuenta

1. **Ficheros por tipo**: `.kt`, `.md`, `.xml`, `.apk`, `.png`… (el código es una minoría, casi siempre).
2. **Ficheros por carpeta**: qué módulos hay y cuánto pesa cada uno.
3. **Tamaño total** y **cuántos ficheros**.
4. **Binarios** (APK, imágenes, jars): suelen ser lo que más pesa.
5. **Datos generados** (caché, build): no son código.
6. **Licencia, README, changelog**: lo que hace al repo presentable.

## 3 · El comando, en el terminal

```bash
find . -type f | wc -l                                   # cuántos
find . -type f | sed 's/.*\.//' | sort | uniq -c | sort -rn | head   # por tipo
du -sh . && du -sh */ 2>/dev/null | sort -rh | head       # tamaño por carpeta
find . -name '*.apk' -o -name '*.jar' -o -name '*.so'     # binarios
```

Con esos cuatro ya tienes el inventario.

## 4 · Cómo se lee un inventario

- Si el `.kt` es mucho mayor que el `.md` → proyecto de código.
- Si el `.md` domina → documentación o archivo.
- Si el `.png`/`.apk` pesa más que el código → producto o catálogo.
- Si hay `.gradle` o `build/` enorme → caché que no debería estar en el repo.

Cada uno de esos casos pide una auditoría distinta: no es lo mismo un lector de manga que una casa de reglas.

## 5 · Las trampas

- **Contar líneas como tamaño**: 100 líneas cortas no son 100 líneas largas.
- **Contar el `.git`**: no es código.
- **Contar builds**: infla todo.
- **No contar binarios**: te crees un repo ligero y es un 90% de imágenes.
- **Inventariar una copia truncada** y creer que es el repo entero (pasó: un tarball cortado por timeout, 78 MB de 267).

## 6 · En esta casa (medido)

- la-bandita-archivo: 18.714 ficheros, 267 MB → registry y ARCHIVO-HISTORICO son datos; tools es el código.
- antigem: 1.428 ficheros, 36 MB → 759 kt + 292 go + 123 md.
- ShinKu: 2.245 ficheros, 71 MB → 1.541 kt.
- Un clon incompleto se detectó comparando el número de ficheros con la API.

## 7 · Ejercicio de hoy

Inventaría una carpeta tuya con los cuatro comandos y responde:
1. Ficheros: ______
2. Tipo dominante: ______
3. Tamaño: ______
4. Qué borrarías: ______
