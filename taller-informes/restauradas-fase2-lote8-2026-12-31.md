# Cotejo de restauraciones · Fase 2, lote 8

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`. HEAD inicial verificado: `1a5a64c64475d357de5e189360cd97646babf179`; `git ls-remote origin refs/heads/fork/14-brujula` devolvió ese mismo hash. El árbol estaba limpio. Este informe se confirma en un commit local sin push.

## Método

Se leyeron completos los doce ficheros reales `partes/97–108`; el tema se tomó de cada título, bajada y cuerpo. Para comparar se extrajo en la publicación 08 cada bloque desde su encabezado `# La Bandita N ·` hasta el siguiente encabezado de unidad. Se omitieron líneas vacías y separadores `---`; se compararon literalmente y en orden las líneas restantes del cuerpo. El conteo `literal/fuente` cuenta líneas coincidentes en orden; el encabezado se comprueba por separado y su línea se indica en la tabla. Las inserciones editoriales de la publicación no reducen el conteo. Si una línea fuente cambió, se identifica explícitamente.

La clasificación se basa en `publicaciones/08-datos-y-verdad.md`. Se revisaron asimismo `08-datos-y-verdad-PRIVADA.md` y `08-datos-y-verdad-META.md`. La única diferencia de cobertura entre variantes es la cita de ejemplo de la unidad 108 en META, que conserva el contenido pero presenta la URL sin el prefijo `https://` y sin puntuación idéntica. No hay contenido temático único pendiente.

## Clasificación unidad por unidad

| Fichero real y tema según contenido | Clasificación | Evidencia vigente y líneas literales de cuerpo |
|---|---|---|
| `partes/97-comparar-versiones.md` · comparar versiones de una app con evidencia | YA CUBIERTO | `publicaciones/08-datos-y-verdad.md`, encabezado literal línea 313; 37/37. PRIVADA 37/37, META 37/37. |
| `partes/98-leer-un-informe.md` · separar hechos, inferencias y opiniones al leer informes | YA CUBIERTO | Pieza 08, encabezado literal línea 371; 28/29. Se sustituyó la línea del ejemplo Gradle/Java: fuente «Gradle 9.6.1 y Java 21»; vigente «medición del 2026-12-31 … Gradle 9.9.4 y OpenJDK 21.0.13.1». PRIVADA 28/29, META 28/29; sustitución equivalente. |
| `partes/99-el-hueco-declarado.md` · declarar lo no medido, fallido o ausente | YA CUBIERTO | Pieza 08, encabezado literal línea 420; 33/34. Se sustituyó la línea de 149 grabaciones declaradas: la vigente conserva como histórico el apunte del 14-dic de 139 pistas e informa HTTP 503 del endpoint el 31-dic; el total actual queda sin verificar. PRIVADA 33/34, META 33/34; sustitución equivalente. |
| `partes/100-medir-antes-y-despues.md` · medición comparativa controlada | YA CUBIERTO | Pieza 08, encabezado literal línea 476; 30/30. PRIVADA y META 30/30. |
| `partes/101-verificar-una-descarga.md` · hash y firma en descargas | YA CUBIERTO | Pieza 08, encabezado literal línea 528; 37/37. PRIVADA y META 37/37. |
| `partes/102-contar-sin-confundirse.md` · definir y contar con método | YA CUBIERTO | Pieza 08, encabezado literal línea 588; 28/28. PRIVADA y META 28/28. |
| `partes/103-automatizar-verificacion.md` · espejo automatizado de estado | YA CUBIERTO | Pieza 08, encabezado literal línea 637; 34/34. PRIVADA y META 34/34. |
| `partes/104-graficos-que-mienten.md` · trampas visuales y gráficos honestos | YA CUBIERTO | Pieza 08, encabezado literal línea 692; 27/27. PRIVADA y META 27/27. |
| `partes/105-encuestas.md` · sesgos de pregunta y lectura de encuestas | YA CUBIERTO | Pieza 08, encabezado literal línea 738; 34/34. PRIVADA y META 34/34. |
| `partes/106-datos-abiertos.md` · fuentes, licencias y uso de datos abiertos | YA CUBIERTO | Pieza 08, encabezado literal línea 794; 32/34. Se sustituyeron dos líneas: Wikidata pasa de 39 propiedades a 40, con consulta JSON fechada 2026-12-31; MusicBrainz conserva 25 agrupaciones confirmadas y declara HTTP 503, por lo que las 149 grabaciones de la fuente no se presentan como verificadas. PRIVADA 32/34, META 32/34; mismas sustituciones. |
| `partes/107-reproducibilidad.md` · receta suficiente para repetir una medición | YA CUBIERTO | Pieza 08, encabezado literal línea 849; 28/28. PRIVADA y META 28/28. |
| `partes/108-citar-fuentes.md` · citas encontrables y comprobables | YA CUBIERTO | Pieza 08, encabezado literal línea 897; 30/30. PRIVADA 30/30. META 29/30 por la variante de formato de la URL del ejemplo de MusicBrainz; no es contenido único. La fecha 2026-12-15 se mantiene en las tres como fecha del ejemplo de consulta, no como medición actual. |

**Totales:** 12 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO-NO VERIFICABLE. Se clasifican como cubiertas aunque haya reemplazos editoriales fechados porque la publicación vigente conserva el tema y resuelve o declara el dato sustituido.

## Variantes revisadas y líneas sustituidas

Las variantes PRIVADA y META de la pieza 08 incluyen los encabezados 97–108. Sus conteos coinciden con la pública salvo el ejemplo de cita de 108 en META (29/30 por formato). Las sustituciones de 98, 99 y 106 están reflejadas en las tres variantes. No se reintroducen las cifras antiguas de 98/99 ni el dato de 149 grabaciones de 106. La nota de consulta `2026-12-15` en la cita didáctica de 108 permanece expresamente como ejemplo fechado.

## Desajuste entre plan y contenido real

`00-LISTA-01-120.md` etiqueta 97–108 como «Comunidad, reportes y ayuda» y planea issues, capturas/logs, medias verdades, respuestas a mantenedores, reproducibilidad, tono, solicitudes de funciones, arreglos, cierre de issues, ayuda, guías y PR. Los contenidos reales son comparar versiones (97), leer informes (98), declarar huecos (99), medir antes/después (100), verificar descargas (101), contar (102), automatizar verificación (103), gráficos (104), encuestas (105), datos abiertos (106), reproducibilidad (107) y citar fuentes (108). La coincidencia temática más próxima es reproducibilidad en 101, pero el plan la asigna a 101 como «Cuando te dicen no lo reproduzco»; el resto presenta desplazamientos o temas distintos. La unidad 97 tampoco es un issue: es comparación de versiones. Se identificó cada unidad por su contenido real, no por el plan.

## Restauraciones y verificación

No hay restaurables únicos: los doce bloques ya están en la publicación pública y sus variantes. No se crearon borradores ni se editaron publicaciones. Las sustituciones fechadas de 98, 99 y 106 ya están en las piezas vigentes; no se copian de vuelta los ejemplos antiguos. Al no existir unidad única que reconstruir, no fue necesaria una consulta web para redactar ni se alteró el marco legal.

- `wc -m taller-informes/restauradas-fase2-lote8-2026-12-31.md`: se registra tras guardar el informe.
- Filas de clasificación: 12.
- `git diff --check`: debe quedar limpio antes del commit.
- `git diff --quiet -- publicaciones`: debe devolver salida 0; publicaciones intactas.
- Archivos del commit: solo este informe.

## Siguiente lote sugerido

Cotejar `partes/109–120`, leyendo primero el contenido real de cada fichero y usando el plan solo para describir desajustes.
