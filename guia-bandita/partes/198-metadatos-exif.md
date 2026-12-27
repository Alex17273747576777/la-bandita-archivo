# La Bandita 198 · Metadatos: lo que tus fotos dicen sin que las mires

*Una foto lleva dentro más que la imagen: fecha, modelo del teléfono, a veces dónde estabas. Los metadatos (EXIF) son esa libreta invisible. Se conservan o se quitan a propósito, nunca por accidente.*

---

## 1 · La idea, con Feynman

Una foto es una postal: por delante, la imagen; por detrás, la letra pequeña (dónde, cuándo, con qué cámara). Si la mandas a alguien sin mirar el dorso, mandas también la letra pequeña.
Los metadatos son el dorso.

## 2 · Qué suele llevar un EXIF

- Fecha y hora.
- Modelo de teléfono.
- Ajustes de cámara (ISO, apertura…).
- **Coordenadas GPS** (si la cámara tenía ubicación).
- Software de edición.

## 3 · Los comandos

```bash
exiftool foto.jpg | head -20           # ver todo
exiftool -GPS* foto.jpg                # solo ubicación
exiftool -all= foto.jpg                # quitar TODO (crea foto.jpg_original)
exiftool -gps:all= foto.jpg           # quitar solo GPS
```

## 4 · Cuándo conservar y cuándo quitar

- Conservar: archivo personal con fecha/lugar (es historia).
- Quitar: publicar, compartir, vender, mandar a un servicio.
- Casi siempre: quita GPS al publicar.

## 5 · Las trampas

- La app de mensajería a veces los quita y a veces no.
- Recortar una imagen no siempre borra el EXIF.
- Convertir a PNG/JPG según la app: puede conservarlo.
- Publicar con GPS sin querer: pasa a diario.

## 6 · En esta casa (medido)

- Los informes citan fecha y fuente; los ficheros guardan su mtime (fecha de modificación) que se usó para detectar residuos y procesos muertos.
- Los respaldos se fechan con nombre de lote (`lote-2026-12-12`): metadatos bien puestos.

## 7 · Ejercicio de hoy

```bash
exiftool alguna-foto.jpg | grep -iE "gps|date|model"
```
1. ¿Tiene GPS? ______ 2. ¿Qué fecha? ______ 3. ¿La publicarías tal cual? ______
