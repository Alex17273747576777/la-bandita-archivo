# La Bandita 227 · Caché y almacenamiento de una app de lectura

*Las imágenes de los capítulos se guardan temporalmente para no volver a bajarlas. Saber qué es caché y qué es tuyo evita borrar la biblioteca sin querer.*

---

## 1. Las tres zonas

| Zona | Qué guarda | ¿Se borra sin perder nada? |
|---|---|---|
| Caché | imágenes y páginas descargadas | sí (se vuelven a bajar) |
| Datos | biblioteca, historial, ajustes | NO (es tuyo) |
| Descargas | capítulos para leer sin red | depende (si las borras, se re-descargan) |

## 2 · Los botones de Ajustes

- «Borrar caché»: seguro (libera espacio).
- «Borrar datos»: borra todo (biblioteca incluida) → respaldo antes.
- «Borrar descargas»: quita tu lectura offline.

## 3 · Cuánto ocupa

```bash
du -sh ~/Android/data/* 2>/dev/null | sort -rh | head   # si es accesible
# o en Ajustes → Apps → la app → Almacenamiento
```

## 4 · Cuándo limpiar

- La app lenta o el disco lleno: caché primero.
- Después de actualizar: a veces la caché vieja da problemas.
- Nunca «datos» sin respaldo.

## 5 · Las trampas

- Borrar datos creyendo que era caché.
- Desinstalar pensando que las descargas quedan.
- Caché gigante (10 GB) por capítulos leídos.
- Respaldos guardados en la carpeta de la app (se van con ella).

## 6 · En esta casa (medido)

- Un workspace pasó de 483 MB a 19 MB solo con sacar cachés (`GRADLE_USER_HOME` fuera).
- Un APK de 50 MB puede generar 500 MB de caché de imágenes: el archivo pesa y la caché pesa más.
- El `registry/_evidencia/` del archivo son datos, no caché: no se borra.

## 7 · Ejercicio de hoy

En tu app de lectura:
1. Caché: ______ MB 2. Datos: ______ MB 3. Descargas: ______ MB
¿Qué borrarías hoy? ______
