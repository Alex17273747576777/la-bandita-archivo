# Cotejo de restauraciones · Fase 2, lote 6

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`. HEAD inicial verificado: `2684cd433d432d5342c6a568b0320d57e6b567e8`; `git ls-remote --heads origin fork/14-brujula` devolvió el mismo hash. El commit de este informe será local, sin push.

## Método y alcance

Se leyeron los doce ficheros reales `partes/73–84` completos y se identificó su tema a partir de los encabezados y el cuerpo. Para cada uno se localizó el encabezado de igual número/título en la pieza vigente. Se contaron las líneas no vacías de la fuente, ignorando `---`, que aparecen literalmente en el bloque publicado; también se inspeccionaron las sustituciones editoriales cuando el dato de origen quedó obsoleto. La cuenta es reproducible con extracción del bloque desde `# La Bandita N ·` hasta el siguiente encabezado `# La Bandita`, eliminando líneas vacías y `---`, y contando coincidencias literales de línea de fuente. Los bloques vigentes pueden tener preguntas frecuentes y otros añadidos.

Se revisaron `publicaciones/05-fundamentos.md`, `-PRIVADA.md` y `-META.md` para 73–74, y `publicaciones/07-shizuku-omnishizuku.md`, `-PRIVADA.md` y `-META.md` para 75–84. META de la pieza 05 no contiene el bloque 74; las otras variantes halladas sí. La unidad 76 tiene encabezado actualizado en las tres variantes a «medidas el 31-dic-2026», en lugar del fechado 15-dic de la fuente. La cobertura de todas las fuentes queda en la publicación pública vigente; las variantes se consignan como comprobación editorial, no como publicaciones adicionales.

## Clasificación unidad por unidad

| Fichero real y tema según contenido | Clasificación | Evidencia vigente y conteo literal fuente → pieza |
|---|---|---|
| `partes/73-saf-carpetas.md` · selector SAF y acceso a carpetas | YA CUBIERTO | `publicaciones/05-fundamentos.md`, línea 1016, encabezado «La Bandita 73 · SAF: por qué una app te pide “elegir una carpeta”»; 36/36 líneas. PRIVADA y META también incluyen el bloque. |
| `partes/74-leer-json.md` · lectura y comprobación de JSON | YA CUBIERTO | Pieza 05, línea 1074, encabezado «La Bandita 74 · Leer un JSON sin ser programador»; 71/74 líneas literales. El ejemplo antiguo de ShinKu v2.8.9 y tres módulos fue sustituido en la vigente por v2.8.15, 12 módulos y cinco assets, con fuentes fechadas (release 29-dic-2026 y `settings.gradle.kts`). La sustitución ya cubre el ejemplo; no se restaura la cifra vieja. |
| `partes/75-semilla-shizuku.md` · permisos y límites de Shizuku | YA CUBIERTO | `publicaciones/07-shizuku-omnishizuku.md`, línea 33, encabezado literal; 27/29 líneas. Las dos líneas no literales son las cifras de estrellas 36.801 y 7.430, reemplazadas en la pieza por 38.440 y 7.703; el texto vigente indica fecha de medición. PRIVADA y META tienen la misma actualización. |
| `partes/76-familia-y-ficha-hoy.md` · familia de proyectos y ficha de OmniShizuku | YA CUBIERTO | Pieza 07, línea 85, encabezado actualizado «La Bandita 76 · La familia y la ficha de hoy, medidas el 31-dic-2026»; 21/35 líneas literales. La publicación sustituye el corte 15-dic por medición 31-dic en las tablas y la ficha (estrellas, pushes, release y licencias), y conserva la explicación del cambio. PRIVADA y META muestran el encabezado y bloque actualizados. |
| `partes/77-tutorial-taller.md` · puesta en marcha y uso cuidadoso | YA CUBIERTO | Pieza 07, línea 139, encabezado literal; 29/30 líneas. La única línea sustituida actualiza la release `latest` de OmniShizuku de 10-dic a 18-dic-2026. PRIVADA y META conservan esa actualización. |
| `partes/78-lista-del-vecino.md` · verificación de listas ajenas | YA CUBIERTO | Pieza 07, línea 202, encabezado literal; 29/31 líneas. Las dos líneas de cifras/estado de 15-dic se sustituyeron por el corte 31-dic (225 estrellas y push 2026-12-31); la publicación mantiene claramente como histórico y pendiente de recuento el censo de repositorios de 31-oct. PRIVADA y META también tienen el corte actualizado. |
| `partes/79-como-funciona-shizuku.md` · servidor, Binder y permiso delegado | YA CUBIERTO | Pieza 07, línea 253, encabezado literal; 39/39 líneas. PRIVADA y META conservan el bloque. |
| `partes/80-por-edad.md` · recomendaciones según edad | YA CUBIERTO | Pieza 07, línea 315, encabezado literal; 22/22 líneas. PRIVADA y META conservan el bloque. |
| `partes/81-segun-quien-eres.md` · recomendaciones por perfil | YA CUBIERTO | Pieza 07, línea 352, encabezado literal; 28/28 líneas. PRIVADA y META conservan el bloque. |
| `partes/82-el-cajon-ordenado.md` · clasificación de apps por nivel de riesgo | YA CUBIERTO | Pieza 07, línea 396, encabezado literal; 48/48 líneas. PRIVADA y META conservan el bloque. |
| `partes/83-preguntas-de-la-fila.md` · preguntas frecuentes de uso | YA CUBIERTO | Pieza 07, línea 471, encabezado literal; 33/33 líneas. PRIVADA y META conservan el bloque. |
| `partes/84-glosario-de-la-cosecha.md` · glosario Shizuku/ADB | YA CUBIERTO | Pieza 07, línea 534, encabezado literal; 22/22 líneas. PRIVADA y META conservan el bloque. |

**Totales:** 12 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO-NO VERIFICABLE. No se usa FUSIONABLE para bloques ya incorporados íntegramente o con sustituciones editoriales que ya están vigentes.

## Desajuste plan/contenido

`00-LISTA-01-120.md` llama al bloque 73–84 «Sistemas y hardware» y planea Android por dentro, root/Shizuku, ADB, APK, contenedores, arquitecturas, almacenamiento, OOM, batería y redes. Los ficheros reales son otra serie: SAF y JSON (73–74), Shizuku (75–79), consejos por edad/perfil (80–81), organización por riesgos (82), preguntas (83) y glosario (84). No se infirió identidad temática del plan. La publicación vigente 05 cubre 73–74 y la publicación vigente 07 cubre 75–84. Se observan, además, inconsistencias previas del plan en otros bloques en los informes de lotes 3–5; aquí queda documentado el desajuste concreto del lote 6.

## Restauraciones y datos sustituidos

No hay unidad restaurable única: las doce están cubiertas. No se creó borrador ni se modificó `publicaciones/`; no se añadieron afirmaciones de actualidad ni se precisó revalidar datos web para redactar. Los datos de ejemplo obsoletos de 74, 75, 76, 77 y 78 ya fueron sustituidos en la pieza vigente por sus mediciones más recientes y fechadas, como se detalla en la tabla. En particular, el censo de 1.273 repositorios / 42 muertos / 234 sin licencia de la unidad 78 sigue explícitamente rotulado como medición del 31-oct, no como recuento actual. No se trasladan esos valores viejos a un borrador.

## Cierre de control

- `wc -m taller-informes/restauradas-fase2-lote6-2026-12-31.md`: 7.086 caracteres.
- Filas de clasificación: 12.
- Variantes revisadas: 05 pública/PRIVADA/META y 07 pública/PRIVADA/META; la META 05 no trae la unidad 74.
- Borradores: 0; validador: no aplica.
- `git diff --check`: limpio antes del commit.
- `git diff --quiet -- publicaciones`: confirmado: salida 0; no se editó ninguna publicación.
- Siguiente lote sugerido: `partes/85–96`, verificando primero el contenido real frente al plan.
