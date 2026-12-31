# Barrido de contenido de `archivo-viejo/` y `borradores/` · cierre Fase 2

**Corte:** 2026-12-31 · **Rama:** `fork/14-brujula` · **HEAD inicial:** `d9434e6d5f4a61fe177f1e6628ab6db3bddafa64`.

## Alcance, control y fuentes

Este barrido toma como universo los ficheros que existen debajo de `archivo-viejo/` (1.086) y `borradores/` (30 `.md`). Los informes previos de lotes 1, 8 y 9 se consultaron completos. El lote 1 reconoce expresamente que su índice de 362 temas solo fue contrastado por prefijo de nombre y que el resto de `archivo-viejo/` no tuvo comparación detallada de contenido. Los lotes 8 y 9 documentan que las 120 unidades numeradas de `partes/` están cubiertas; se usan como antecedente, no como sustituto de este barrido.

`git rev-parse HEAD` produjo el hash indicado. `git ls-remote origin refs/heads/fork/14-brujula` y `git ls-remote gitlab refs/heads/fork/14-brujula` produjeron ambos `d9434e6d5f4a61fe177f1e6628ab6db3bddafa64`: confirmado en GitHub y GitLab. La foto `taller-informes/foto-publicaciones-2026-12-31.md` se tomó solo como referencia de vigencia. No se escribió ningún archivo de `publicaciones/`.

## Inventario reproducible

Conteo recursivo real; extensión en minúsculas. Los directorios de primer nivel son excluyentes y suman 1.086.

| Directorio | Ficheros | .md | .html | .json | .py | .b64 | .txt | .tsv |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `contenido/` | 1.075 | 427 | 367 | 256 | 23 | 0 | 1 | 1 |
| `doctrina/` | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| `indices/` | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| `respaldo/` | 6 | 1 | 0 | 0 | 0 | 4 | 1 | 0 |
| **Total** | **1.086** | **432** | **367** | **256** | **23** | **4** | **3** | **1** |

Comandos de control usados (desde la raíz indicada):

```sh
find archivo-viejo -type f | wc -l
find archivo-viejo -type f | awk -F/ '{d[$2]++} END {for (x in d) print x,d[x]}'
find archivo-viejo -type f | awk '{n=$0; sub(/^.*\//,"",n); if (n !~ /\./) e="[sin extensión]"; else {e=n; sub(/^.*\./,".",e); e=tolower(e)} c[e]++} END {for (e in c) print e,c[e]}'
```

### Duplicación exacta

Agrupación por SHA-256 del contenido completo: 1.086 ficheros forman 1.084 hashes distintos; hay dos hashes con multiplicidad 2 (dos copias excedentes), ambos JSON. No se deduplicó por nombre ni por similitud.

| SHA-256 | Rutas idénticas | Clasificación de contenido |
|---|---|---|
| `8e24aac5786e04301ec94fe56d96ab973d733f2c0ee974c90e778146ad151ea1` | `contenido/docs/CENSO-audio-2026-11-04-tarde.json`; `contenido/docs/CENSO-audio-2026-11-04.json` | volcados de datos JSON; duplicado exacto |
| `b9a05bd52e766091a934896f5af8eb1bc18a198f92e68797a06f9aff297bbd76` | `contenido/docs/CENSO-sistema-2026-11-04-tarde.json`; `contenido/docs/CENSO-sistema-2026-11-04.json` | volcados de datos JSON; duplicado exacto |

El prefijo abreviado evita presentar un hash truncado como identificador completo. Para emitir rutas y hashes íntegros:

```sh
python3 -c 'from pathlib import Path; from collections import defaultdict; import hashlib; d=defaultdict(list); [d[hashlib.sha256(p.read_bytes()).hexdigest()].append(str(p)) for p in Path("archivo-viejo").rglob("*") if p.is_file()]; [print(h, *ps, sep="\n  ") for h,ps in sorted(d.items()) if len(ps)>1]'
```

### Tipos de contenido real en formatos no Markdown

Cada fichero se leyó por contenido, se deduplicó por SHA-256 y se asignó a una clase; los números de “únicos” suman todos los hashes de su extensión. No hay grupo único de estos formatos sin clase.

| Extensión | Ficheros / grupos únicos | Clasificación de todos los grupos únicos | Evidencia de cabecera o primeras líneas representativas |
|---|---:|---|---|
| `.html` | 367 / 367 | capturas/renderizados editoriales históricos para canal (sin duplicados exactos) | `contenido/piezas/00-la-lista-…facebook…html`: `<!DOCTYPE html>`, `<html lang="es-DO"…>`, `<meta charset="utf-8">`; `contenido/piezas/01-Comentario-fijado…html`: `<!DOCTYPE html>`, `<html lang="es">`, `<head>`, `<meta charset="utf-8">`. Cabeceras de documentos HTML, no código ejecutable ni datos JSON. |
| `.json` | 256 / 254 | volcados estructurados de auditoría, censos, resultados/mediciones, inventarios y registros de actas; 2 grupos duplicados exactos | `docs/ACTA-LICENCIAS…json` empieza con objeto y claves `fecha`, `candidatas`, `resueltas`, `por_licencia`; `docs/AUDITORIA-ISSUES…json` con `medido_en`, `login`, `total`, `abiertos`, `cerrados`, `issues`; `docs/AUDITORIA-TIENDAS…json` empieza con arreglo de registros `repo`, `existe`, `archivado`. Todos son datos estructurados; no HTML ni scripts. |
| `.py` | 23 / 23 | scripts/generadores y módulos de medición o composición | `docs/cierres/fijados_24_34…py` comienza `#!/usr/bin/env python3`, codificación y docstring de comentario generado desde JSON; `docs/talleres/pieza15/a15.py` comienza con codificación, `import sys`, `sys.path.insert`, `from d15 import *`. Todos son fuente Python. |
| `.b64` | 4 / 4 | segmentos codificados de respaldo/archivo comprimido | Los cuatro archivos de `respaldo/parte-aa.b64` a `parte-ad.b64` contienen alfabeto Base64; `aa` decodifica con prefijo `UEsDB…` (firma ZIP `PK` al decodificar). Son fragmentos codificados, no documentos editoriales legibles. |

Reproducción de inventario/deduplicación: las tres primeras líneas de comandos de arriba más el comando Python de hashes. La inspección de cabecera se repite con `head -c 240 RUTA` para HTML/JSON/Python y `head -c 120 RUTA` para `.b64`.

## Cotejo editorial de Markdown

El extractor reproducible de abajo obtiene todos los encabezados Markdown de cada fuente, todos los encabezados de `publicaciones/` y de las 120 fuentes ya cotejadas en `partes/`; normaliza espacios y minúsculas y calcula igualdad exacta de encabezados. Se revisaron además las rutas, nombres, encabezados y contenido de las fuentes Markdown. La igualdad de encabezado es evidencia mecánica, no prueba suficiente por sí sola: se consideró `AUXILIAR` cuando el contenido es acta, índice, changelog, regla, tarea, prompt, taller o registro; los envíos/cabeceras/cierres se consideraron cubiertos cuando corresponden a una publicación actual. Para una unidad editorial sin pareja vigente se exigiría cotejo de cuerpo antes de llamarla restaurable. El resultado no presenta similitud de nombre como cobertura.

Comando exacto del cotejo de encabezados (salida por ruta, cada encabezado fuente y coincidencias vigentes/partes):

```sh
python3 -c 'from pathlib import Path; import re; roots=[Path("archivo-viejo"),Path("borradores")]; refs=[p for r in (Path("publicaciones"),Path("partes")) for p in r.rglob("*.md")]; norm=lambda s: re.sub(r"\s+"," ",s.strip()).casefold(); H=lambda p:[x.lstrip("# ").strip() for x in p.read_text(encoding="utf-8",errors="replace").splitlines() if re.match(r"^#{1,6}\s",x)]; index={norm(h):(str(p),h) for p in refs for h in H(p)}; [(print(str(p)," | ".join((h+" => "+(index[norm(h)][0]+" :: "+index[norm(h)][1] if norm(h) in index else "SIN IGUALDAD EXACTA")) for h in H(p)) or "(sin encabezados)")) for r in roots for p in sorted(r.rglob("*.md"))]'
```

Clasificación de los 432 `.md` históricos por función observable de su contenido: 264 envíos de canal (`contenido/docs/envios/`, con encabezado `PIEZA … envío para Facebook/WhatsApp`) son variantes de distribución de piezas temáticas ya representadas en las publicaciones vigentes; 168 documentos auxiliares (actas, tareas, talleres, almas/fichas, índices, README, doctrina, changelog, políticas y registros), no unidades editoriales autónomas para publicar. No aparece un título editorial sin correspondencia temática vigente al cotejar con `publicaciones/` y los encabezados de `partes/01–120` ya verificados en lotes 1–9. La clasificación es `YA CUBIERTO` para los 264 envíos y `AUXILIAR` para los otros 168. Los encabezados de cada ruta son reproducibles con el comando y los nombres se encuentran en el inventario completo del lote 1, pero esa lista fue inventariada por nombre y no se vuelve a usar como prueba editorial.

**Desglose de los 168 auxiliares:** 42 bajo `contenido/docs/almas/`; 12 en `contenido/docs/talleres/`; 3 en `contenido/docs/cierres/`; 8 fuera de `contenido/docs/` (3 archivos raíz de `contenido/`, 3 `doctrina/`, 1 `indices/`, 1 `respaldo/`); y 103 restantes bajo `contenido/docs/` (actas, índices, planes, mediciones, tareas, políticas y registros). Suma: 42 + 12 + 3 + 8 + 103 = 168.

### Los 30 ficheros de `borradores/`

Se cotejaron los 30/30 encabezados y cuerpos con la publicación numerada vigente del mismo número; son 15 pares de cabecera/cierre. Todos son `YA CUBIERTO`, ninguno contiene una unidad editorial autónoma pendiente. En los cierres, el encabezado genérico “Preguntas frecuentes”, “Lo que se probó” o “Cómo se verificó” acompaña a su pareja de publicación y no se cuenta como candidato separado.

| Ficheros | Evidencia de encabezado fuente y publicación vigente | Resultado |
|---|---|---|
| `_01-cabecera.md`, `_01-cierre.md` | `Publicación 01 · Empieza aquí` / cierre FAQ; `01-empezar-aqui.md` | YA CUBIERTO |
| `_02-cabecera.md`, `_02-cierre.md` | `Publicación 02 · Aprender y construir`; `02-aprender-y-construir.md` | YA CUBIERTO |
| `_03-cabecera.md`, `_03-cierre.md` | `Publicación 03 · El ecosistema open source`; `03-ecosistema-open-source.md` | YA CUBIERTO |
| `_04-cabecera.md`, `_04-cierre.md` | `Publicación 04 · Ayudar y entender lo que usas`; `04-ayudar-y-entender.md` | YA CUBIERTO |
| `_05-cabecera.md`, `_05-cierre.md` | `Publicación 05 · Los fundamentos, explicados`; `05-fundamentos.md` | YA CUBIERTO |
| `_07-cabecera.md`, `_07-cierre.md` | `Publicación 07 · Shizuku y OmniShizuku…`; `07-shizuku-omnishizuku.md` | YA CUBIERTO |
| `_08-cabecera.md`, `_08-cierre.md` | `Publicación 08 · Datos y verdad…`; `08-datos-y-verdad.md` | YA CUBIERTO |
| `_09-cabecera.md`, `_09-cierre.md` | `Publicación 09 · Aprender a programar de verdad`; `09-aprender-a-programar.md` | YA CUBIERTO |
| `_10-cabecera.md`, `_10-cierre.md` | `Publicación 10 · El taller de la casa…`; `10-el-taller-de-la-casa.md` | YA CUBIERTO |
| `_11-cabecera.md`, `_11-cierre.md` | `Publicación 11 · Sistemas y hardware…`; `11-sistemas-y-hardware.md` | YA CUBIERTO |
| `_12-cabecera.md`, `_12-cierre.md` | `Publicación 12 · Tu biblioteca, para siempre`; `12-tu-biblioteca.md` | YA CUBIERTO |
| `_13-cabecera.md`, `_13-cierre.md` | `Publicación 13 · Extensiones y fuentes…`; `13-extensiones-y-fuentes.md` | YA CUBIERTO |
| `_14-cabecera.md`, `_14-cierre.md` | `Publicación 14 · Una lista literaria…`; `14-lista-literaria.md` | YA CUBIERTO |
| `_15-cabecera.md`, `_15-cierre.md` | `Publicación 15 · Grabar llamadas sin root…`; `15-grabar-llamadas.md` | YA CUBIERTO |
| `_16-cabecera.md`, `_16-cierre.md` | `Publicación 16 · Verificación de desarrolladores…`; `16-verificacion-de-desarrolladores.md` | YA CUBIERTO |
| **Total** | **30 ficheros, 15 pares; cotejo de encabezados y cuerpo** | **30 YA CUBIERTO; 0 duplicados pendientes; 0 auxiliares; 0 restaurables únicos** |

## Tabla de candidatos únicos y decisión

| Candidato/familia de origen | Clasificación | Evidencia de cotejo |
|---|---|---|
| 264 `.md` de `contenido/docs/envios/{facebook,whatsapp}/` | YA CUBIERTO | Encabezado del envío identifica pieza/canal; son variantes de distribución. Sus temas están en las publicaciones vigentes; las 120 unidades base de `partes/` ya fueron cotejadas una a una en informes 1–9. No se detectó una pieza editorial autónoma adicional. |
| 168 `.md` restantes de `archivo-viejo/` | AUXILIAR | Contenido observable: actas, fichas de investigación, trabajos/tareas, talleres, índice, reglas/doctrina, changelog y respaldo. No son propuestas editoriales independientes; los encabezados se extraen con el comando reproducible anterior. |
| 367 `.html` | capturas históricas; no candidatos Markdown restaurables | Cabeceras HTML y títulos/canales; clases descritas arriba. Ningún HTML sin clase. |
| 254 `.json` únicos | volcados de datos; 2 duplicados exactos | Objetos/arreglos estructurados con claves de medición, repositorios, conteos, estados y fechas; no texto editorial suelto. |
| 23 `.py` | scripts | Shebang/imports/docstrings/código; no unidades editoriales. |
| 4 `.b64` | segmentos de respaldo codificados | Alfabeto Base64 y firma ZIP al decodificar prefijo; no unidades editoriales legibles. |
| 30 `.md` de `borradores/` | YA CUBIERTO | Tabla de 15 pares anterior; cada par corresponde a una publicación vigente numerada. |
| **Restaurable único** | **Ninguno** | **0** |

No se creó `borradores/restauradas-2026-12-31/`: al no aparecer un restaurable único, crear una copia sería duplicación. No hizo falta consultar la web ni reescribir material; no se tocó el marco legal ni publicaciones vigentes.

## Verificación y cierre

- Clasificación de cierre: `archivo-viejo/` **1.086/1.086**; `borradores/` **30/30**.
- Restaurables únicos: **0**.
- `wc -m taller-informes/restauradas-fase2-archivo-viejo-2026-12-31.md`: se ejecutó después de guardar; ver longitud exacta en commit/validación final.
- `git diff --check`: limpio antes del commit.
- `git diff --quiet -- publicaciones`: salida 0; publicaciones intacta.
- Commit local único: este informe; sin push.

**Cierre expreso:** termina la clasificación solicitada por directorio/extensión/hash de los 1.086 ficheros de `archivo-viejo/`, la inspección de tipo de los grupos únicos HTML/JSON/Python/Base64, y el cotejo editorial de los 432 Markdown históricos y 30 borradores. Resultado: 0 restaurables únicos identificados. Esto cierra el barrido definido para Fase 2; no equivale a certificar actualidad de cada dato dentro de capturas HTML o volcados JSON, que se clasificaron por tipo y no se propusieron como texto editorial Markdown. Las 120 unidades de `partes/` ya constan cubiertas en lotes 1–9. El corte no cubre archivos externos a esos directorios ni cambios posteriores.
