# La Bandita 67 · Imágenes: formatos y por qué una app se cierra con fotos enormes

*Una página de manga es una imagen. Una ilustración de 8.000 × 8.000 píxeles puede ocupar cientos de MB en memoria. Esto explica los formatos, la memoria y por qué el 137 aparece justo al abrir la imagen.*

---

## 1 · La idea, con Feynman

Una imagen es una cuadrícula de puntos. Cada punto tiene un color (4 bytes en RGBA). Por eso, al descomprimirla:
- ancho × alto × 4 bytes = memoria.
- 8.000 × 8.000 × 4 = 256 MB. En un teléfono con heap de 512 MB, una sola imagen es la mitad.

El archivo comprimido (JPG/PNG/WebP) pesa poco; el bitmap en memoria pesa muchísimo. Es la diferencia entre un libro doblado y el libro abierto en la mesa.

---

## 2 · Los formatos, en claro

| Formato | Bueno para | Ojo |
|---|---|---|
| PNG | dibujos exactos, transparencia | pesa más que JPG |
| JPG | fotos, portadas | pierde calidad cada vez que se guarda |
| WebP | todo, más pequeño | soporte depende de Android |
| AVIF | fotos pequeñas | decodificación más cara |
| JXL | futuro, buena calidad | soporte raro |
| CBZ | carpeta de imágenes comprimida | es un ZIP de páginas |

## 3 · La memoria, con números reales

- Una página de 2.000×3.000: 24 MB en RGBA (2.000 × 3.000 × 4).
- Diez páginas así: 240 MB.
- Un teléfono con 512 MB de heap: no caben 20.

Por eso los lectores serios trocean en bandas o submuestrean (decodifican a menos resolución de la que sobra): gastan solo lo que la pantalla dibuja.

## 4 · Qué hace una app bien

- Muestrear a la resolución de la pantalla (no 8K para una pantalla de 1080p).
- Trocear páginas largas (bandas).
- Reciclar bitmaps al pasar la página.
- Usar hardware (GPU) cuando puede.
- No tener la página entera + todas las bandas a la vez.

## 5 · Las trampas

- **«Tengo 8 GB de RAM, ¿por qué se cierra?»**: el heap por app es aparte.
- **Convertir a PNG fotos enormes**: peor.
- **Guardar el doble (original + decodificado)**: doble memoria.
- **Confundir el tamaño del archivo con el de la memoria**: el .jpg de 2 MB puede ser 200 MB en pantalla.

## 6 · En esta casa (medido)

- ShinKu trocea páginas en bandas de ~4 MB (`STRIP_BYTES`) y tiene `MAX_PAGE_BYTES` de 128 MB, justo para esto (issue #75 abierto con 9 puntos medidos).
- El OOM al restaurar respaldos: el mismo enemigo (cargar todo antes de procesar).
- Las muestras de la casa (46 KB con 27 KB útiles): el tamaño del archivo no dice la calidad.

## 7 · Ejercicio de hoy

Abre una imagen tuya con una app de propiedades (o `file imagen.jpg`):
- Dimensiones: ______ × ______
- Memoria en pantalla (ancho × alto × 4): ______ MB
- ¿Tu teléfono podría con 10 a la vez? ______
