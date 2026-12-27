# La Bandita 294 · Apéndice de bolsillo: comandos y tablas de la serie

*Todo lo ejecutable de estas piezas, junto, para copiar sin buscar.*

---

## 1 · Comandos de seguridad del APK

```bash
aapt dump badging app.apk | head -3      # paquete, versión
apksigner verify --print-certs app.apk   # firma (autor)
aapt dump permissions app.apk           # permisos
sha256sum app.apk                       # huella
```

## 2 · Comandos de Shizuku/ADB

```bash
pm list packages | wc -l        # apps instaladas
pm disable-user <paquete>       # congelar
pm enable <paquete>            # descongelar
pm trim-caches <bytes>        # limpiar caché
wm density                   # densidad actual
settings put global window_animation_scale 0.5
```

## 3 · Comandos de ficheros y respaldo

```bash
df -h "$HOME"                     # espacio
du -sh * | sort -rh | head         # qué ocupa
find . -type f -exec sha256sum {} + | sort > inventario.txt
unzip -t respaldo.zip              # integridad
zip -e respaldo.zip carpeta/      # con contraseña
sha256sum respaldo.zip            # huella del respaldo
```

## 2 · Las tablas que valen

**Dónde vive una grabación:** app · carpeta · papelera · nube (4 sitios para borrar).

**Estados de una vía:** funciona · no funciona · no medido (y «depende del aparato»).

**Tres familias de grabadora:** fabricante (integrada, cerrada) · comunitaria (Shizuku, auditable) · root (máximo control).

## 5 · El resumen de los números medidos (16-dic)

| Dato | Valor |
|---|---|
| ShizuCallRecorder | 2.363 estrellas · GPL-3.0 · push 16-dic |
| Shizuku | 36.870 estrellas · Apache-2.0 · push 2025-06-18 |
| Índices de Nox | 3 respondiendo 200 |

## 6 · En esta casa (medido)

Cada comando de este apéndice existe en este entorno o es de Android estándar; los que dependen del fabricante lo dicen.

## 7 · Ejercicio de hoy

Marca los comandos que ya usaste: ______ de ______.

## 8 · Las reglas de la serie en cinco líneas

1. Avisa antes de grabar.
2. Instala de la fuente oficial y verifica firma.
3. Prueba en tu teléfono: no todos permiten lo mismo.
4. Guarda pocas y bórralas a tiempo.
5. Si falla, reporta con datos (versión, pasos, error literal).

Y una sexta, que resume todo: **lo que no se mide, se declara**. Con esas seis líneas tienes la serie entera en el bolsillo; el resto de las partes es el porqué.

## 9 · Cómo estudiar esta serie

Lee primero la parte que necesites (el mapa de la cabecera), no la serie entera. Si algo no se entiende, vuelve al ejemplo; si algo no se puede comprobar, apúntalo como hueco y pregunta.

Y si un día el teléfono deja de grabar, ya sabes el orden del diagnóstico: ¿el sitio?, ¿la extensión?, ¿la app?, ¿el sistema? Se comprueba de fuera hacia dentro, y se dice qué se descartó en cada paso.

Estudiar una serie es como estudiar un libro de cocina: primero una receta, la haces, la pruebas, y solo después comparas con otra. Leer las treinta y cuatro recetas sin cocinar ninguna no te enseña a cocinar; te enseña que existen. Ese es el límite de cualquier guía, incluida esta, y declararlo es parte de hacerla bien.
