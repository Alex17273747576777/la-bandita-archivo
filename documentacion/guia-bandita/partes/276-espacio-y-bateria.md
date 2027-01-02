# La Bandita 276 · Espacio y batería: cuánto cuesta grabar

*Una grabación no es gratis: ocupa y gasta. Con números para que no te sorprenda.*

---

## 1 · Cuánto ocupa (cálculo real)

Una grabación comprimida (AAC, 64–128 kbps) ocupa:
- 64 kbps ≈ 28 MB por hora
- 128 kbps ≈ 56 MB por hora
Sin comprimir (WAV 44,1 kHz estéreo 16 bits) ≈ **600 MB por hora**.

**Con Feynman**: 28 MB/hora es una foto grande por hora; 600 MB es un álbum de fotos por hora. El formato decide.

## 2 · Cómo comprobarlo tú
```bash
du -h grabaciones/* | tail -5
```
Y calcula: tamaño / duración = tamaño por minuto.

## 3 · La batería

- Grabar una llamada gasta poco más que la llamada (micrófono + almacenamiento).
- Lo que más gasta: la pantalla encendida y el procesado de audio en tiempo real.
- En llamadas largas con filtros de la app: más gasto.

## 4 · La regla de la casa

Guardar lo necesario, borrar el resto. Un mes de grabaciones puede ser un gigabyte de voces ajenas que nunca volverás a escuchar.

## 5 · La tabla de limpieza

| Cada | Qué |
|---|---|
| semanal | borrar las de prueba |
| mensual | las que no usaste |
| al cambiar de teléfono | exportar lo importante, borrar el resto |

## 6 · En esta casa (medido)

- El espacio libre se mide antes de descargar (`df -h`): 93 GB hoy.
- Un workspace pasó de 483 MB a 19 MB con limpieza: lo que no se mide, no se limpia.

## 7 · Ejercicio de hoy

1. Espacio libre ahora: ______
2. Tamaño de tus grabaciones: ______
3. Cuántos meses de grabación te caben (estimado): ______
