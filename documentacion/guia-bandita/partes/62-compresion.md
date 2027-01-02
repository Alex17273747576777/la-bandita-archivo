# La Bandita 62 · Compresión: por qué un APK pesa menos

*«El ZIP comprime»: has leído eso en la casa. Esta parte lo explica y aclara una confusión habitual: comprimir no es rellenar.*

---

## 1 · La idea, con Feynman

Comprimir es como doblar la ropa para la maleta: cabe más en el mismo espacio.
- **Sin comprimir**: cada archivo ocupa su tamaño.
- **Con compresión**: se buscan repeticiones y se guardan como «igual que hace 200 bytes».

Al abrir (descomprimir) vuelve a ser la misma ropa, sin perder nada.

## 2 · Qué se comprime y qué no

- Texto, JSON, código: se comprime muy bien (hay patrones).
- Imágenes JPG/WebP, audio MP4/AAC: ya están comprimidos: poco margen.
- APK: es un ZIP: el APK entero ya es una caja comprimida.

## 3 · Los formatos que verás

| Formato | Uso |
|---|---|
| ZIP | general, el de un APK |
| GZ | un archivo comprimido (censos `.json.gz`) |
| XZ / ZSTD | mejor ratio / más rápido |
| APK | ZIP con firma y estructura Android |
| `.tachibk` | protobuf (a veces comprimido dentro) |

## 4 · La confusión que importa: comprimir ≠ rellenar

- **Comprimir** reduce tamaño sin perder información.
- **Rellenar** añade texto repetido para que «pese más».

Un archivo de 14 MB de datos reales puede ocupar 3 MB de APK comprimido (es lo correcto). Si alguien quiere un APK «de más MB», lo honesto es entregar la variante sin comprimir, no meter basura.

## 5 · Las trampas

- **Confundir bytes con contenido útil**: un archivo puede pesar 46 KB y tener 27 KB útiles (texto repetido).
- **Comprimir un JPG** para «que pese menos»: apenas cambia.
- **Editar dentro de un ZIP sin descomprimir**: se corrompe.
- **Confiar en el tamaño como prueba de calidad.**
- **Medir el «peso» como sinónimo de valor**: 46 KB pueden ser 27 KB útiles; se mide lo útil, no el tamaño.

## 6 · En esta casa (medido)

- El censo de Appteka va en `.json.gz`: se descomprime para leerlo.
- La variante cruda del APK (sin comprimir) existe para quien quiera el tamaño real.
- Las muestras de 46.300 bytes con 27.400 caracteres útiles: se midió el relleno, no se estimó.

## 7 · Ejercicio de hoy

```bash
echo "hola hola hola hola hola" > r.txt
gzip -k r.txt && ls -la r.txt r.txt.gz
```

1. Tamaño original: ______
2. Tamaño comprimido: ______
3. ¿Cuántos «hola» caben? ______

Has comprimido tú, y has visto por qué: la repetición.
Con eso ya sabes leer un `.gz` sin miedo: es el mismo texto, doblado.
