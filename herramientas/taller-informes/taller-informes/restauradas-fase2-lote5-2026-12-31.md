# Cotejo de restauraciones · Fase 2, lote 5

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`. HEAD inicial verificado: `c1fdba15653bb774b34e2d8adb5694cc528b5a3b`; `git ls-remote --heads origin fork/14-brujula` y `git ls-remote --heads gitlab fork/14-brujula` devolvieron ambos ese mismo hash. El informe se guardará en un commit local, sin push.

## Método

Se inspeccionaron los contenidos completos de los doce ficheros reales `partes/61–72`, se tomó el tema de cada título y cuerpo y se buscó su encabezado literal en las publicaciones vigentes. Para el cotejo reproducible se extrajo desde `# La Bandita N ·` hasta el siguiente encabezado `# La Bandita N ·` (o fin del fichero), se quitaron líneas vacías y separadores `---`, y se compararon en orden las líneas de la fuente con las de su bloque publicado. Una fuente se cuenta cubierta cuando todas sus líneas no vacías aparecen en orden; el bloque vigente puede incluir material editorial adicional. Se revisaron también las variantes `-PRIVADA.md` y `-META.md` cuando existen.

Los bloques 65, 68 y 71 incluyen preguntas frecuentes y cierres añadidos en la publicación; las líneas de cada fuente permanecen en orden dentro de esos bloques. La unidad 69 conserva el contenido metodológico, pero su ejemplo numérico antiguo fue reemplazado en todas las variantes presentes por una medición fechada más reciente. No hace falta restaurar ninguna unidad ni traer datos nuevos de la web: la pieza vigente ya contiene el dato actualizado y todas las líneas temáticas de la fuente. El marco legal de las publicaciones no requiere cambios.

## Clasificación unidad por unidad

| Fichero real y tema según contenido | Clasificación | Evidencia en publicación vigente |
|---|---|---|
| `partes/61-la-red-en-cuatro-palabras.md` · IP, DNS, puerto y protocolo | YA CUBIERTO | `publicaciones/05-fundamentos.md`, encabezado literal en línea 814; sus 43 líneas no vacías coinciden en orden. La variante PRIVADA también coincide íntegramente; META tiene adaptaciones editoriales puntuales. |
| `partes/62-compresion.md` · compresión y tamaño de APK | YA CUBIERTO | `publicaciones/05-fundamentos.md`, encabezado literal en línea 880; 43/43 líneas coinciden. PRIVADA y META conservan el bloque. |
| `partes/63-formularios-y-datos.md` · viaje y tratamiento de datos de formularios | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md`, encabezado literal en línea 1158; 39/39 líneas coinciden. PRIVADA coincide; META contiene el bloque con material adicional. |
| `partes/64-ciclo-de-vida-android.md` · estados del ciclo de vida Android | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md`, encabezado literal en línea 1223; 43/43 líneas coinciden. PRIVADA coincide; no se encontró variante META de esta unidad. |
| `partes/65-como-se-mide-una-app-lenta.md` · medidas de rendimiento | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md`, encabezado literal en línea 1290; las 45 líneas de la fuente aparecen en orden; la publicación añade FAQ y cierre. PRIVADA tiene la misma cobertura; META también contiene el encabezado y el bloque. |
| `partes/66-comentarios-para-usuarios.md` · sistema de comentarios para lectores | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md`, encabezado literal en línea 959; 47/47 líneas coinciden. PRIVADA coincide; META incluye contenido adicional. |
| `partes/67-imagenes-y-memoria.md` · formatos de imagen y memoria | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md`, encabezado literal en línea 1033; 41/41 líneas coinciden. PRIVADA coincide; no se encontró variante META de esta unidad. |
| `partes/68-metadatos.md` · metadatos de biblioteca | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md`, encabezado literal en línea 1098; sus 50 líneas aparecen en orden; el bloque añade FAQ y cierre. PRIVADA contiene las 50; META contiene el encabezado y material adicional. |
| `partes/69-inventariar-un-repositorio.md` · auditoría e inventario de un repositorio | YA CUBIERTO | `publicaciones/04-ayudar-y-entender.md`, encabezado literal en línea 1026; 42 de 43 líneas coinciden y la única sustitución es el ejemplo «ShinKu: 2.245 ficheros, 71 MB → 1.541 kt», actualizado en la vigente a «ShinKu (árbol upstream, 2026-12-31): 2.350 ficheros, 62.661.328 bytes → 1.646 `.kt`». PRIVADA y META reflejan la sustitución y conservan el bloque. |
| `partes/70-el-issue-perfecto.md` · cómo preparar un issue reproducible | YA CUBIERTO | `publicaciones/04-ayudar-y-entender.md`, encabezado literal en línea 1093; 54/54 líneas coinciden. PRIVADA coincide; META incluye material adicional. |
| `partes/71-documentar-un-proyecto.md` · documentación para que otra persona entienda un proyecto | YA CUBIERTO | `publicaciones/04-ayudar-y-entender.md`, encabezado literal en línea 1176; las 69 líneas de fuente aparecen en orden; el bloque publicado añade FAQ y cierre. PRIVADA tiene el encabezado en línea 1176 y conserva la fuente; no se encontró variante META de esta unidad. |
| `partes/72-permisos-android-13.md` · permisos modernos de Android | YA CUBIERTO | `publicaciones/05-fundamentos.md`, encabezado literal en línea 947; 44/44 líneas coinciden. PRIVADA y META conservan el bloque. |

**Totales:** 12 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO-NO VERIFICABLE.

## Variantes revisadas

Se consultaron las variantes para cada pieza señalada. No todas contienen una copia de cada unidad: por ejemplo, la META de la pieza 02 sí contiene 63 y 65, pero no 64; la META de la pieza 03 contiene 66 y 68, pero no 67; la META de la pieza 04 contiene 69 y 70, pero no 71. Las variantes PRIVADA sí conservan los doce bloques. Las variantes META disponibles para 61, 62 y 72 de la pieza 05 también se revisaron. Estas ausencias de variante no dejan una unidad sin cobertura en las publicaciones vigentes.

## Desajuste entre plan y contenido real

El plan `00-LISTA-01-120.md` etiqueta 61–72 como «Programar de verdad» y propone Python, Git, pruebas, Kotlin, Compose y shell. Los ficheros reales tratan de red, compresión, formularios, ciclo Android, medición de lentitud, comentarios, imágenes, metadatos, inventario de repositorio, issues, documentación y permisos Android. No se usó el plan para identificar ni clasificar las fuentes. Los encabezados de las publicaciones confirman el contenido real, no los títulos planeados.

## Restauraciones y verificación

No se crearon borradores ni se editó `publicaciones/`: las unidades ya están cubiertas y la unidad 69 tiene en la pieza vigente una medición más reciente que la fuente. No se alteró ni se volvió a presentar como actual el dato viejo de la fuente 69. No aplica `validar_publicacion.py`, porque no hay borradores.

- `wc -m taller-informes/restauradas-fase2-lote5-2026-12-31.md`: 7.201 caracteres.
- Filas de clasificación: 12.
- `git diff --check`: limpio antes del commit.
- `git diff --quiet -- publicaciones`: salida 0; las publicaciones permanecen intactas.
- Archivos previstos para el commit: solo este informe.

## Siguiente lote sugerido

Cotejar `partes/73–84`, leyendo el contenido de cada fichero antes de compararlo con publicaciones vigentes y sin inferir el tema desde `00-LISTA-01-120.md`.
