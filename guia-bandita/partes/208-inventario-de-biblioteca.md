# La Bandita 208 · Inventario de tu biblioteca (con hash y fecha)

*Lo que no está inventariado no se sabe si está. Un inventario simple te dice qué tienes, cuánto pesa y si algo cambió.*

## 1 · Generarlo
```bash
cd "$HOME/biblioteca"
find . -type f -exec sha256sum {} + | sort > "$HOME/inventario-$(date -u +%F).txt"
wc -l "$HOME/inventario-"*.txt | tail -1
du -sh .
```

## 2 · Qué te dice
- Cuántos ficheros y su huella: si un día cambia uno, se nota.
- Cuánto pesa: espacio real.
- Qué falta: comparado con el inventario anterior (`comm -23 viejo nuevo`).

## 3 · Comparar dos inventarios
```bash
comm -23 inventario-viejo.txt inventario-nuevo.txt   # borrados o cambiados
comm -13 inventario-viejo.txt inventario-nuevo.txt   # nuevos
```

## 4 · En esta casa (medido)
- La armería: MANIFIESTO.sha256 por carpeta de copias (8/8 OK tras sincronizar).
- El sello de la-bandita: 14.538 archivos encadenados al lote anterior.
- El espejo: estado por repo con fecha de lectura.

## 5 · Las trampas
- Inventariar con el teléfono escribiendo (cambia a mitad).
- Guardar el inventario dentro de la carpeta inventariada (se incluye a sí mismo).
- No fecharlo.
- Borrar sin comparar.

## 6 · Ejercicio de hoy
1. Genera tu inventario: ______ ficheros
2. Tamaño total: ______
3. Algo que borrarías con la lista delante: ______
