# Cotejo de restauraciones · Fase 2, lote 4

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`. HEAD inicial `473947e11d73e00eae8fe6b3289a5c706434c879`, confirmado igual en `origin` (GitHub) y `gitlab`. Este commit es local; no se hizo push.

## Método y alcance

Se leyeron íntegramente los doce ficheros existentes `partes/49-*.md` a `partes/60-*.md`, atendiendo al contenido real de sus cabeceras y secciones. Se cotejó cada unidad con el bloque del mismo encabezado en `publicaciones/05-fundamentos.md` y se revisaron también las variantes `-PRIVADA.md` y `-META.md`. La comparación reproducible de líneas no vacías, ignorando el separador Markdown `---`, da coincidencia integral de las 12 fuentes con su bloque en la publicación base. Las variantes privadas y META conservan las mismas unidades, con adaptación editorial puntual.

El plan `00-LISTA-01-120.md` no describe el contenido actual de estos archivos: las fuentes reales empiezan con documentación (49), algoritmo (50), API (51) y continúan hasta procesos/hilos (59) y almacenamiento/permisos (60). No se clasificó por el título planeado ni por el número aislado.

## Clasificación unidad por unidad

| Unidad real | Clasificación | Evidencia verificable |
|---|---|---|
| `partes/49-estudiar-documentacion.md` | YA CUBIERTO | `publicaciones/05-fundamentos.md`, encabezado literal «La Bandita 49 · Cómo estudiar documentación ajena» (línea 36); 39 líneas no vacías coinciden integralmente. |
| `partes/50-que-es-un-algoritmo.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 50 · Qué es un algoritmo (sin matemáticas)» (línea 98); 36 líneas coinciden integralmente. |
| `partes/51-que-es-una-api.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 51 · Qué es una API, con ejemplos del mundo real» (línea 158); 43 líneas coinciden integralmente. |
| `partes/52-que-es-una-base-de-datos.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 52 · Qué es una base de datos y por qué importa» (línea 225); 41 líneas coinciden integralmente. |
| `partes/53-que-es-un-servidor.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 53 · Qué es un servidor (y por qué a veces se cae)» (línea 290); 44 líneas coinciden integralmente. |
| `partes/54-segundo-plano.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 54 · Qué es trabajar en segundo plano (y por qué a veces no termina)» (línea 358); 40 líneas coinciden integralmente. |
| `partes/55-memoria-ram.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 55 · Qué es la memoria RAM y por qué se cierra una app» (línea 421); 42 líneas coinciden integralmente. |
| `partes/56-leer-un-log.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 56 · Cómo leer un log sin ser programador» (línea 489); 48 líneas coinciden integralmente. |
| `partes/57-que-es-un-hash.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 57 · Qué es un hash y para qué sirve» (línea 562); 35 líneas coinciden integralmente. |
| `partes/58-llaves-publicas-y-privadas.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 58 · Llaves públicas y privadas (la criptografía, en claro)» (línea 623); 34 líneas coinciden integralmente. |
| `partes/59-procesos-e-hilos.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 59 · Procesos e hilos: por qué una app “se congela”» (línea 682); 37 líneas coinciden integralmente. |
| `partes/60-almacenamiento-y-permisos.md` | YA CUBIERTO | Pieza 05, encabezado literal «La Bandita 60 · Almacenamiento y permisos de archivos» (línea 743); 44 líneas coinciden integralmente. |

**Totales:** 12 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO/NO VERIFICABLE.

## Restauraciones y verificación

No se crearon borradores: las doce unidades están integradas íntegramente en la publicación vigente 05. No hay información nueva que validar ni datos que retirar de un borrador. Por tanto, no se ejecutó `validar_publicacion.py`; ficheros validados: ninguno (no aplica). Caracteres, estado VERDE/VENTANA/ROJO y notas de fuentes recientes por restauración: no aplican. No se actualizaron ni se volvieron a afirmar datos perecederos de las fuentes en esta fase.

## Candidatas a fusión para Fase 3

Ninguna. Cada bloque ya está incorporado en la pieza 05, así que una fusión duplicaría contenido. Las diferencias editoriales puntuales de las variantes META/PRIVADA no dejan unidades únicas sin cubrir.

## Siguiente lote sugerido

Cotejar `partes/61–72` por orden de archivo, sujeto a confirmar su contenido real. El plan no es fuente suficiente para anticipar el tema: este lote ya mostró el desajuste entre los títulos previstos y las unidades realmente presentes.

## Cierre de control

- Clasificación: 12 filas; conteos: 12 / 0 / 0 / 0.
- Borradores: 0; `validar_publicacion.py`: no aplica, cero archivos.
- `publicaciones/` quedó intacta; el informe es el único archivo cambiado antes del commit.
- `wc -m taller-informes/restauradas-fase2-lote4-2026-12-31.md` → 5.096 caracteres; `grep -c '^| `partes/'` → 12 filas; `grep -c '^## '` → 6 secciones principales.
