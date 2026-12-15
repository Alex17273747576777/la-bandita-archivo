# La Bandita 197 · Formatos de imagen: cuál conservar y por qué

*Cada formato guarda de una forma: unos pesan menos, otros no pierden nada, otros no envejecen. La regla simple: el original se conserva, el derivado se genera.*

---

## 1 · La idea, con Feynman

Guardar una imagen es como guardar la comida: fresca (sin comprimir) dura más calidad pero ocupa; en conserva (comprimida) ocupa menos pero cambia el sabor.
El original es la comida fresca: no se tira al hacer un plato.

## 2 · La tabla de decisión

| Formato | Pierde calidad al guardar | Bueno para |
|---|---|---|
| PNG | no (sin pérdida) | capturas, dibujos, transparencias |
| JPG | sí (cada vez más) | fotos, portadas |
| WebP | depende del modo | todo, más pequeño |
| AVIF | sí, pero muy eficiente | publicación web |
| JXL | no (o casi, según modo) | futuro archivo con calidad |
| CBZ | es un ZIP de imágenes | capítulos completos |

## 3 · Las reglas de la casa

1. **Conserva el original** tal como lo obtuviste (PNG/JPG/CBZ).
2. Si conviertes (por peso o compatibilidad), guarda el derivado **aparte**, con sufijo: `portada.webp` junto a `portada.jpg`.
3. Nunca sobrescribas un original con un derivado.
4. Documenta la conversión: `ffmpeg -i portada.png -quality 85 portada.jpg`.

## 4 · Las trampas

- Re-guardar un JPG 10 veces: se degrada.
- Convertir PNG con transparencia a JPG: fondo negro/ blanco.
- Borrar el original «porque ocupa»: pierdes lo irreemplazable.
- WebP «que no se ve en tal app»: ten el JPG también.

## 5 · En esta casa (medido)

- Una página de 2.000×3.000 ocupa ~24 MB en RGBA (4 bytes × píxel): el archivo comprimido es pequeño, la memoria no.
- El OOM al restaurar respaldos: el formato no era el problema, la carga completa en memoria sí.
- Un APK de 874.416 B generado con la plataforma 37.1: el tamaño se mide, no se estima.

## 6 · Ejercicio de hoy

Elige una imagen tuya:
1. Formato: ______ 2. Tamaño: ______ KB 3. ¿La conviertes? ¿guardas original? ______
