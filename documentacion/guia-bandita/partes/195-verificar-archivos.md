# La Bandita 195 · Verificar tus archivos (el hash en la vida real)

*Una copia sin verificar no es una copia: es una suposición. El hash es la única forma barata de saber que dos archivos son iguales.*

---

## 1 · Lo mínimo

```bash
sha256sum archivo > archivo.sha256     # guardar la huella
sha256sum -c archivo.sha256            # comprobar después (años incluso)
```

Y para una carpeta entera:

```bash
find biblioteca -type f -exec sha256sum {} + > biblioteca.sha256
sha256sum -c biblioteca.sha256 --quiet  # solo enseña lo que falla
```

## 2 · Qué detecta y qué no

Detecta: archivo corrompido, descarga cortada, copia distinta, edición accidental.
No detecta: que el archivo sea bueno (solo que es el mismo), ni que alguien cambie el archivo Y el hash (por eso los sellos se encadenan, parte 148).

## 3 · Comparar dos copias

```bash
(cd original && sha256sum *) > /tmp_o.sha 2>/dev/null || true
diff o.sha copia.sha
```
Si no hay diferencias: idénticas. Si las hay: te dice cuáles.

## 4 · Las trampas

- Guardar el hash junto al archivo en el mismo disco (si se pierde el disco, se pierden los dos).
- Comparar a ojo (un carácter se escapa).
- Verificar solo al copiar y nunca después.
- Confundir md5 con sha256 (el primero es débil).

## 5 · En esta casa (medido)

- Un clon truncado (78 MB de 267) se detectó por tamaño; el hash lo habría detectado igual.
- Las copias entre repos llevan `MANIFIESTO.sha256` con el commit de origen.
- El manifiesto del kit: 8/8 OK tras el arreglo.

## 6 · Ejercicio de hoy

```bash
sha256sum ~/.bashrc > "$TMPDIR/bashrc.sha"
sha256sum -c "$TMPDIR/bashrc.sha"
```
1. ¿Salió OK? ______
2. Toca una letra en una copia y repite: ______
