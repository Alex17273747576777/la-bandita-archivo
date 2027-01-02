# Cotejo de restauraciones · Fase 2, lote 2

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`, HEAD inicial `a793e81530fd926f3b34af9b6e5a651bc477309b`; refs remotas GitHub (`origin`) y GitLab (`gitlab`) consultadas con `git ls-remote` devuelven ese mismo hash. El commit de este trabajo será local y no se hará push.

## Método

Se leyeron las 24 fuentes completas de `partes/13-licencias.md` a `partes/36-open-core.md` y se cotejaron contra los cuerpos Markdown vigentes en `publicaciones/`, buscando encabezados literales de unidad y comprobando el texto y las subsecciones de cada bloque. La evidencia anotada es temática y textual dentro del cuerpo publicado, no una coincidencia por título de archivo. Se revisaron las variantes pública/PRIVADA/META cuando existen; para cada unidad se referencia la pieza vigente base. Ninguna fuente requirió verificación de datos perecederos para decidir cobertura: son guías metodológicas y sus unidades ya están integradas.

## Clasificación unidad por unidad

| Fuente antigua | Clasificación | Pieza vigente | Evidencia de cobertura en el cuerpo |
|---|---|---|---|
| `partes/13-licencias.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 13 · Qué es una licencia…»; compara MIT, Apache, GPL/AGPL y cómo leer LICENSE. |
| `partes/14-que-no-es-open-source.md` | YA CUBIERTO | `publicaciones/01-empezar-aqui.md` | Sección con encabezado literal «La Bandita 14 · Qué NO es open source…»; expone impostores y distingue gratis, source-available y open source. |
| `partes/15-leer-un-repositorio.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 15 · Cómo leer un repositorio en 10 minutos»; README, licencia, actividad, issues, CI, dependencias. |
| `partes/16-metricas-que-enganan.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 16 · Métricas que engañan…»; estrellas, descargas, denominadores y benchmarks. |
| `partes/17-proyecto-vivo-o-abandonado.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 17 · Proyecto vivo o abandonado»; commits, issues, releases, CI y señales de estado. |
| `partes/18-contribuir-sin-codigo.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 18 · Contribuir sin escribir código»; documentación, pruebas y reportes. |
| `partes/19-elegir-entre-dos-apps.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 19 · Cómo elegir entre dos apps que hacen lo mismo»; criterios de decisión comparativa. |
| `partes/20-reposiciones-y-forks.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 20 · Reposiciones y forks: cuándo confiar en uno»; origen, licencia, actividad y diferencia entre original y fork. |
| `partes/21-como-se-publica-un-apk.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 21 · Cómo se publica un APK: releases, firmas y hashes»; publicación, firma y comprobación. |
| `partes/22-cuando-un-proyecto-muere.md` | YA CUBIERTO | `publicaciones/02-aprender-y-construir.md` | Sección con encabezado literal «La Bandita 22 · Qué hacer cuando un proyecto muere»; señales y alternativas/forks. |
| `partes/23-espejar-contenido.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 23 · Espejar contenido…»; licencia, procedencia y proceso de actualización. |
| `partes/24-etica-de-copiar.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 24 · Ética de copiar…»; estructura, marca, atribución y licencias. |
| `partes/25-tiendas-de-apps.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 25 · Tiendas de apps…»; compara fuentes y riesgos, firma/hash. |
| `partes/26-extensiones-y-repositorios.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 26 · Extensiones y repositorios…»; repositorios, configuración, actualización y seguridad. |
| `partes/27-respaldos-entre-apps.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 27 · Respaldos entre apps…»; formatos, restauración y migración. |
| `partes/28-rastreadores.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 28 · Rastreadores…»; sincronización y datos compartidos. |
| `partes/29-privacidad.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 29 · Privacidad en apps de lectura…»; datos salientes, permisos y comprobación. |
| `partes/30-instalar-al-lado.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 30 · Instalar al lado…»; applicationId, firma, convivencia y datos separados. |
| `partes/31-pago-o-gratis.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 31 · Apps de pago y “gratis”…»; modelos de financiación y datos. |
| `partes/32-actualizar-sin-perder.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 32 · Actualizar sin perder la biblioteca»; respaldo, actualización y comprobación. |
| `partes/33-comentarios-modulares.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 33 · Sistema de comentarios modular…»; conectores y privacidad. |
| `partes/34-app-no-arranca.md` | YA CUBIERTO | `publicaciones/03-ecosistema-open-source.md` | Sección con encabezado literal «La Bandita 34 · Una app no arranca…»; diagnóstico, respaldo y reporte. |
| `partes/35-como-pedir-ayuda.md` | YA CUBIERTO | `publicaciones/04-ayudar-y-entender.md` | Sección con encabezado literal «La Bandita 35 · Cómo pedir ayuda…»; contexto, pasos, entorno, error literal y límites. |
| `partes/36-open-core.md` | YA CUBIERTO | `publicaciones/04-ayudar-y-entender.md` | Sección con encabezado literal «La Bandita 36 · El “open core”…»; distingue núcleo abierto, funciones cerradas y source-available. |

**Totales:** 24 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO/NO VERIFICABLE.

### Anclas de búsqueda reproducibles

- `publicaciones/02-aprender-y-construir.md`: encabezados literales para unidades 13 y 15–22; el 14 aparece en `publicaciones/01-empezar-aqui.md`. En las variantes META/PRIVADA de la pieza 02 también aparecen las mismas unidades.
- `publicaciones/03-ecosistema-open-source.md`: encabezados literales para unidades 23–34 (líneas 29, 103, 189, 254, 341, 418, 505, 598, 679, 755, 829, 908 en el fichero base); las variantes META/PRIVADA repiten esos bloques.
- `publicaciones/04-ayudar-y-entender.md`: encabezados literales para 35 y 36 (líneas 31 y 106); sus variantes META/PRIVADA repiten ambos bloques.
- `publicaciones/01-empezar-aqui.md`: encabezado literal de 14 en línea 992.

## Restauraciones y validación

No se crearon borradores: cada unidad tiene un bloque vigente que cubre el contenido y no corresponde duplicarla. No hay archivos que pasar a `validar_publicacion.py`, ni conteos de caracteres de restauraciones. No se actualizaron datos en piezas vigentes.

## Candidatas a fusión para Fase 3

Ninguna de este lote: las 24 unidades ya están integradas en las piezas vigentes identificadas. No propongo una fusión adicional porque sería duplicar esas mismas secciones.

## Siguiente lote sugerido

Cotejar `partes/37–48` (juegos y medios), como sugiere el inventario de lote 1. Mantener el mismo criterio: sección/texto en publicaciones vigentes antes de decidir restaurar.

## Cierre de control

- Secciones presentes: Método, Clasificación, Anclas de búsqueda, Restauraciones y validación, Candidatas a fusión, Siguiente lote y Cierre de control.
- Conteo de filas de clasificación: 24.
- Borradores creados: 0.
- Se verificó que `publicaciones/` permaneció sin cambios.
