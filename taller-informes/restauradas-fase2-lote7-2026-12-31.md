# Cotejo de restauraciones · Fase 2, lote 7

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`. HEAD inicial verificado: `9f897663ca436029fbf4c414da855e06996d585c`; `git ls-remote origin refs/heads/fork/14-brujula` devolvió el mismo hash. El árbol estaba limpio. Este informe se guarda en un commit local, sin push.

## Método

Se leyeron los doce ficheros reales `partes/85–96` y se identificó cada tema por su propio encabezado y cuerpo. El cotejo reproducible toma cada bloque de publicación desde `# La Bandita N ·` hasta el siguiente encabezado `# La Bandita`, elimina líneas vacías y `---`, y compara las líneas de cuerpo de la fuente en orden literal. Se informa `líneas literales / líneas de cuerpo de fuente`; el encabezado se coteja aparte y se indica la línea donde empieza el bloque. Una línea fuente que no coincide se señala como sustituida o, para una variante editorial que la omite, como ausente. Los añadidos de publicación no cuentan como diferencias de la fuente.

Para 85–91 se revisaron `publicaciones/07-shizuku-omnishizuku.md` y sus variantes `-PRIVADA.md` y `-META.md`. Para 92–96 se revisaron `publicaciones/08-datos-y-verdad.md` y sus variantes `-PRIVADA.md` y `-META.md`. Las variantes se consignan como control editorial; la clasificación de cobertura se basa en la publicación pública vigente.

## Clasificación unidad por unidad

| Fichero real y tema según contenido | Clasificación | Evidencia en publicación vigente y líneas literales |
|---|---|---|
| `partes/85-la-varita.md` · alcance real de Shizuku/ADB y casos de uso | YA CUBIERTO | `publicaciones/07-shizuku-omnishizuku.md`, línea 567, encabezado literal «La varita: lo que Shizuku puede y no puede (con casos reales)»; 43/43 líneas de cuerpo. PRIVADA y META también conservan el bloque. |
| `partes/86-los-herederos.md` · familia Shizuku, forks, Dhizuku y OmniShizuku | YA CUBIERTO | Pieza 07, línea 638, encabezado literal «Los herederos: la familia Shizuku explicada»; 41/49 líneas literales. Ocho líneas fuente de presentación/mapa/tabla con medición del 15-dic se sustituyeron por el corte fechado 31-dic: el mapa cambia a 38.440, 7.703, 5.458 y 260 estrellas; la tabla y su encabezado también reflejan el corte y los pushes actuales. PRIVADA y META muestran el mismo reemplazo; no se traslada la medición vieja. |
| `partes/87-el-pulso.md` · método para medir metadatos de repositorios | YA CUBIERTO | Pieza 07, línea 711, encabezado literal «El pulso: cómo se mide la familia Shizuku»; 38/46 líneas literales. Ocho líneas de introducción/corte y tablas con cifras del 15-dic fueron sustituidas por el corte del 31-dic: 38.440, 7.703, 5.458, 260 y 225 estrellas, con pushes fechados 2025-06-18, 2026-07-15, 2026-12-28 y 2026-12-31. PRIVADA y META tienen el mismo reemplazo. |
| `partes/88-el-taller.md` · organización, registro y reversión de cambios | YA CUBIERTO | Pieza 07, línea 784, encabezado literal «El taller: montar tus herramientas sin caos»; 36/36 líneas. PRIVADA también 36/36. META conserva el resto pero omite el ejemplo de libreta `2026-12-15 · congelé com.ejemplo.app...` (35/36); esa omisión de variante no deja contenido único fuera de la pública vigente. |
| `partes/89-seguridad-evaluar-app.md` · evaluación de apps que piden Shizuku | YA CUBIERTO | Pieza 07, línea 844, encabezado literal «Seguridad: cómo evaluar una app que pide Shizuku»; 40/40 líneas. PRIVADA y META conservan el bloque. |
| `partes/90-cuando-no-usar-shizuku.md` · cuándo basta una alternativa sin Shizuku | YA CUBIERTO | Pieza 07, línea 908, encabezado literal «Cuándo NO usar Shizuku (y qué usar en su lugar)»; 38/38 líneas. PRIVADA y META conservan el bloque. |
| `partes/91-el-futuro-de-la-familia.md` · señales futuras para revisar la familia | YA CUBIERTO | Pieza 07, línea 969, encabezado literal «El futuro de la familia: qué observar en los próximos meses»; 47/49 líneas. Se sustituyen el corte de la sección 6 y el resumen final que describían el estado del 15-dic; la pieza vigente informa el corte del 31-dic: OmniShizuku tuvo push el 31-dic y Dhizuku el 28-dic, por lo que el resumen dice dos repos con push de hoy y Dhizuku el 28-dic. PRIVADA refleja el mismo bloque actualizado. No hay variante META de esta unidad. |
| `partes/92-una-cifra-verificable.md` · requisitos para que una cifra sea verificable | YA CUBIERTO | `publicaciones/08-datos-y-verdad.md`, línea 29, encabezado literal «Una cifra verificable»; 33/33 líneas. PRIVADA y META también conservan el bloque. |
| `partes/93-tablas-que-mienten.md` · denominadores, promedios y lectura de tablas | YA CUBIERTO | Pieza 08, línea 84, encabezado literal «Tablas que mienten (y cómo pillarlas)»; 35/35 líneas. PRIVADA y META conservan el bloque. |
| `partes/94-fechas-y-zonas.md` · formatos de fecha y zonas horarias | YA CUBIERTO | Pieza 08, línea 140, encabezado literal «Fechas y zonas horarias (y por qué se pierde la medianoche)»; 28/28 líneas. PRIVADA y META conservan el bloque. |
| `partes/95-estadistica-de-bolsillo.md` · media, mediana, distribución y muestra | YA CUBIERTO | Pieza 08, línea 191, encabezado literal «Estadística de bolsillo (la que sirve para decidir)»; 36/36 líneas. PRIVADA y META conservan el bloque. |
| `partes/96-benchmarks.md` · condiciones para que un benchmark sea válido | YA CUBIERTO | Pieza 08, línea 251, encabezado literal «Benchmarks: cuándo un número no vale nada»; 39/39 líneas. PRIVADA y META conservan el bloque. |

**Totales:** 12 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO-NO VERIFICABLE. Las sustituciones fechadas en 86, 87 y 91 están presentes en la pieza pública, por lo que no son unidades pendientes de restauración.

## Variantes y datos reemplazados

La pieza 07 pública y PRIVADA incluyen las unidades 85–91. Su META incluye 85–90 y no incluye 91. En 88 la META omite además una línea de ejemplo de la libreta que sí aparece en pública y PRIVADA. La pieza 08 pública, PRIVADA y META incluyen 92–96. No se detectó una unidad temática única en ninguna variante.

En 86 y 87, los conteos de líneas literales excluyen las cifras antiguas de estrellas/push y las formulaciones de corte del 15-dic. La publicación pública registra explícitamente la nueva medición del 31-dic; el bloque de 91 también fue actualizado con ese corte. Hay una nota editorial al final de 86 y 87 que aún dice «actualizadas a la medición del 2026-12-16T00:22Z», pese a que las tablas dentro de esos bloques muestran datos del 31-dic. Se deja anotada como inconsistencia interna de la publicación vigente; no se modificó porque la unidad está cubierta y no es restaurable única.

## Desajuste entre plan y contenido real

`00-LISTA-01-120.md` asigna al bloque 85–96: cifra verificable, conteo 31/33/84, tablas, verificación de descargas, fechas, lectura de informes, huecos declarados, comparación de versiones, antes/después, estadística, benchmarks y automatización. El contenido real es distinto: 85–91 son siete unidades sobre Shizuku (alcance, familia, medición, taller, seguridad, cuándo no usarlo y seguimiento); 92 es cifra verificable; 93 tablas; 94 fechas; 95 estadística; 96 benchmarks. Así, 85–91 no siguen el plan, y 92–96 están desplazadas respecto a los títulos previstos (92 comparación de versiones, 93 antes/después y 96 automatización). El plan no se usó para asignar temas ni clasificar.

## Restauraciones y verificación

No se creó ningún borrador ni se editó `publicaciones/`: las doce unidades ya están cubiertas. Las cifras antiguas de 86/87 y el resumen de 91 no se reintroducen; la pieza vigente ya muestra los datos fechados del 31-dic. No hubo restauración única que requiriera una consulta web adicional. El marco legal queda intacto.

- `wc -m taller-informes/restauradas-fase2-lote7-2026-12-31.md`: 8325 caracteres.
- Filas de clasificación: 12.
- Variantes revisadas: 07 pública/PRIVADA/META y 08 pública/PRIVADA/META; ausencias anotadas arriba.
- `git diff --cached --check`: limpio antes del commit; tras el commit, `git diff --check` quedó limpio.
- `git diff --quiet -- publicaciones`: salida 0; publicaciones intactas.
- Archivos del commit: solo este informe.

## Siguiente lote sugerido

Cotejar `partes/97–108`, identificando primero el tema en el contenido real de cada fichero y comprobando el plan como referencia secundaria, no como fuente de identidad.
