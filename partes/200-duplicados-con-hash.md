# La Bandita 200 · Duplicados en la biblioteca: encontrarlos con hash

*Mismo manga dos veces, misma foto con otro nombre. El hash lo resuelve sin abrir cada archivo a ojo.*

---

## 1 · Por qué por hash

El nombre miente (copia, (1), final) y el tamaño engaña (dos ficheros distintos pueden pesar igual). El hash dice si son el mismo contenido, byte a byte.

## 2 · El comando

```bash
find "$HOME/Descargas" -type f -exec sha256sum {} + | sort | awk '{print $1, $2}' | uniq -w 64 -D
```

- `sha256sum` calcula la huella de cada fichero.
- `sort` agrupa.
- `uniq -w 64 -D` muestra los grupos repetidos por los 64 primeros caracteres (el hash).

Para una vista bonita por grupos:

```bash
find . -type f -exec sha256sum {} + | sort | awk '{c[$1]++; f[$1]=f[$1]" "$2} END {for (h in c) if (c[h]>1) print c[h]" copias:"f[h]}'
```

## 3 · Antes de borrar

1. Revisa el grupo: ¿es de verdad la misma obra?
2. Conserva la mejor versión (mayor calidad, original).
3. Si son iguales exactas: puedes borrar las copias.
4. Si difieren en tamaño: no es duplicado exacto (mismo nombre, distinto contenido).
5. Mueve a una carpeta `revisar/` antes de borrar: una semana después se decide.

## 4 · Lo que el hash NO detecta

- La misma obra en distinta calidad (JPG 90 vs 70): distinto hash, son «parecidas».
- El mismo capítulo en CBZ vs carpeta: distinto.
- Texto con un carácter cambiado: distinto (para bien).

Para esos, se comparan por nombre y tamaño, o con herramientas de imagen similar.

## 5 · En esta casa (medido)

- Los 46 KB de muestras con el mismo párrafo repetido: el tamaño no lo delataba; la medición de repetición sí.
- Extensiones firmadas: mismo nombre de paquete, distinta firma → no son la misma app (issue real).
- Un clon truncado: mismo nombre, distinto contenido → detectado comparando con la API.

## 6 · Ejercicio de hoy

Ejecuta el comando en una carpeta:
1. Grupos duplicados: ______
2. Espacio recuperable: ______ MB
3. Qué harás con ellos: ______
