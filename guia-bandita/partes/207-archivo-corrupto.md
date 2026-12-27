# La Bandita 207 · Cuando un archivo está corrupto (y qué hacer)

*Un respaldo que no abre, un ZIP roto, un CBZ con una página en gris. Casi siempre hay algo que salvar y un método para saberlo.*

## 1 · Primero: ¿está corrupto?
```bash
unzip -t archivo.zip > /dev/null && echo íntegro || echo roto
sha256sum archivo.zip        # comparar con el publicado
file archivo.zip            # ¿es lo que dice ser?
```

## 2 · Los grados de corrupción
- **Truncado** (se cortó a mitad): el ZIP suele abrir parte. `unzip -FF` o `zip -FF`.
- **Bytes cambiados**: puede fallar una entrada; el resto sigue.
- **Cabecera dañada**: casi perdido, salvo que tengas otra copia.

## 3 · Intentar reparar (ZIP/CBZ)
```bash
zip -FF roto.zip --out reparado.zip
unzip -l reparado.zip | head
```
Se pierden las entradas dañadas; se conservan las sanas.

## 4 · Si es una imagen
- Reabrir con otra app (a veces es el lector).
- `ffmpeg -i rota.jpg fija.jpg` puede recomponer.
- Si el hash no coincide con el original: está cambiada.

## 5 · Lo importante: ¿tienes otra copia?
El mejor arreglo no es la herramienta: es el respaldo 3-2-1 (parte 201). Un archivo corrupto con respaldo es un fichero que restaurar; sin respaldo, una pérdida.

## 6 · En esta casa (medido)
- Un tarball truncado por timeout (78 MB de 267): se detectó por tamaño contra la API y se volvió a bajar.
- Un JSONL a medio escribir: las líneas inválidas se descartan y el resto sigue (en la sonda).
- El zip del archivo: 19.289 entradas verificadas con unzip -t.

## 7 · Ejercicio de hoy
1. Archivo a comprobar: ______
2. `unzip -t` / `sha256sum`: ______
3. ¿Tienes copia? ______
