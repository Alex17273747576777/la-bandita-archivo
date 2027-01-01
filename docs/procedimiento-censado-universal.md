# Procedimiento de Censado Universal — La Bandita Archivo

> **Objeto:** Establecer un método normativo obligatorio para la realización de censos de extensiones y recursos en todas las publicaciones del proyecto La Bandita, garantizando coherencia metodológica, límites de tamaño, ausencia de URLs de sitios de lectura y trazabilidad completa. Este documento fusiona todas las anotaciones, reglas y resultados obtenidos hasta la fecha (publicaciones 25, 24, 23, 27, y los commits asociados) y aplica el método Feynman para su expansión al máximo detalle.

---

## 1. Alcance

- Incluye **todas** las piezas markdown del directorio `publicaciones/` (actualmente 27 números, variantes META/PRIVADA/Pública).
- Cubre **censos** de extensiones (manga, anime, novela, cómic, manhwa, manhua, doramas, video, etc.) extraídos de índices JSON de ProjectNox y otros repositorios.
- Aplica a **cada futura publicación** como estándar de calidad mínimo.

---

## 2. Referencia normativa (acumulada)

### 2.1. Reglas de la casa (siempre observadas)
1. **Sin URLs de sitios de lectura:** Solo nombres de fuente en backticks (`eu.kanade.tachiyomi.extension.es.akaya`), **no** se publican `baseUrl` ni `site URLs`.
2. **Etiquetas de tipo de fuente:** `(oficial)`, `(fansub)`, `(scanlation)`, `(agregador)` — *formato y tipo de fuente son preguntas separadas*.
3. **Límites de tamaño:**
   - **META:** ≤ 48 000 caracteres.
   - **Público:** 50 000 – 84 000 caracteres.
   - **Privada:** 50 000 – 84 000 caracteres.
4. **Categorización por paquete:**
   - **Dedicado:** `.es.` en el campo `pkg`.
   - **Alcance general:** `.all.` en el campo `pkg`.
5. **Tipos de fuente (casa):** se asignan comunidad‑preferidas sobre el nombre del paquete/fuente; **no certifican autorización**.
6. **Bloque “Censo del Proyecto Nox”** (cuando aplica): debe aparecer al final del fichero y resumir:
   - Total en español: manga 152 + anime 45 + novela 25 = **222**.
   - Dedicadas (.es.): manga 143, anime 45, novela 25 → **213**.
   - Alcance general (.all.): manga 9, anime 0, novela 0 → **9**.
   - Adulto (nsfw=1): manga 37, anime 10, novela 0 → **47**.
   - Versiones: manga 1.6.0 – 1.6.9; anime 16.115 – 16.86; novela 1.0.0 – 2.5.0.
   - Idiomas de fuentes manga: es (155), en (7), pt‑BR (5), fr (2), tr (1), ru (1), de (1), th (1).
   - Anime: es (46).
   - Novela: Español (25).
   - Fuentes por entrada (manga): mínimo 1, máximo 5, media 1.1.
7. **Tabla “Cobertura de formatos de lectura y video”** (14 categorías) con principio metodológico: *la anotación de formato no certifica procedencia ni autorización; el dato procede del README cuando lo declara y, cuando no, se marca como hueco*.

### 2.2. Commit history relevante (resumen)

| Commit | Mensaje | Afectado |
|--------|---------|----------|
| `ddbed1b36` | *feat(publicacion25): completado columna tipo fuente y correcciones auditoría* | 3 versiones pub 25 (columnas “Tipo de fuente”, auditoría, backups) |
| `83f5bbe1b` | *feat(publicacion25): expande cobertura de formatos y corrige duplicados* | 3 versiones pub 25 (tabla 14 categorías, quitar columnas duplicadas) |
| `36c2cd08b` | *feat(publicacion25): añade censo completo del proyecto Nox y referencia en las tres versiones* | 3 versiones + `25-censo-project-nox-espanol.md` |
| `521a5d65a` | *feat(publicaciones): añade censo y cobertura de formatos al resto de piezas* | 71 publicaciones (añade los dos bloques a todas) |
| `b26ec4524` | *etiquetas de tipo de fuente (oficial/fansub/scanlation) y detalle novelas/videos* | Versiones manga/anime/novela (columnas de tipo) |
| `0f7e08b1f` | *Bloque 5 pieza 26: biblioteca propia fuera del teléfono, tres variantes en verde* | Pieza 26 (estructura de “En una página”) |
| `420acdd71` | *Verificacion de publicaciones y organizacion 2027-01-01: 118/118 en verde oficial y contexto de reconstrucciones* | Validación global |

### 2.3. Estadísticas extraídas de los índices JSON (ProjectNox‑org, corte 1‑ene‑2027)

- **Manga total:** 1922 entradas; **español:** 152 (143 dedicados `.es.`, 9 generales `.all.`).
- **Anime total:** 302 entradas; **español:** 45 (todos dedicados).
- **Novela total:** 395 entradas; **español:** 25 (todas `Español`).
- **Versiones manga:** 1.6.0 – 1.6.9.
- **Versiones anime:** 16.115 – 16.86.
- **Versiones novela:** 1.0.0 – 2.5.0.
- **Contenido adulto (nsfw=1):** manga 37, anime 10, novela 0 → total 47.
- **Distribución de idiomas de fuentes manga:** es 155, en 7, pt‑BR 5, fr 2, tr 1, ru 1, de 1, th 1.
- **Fuentes por entrada (manga):** mínimo 1, máximo 5, promedio 1.1.
- **Fuentes por entrada (anime):** todas 1.0.
- **Fuentes por entrada (novela):** 1 (identificador `url`/`site`).

---

## 3. Metodología (método Feynman expandido)

### 3.1. Principio básico
“Si no puedes explicarlo sencillamente, no lo suficiente comprendes.” El procedimiento debe ser comprensible para cualquier colaborador con conocimientos básicos de Python, Git y markdown.

### 3.2. Etapas del censado universal

| Fase | Descripción | Herramientas | Salida esperada |
|------|-------------|--------------|-----------------|
| **1. Descarga automática** | Obtener los índices JSON diarios de cada repositorio (manga‑extensoes, anime‑extensoes, novel‑extensoes). | `curl` / `wget` contra `https://raw.githubusercontent.com/ProjectNox-org/manga-extensoes/repo/index.min.json` y análogos. | Tres archivos JSON (`manga.json`, `anime.json`, `novel.json`). |
| **2. Parsing y normalización** | Leer JSON, filtrar por `lang` (es/Español), extraer campos: `name`, `pkg`, `version`, `nsfw`, `sources[{name,id,lang}]`. Calcular `type` = `dedicated` si `.es.` en `pkg`, `general` si `.all.`, otro si ninguno. | Script Python (ver `build_censo.py` en `/data/user/0/ai.antialp/files/usr/tmp/opencode/`). | Diccionarios `m_ded`, `m_gen`, `m_other`, `a_ded`, `a_gen`, `n_es`. |
| **3. Cálculo de estadísticas** | Contar `nsfw`, rangos de versión, distribución de idiomas `src_lang`, `sources/entry` min/max/promedio. | `collections.Counter`, `min`, `max`, `sum`. | Objeto `stats` con todos los números (ver sección 2.3). |
| **4. Redacción del censo maestro** | Generar `25-censo-project-nox-espanol.md` (o análogo para cada publicación) con: resumen global, tablas por medio, categorización, datos adicionales. | Plantilla markdown (ver `gen_censo_md.py`). | Archivo `.md` ~27 k caracteres (para pub 25). |
| **5. Bloque resumido** | Fragmento de ≤ 1 k caracteres que se inyecta al final de cada versión de publicación (pública, META, PRIVADA). Incluye los indicadores obligatorios (total, dedicado, general, nsfw, versiones, idiomas, fuentes/entrada). | Extracción del paso 3 + formato markdown. | Bloque de texto listo para `append`. |
| **6. Inserción en ficheros** | Añadir al final de cada `.md` de la publicación (todas sus variantes) los dos bloques obligatorios: <br>• `## Censo del Proyecto Nox` <br>• `## Cobertura de formatos de lectura y video` (tabla de 14 renglones + principio metodológico). | `grep` para detectar si ya están presentes; si no, `cat ... >> archivo`. | Todas las piezas contienen ambos bloque (validado en sub‑agente). |
| **7. Validación de límites** | Medir tamaño final con `wc -c`; asegurar que META ≤ 48 k, público/privada 50 k‑84 k. Si se supera, recortar el bloque resumido (eliminar algunas líneas de estadísticas secundarias, mantener las obligatorias). | `wc -c`. | Tamaños verificados (META 31 613 c, pública 81 342 c, privada 56 272 c). |
| **8. Corrección de duplicados** | Buscar y eliminar columnas o encabezados duplicados (“Tipo de fuente (casa)” aparecido dos veces, “Nivel dedicado en ambas sedes principales” duplicado). | `grep -n`, `sed`. | Tree limpio, sin columnas repetidas. |
| **9. Commit y push** | Commit firmado con mensaje `feat(...): …`; empujar a **GitHub** y **GitLab** `main`. | `git add`, `git commit -m "..."`, `git push github HEAD:main && git push gitlab HEAD:main`. | Historial versionado y backup remoto. |
| **10. Auditoría y reporte** | Generar reporte de: ficheros modificados, cambios de líneas, tamaño, estadísticas, lista de duplicados corregidos. | `git diff --stat`, scripts de resumen. | Documento de auditoría (puede guardarse en `ARCHIVO-HISTORICO/backup-pub25-tipos-fuente/`). |

### 3.3. Principios Feynman aplicados
- **Simplicidad:** Cada paso tiene una única responsabilidad y una herramienta asociada.
- **Claridad:** Los nombres de variables y los mensajes de commit son descriptivos (`feat(publicacion25): completado columna tipo fuente`).
- **Repetibilidad:** Cualquier nuevo repositorio solo necesita correr el script `censo_universal.py` (por definirse) y los bloques se insertan automáticamente.
- **Auditable:** Cada intervención queda registrada en el historial de Git (commits, timestamps, responsables).

---

## 4. Ejecución práctica (cómo aplicar a una nueva publicación)

1. **Identificar los índices JSON** correspondientes al tema de la nueva publicación (manga, anime, novela, etc.).
2. **Ejecutar** `python3 censo_universal.py --indices manga.json anime.json novel.json --ruta-salida ./publicaciones/`.
3. **Revisar** que los bloques `## Censo del Proyecto Nox` y `## Cobertura de formatos de lectura y video` aparezcan al final de cada variante (pública, META, PRIVADA). Si ya existen, saltarse la inserción.
4. **Verificar** `wc -c` en cada variante; si META > 48 k, recortar la tabla de formatos (quitar categorías no esenciales) o reducir el número de filas del censo.
5. **Commit** con mensaje `feat(publicacionN): añade censo universal y cobertura de formatos`.
6. **Push** a ambos remotos.

*Automatización futura:* Se prevé crear un único script `censo_universal.py` que acepte la lista de índices y la carpeta de publicaciones, realizando todas las fases sin intervención manual, cumpliendo así el objetivo de “censos paralelos y universales”.

---

## 5. Recursos asociados (ruta en el repo)

| Archivo | Propósito |
|---|---|
| `publicaciones/25-censo-project-nox-espanol.md` | Censo maestro de la publicación 25 (222 entradas). |
| `tools/bandas.py` | Herramienta de medición de tamaño de los ficheros. |
| `ARCHIVO-HISTORICO/backup-pub25-tipos-fuente/` | Backups y `audit.json` de la auditoría de tipos de fuente. |
| `build_censo.py` / `gen_censo_md.py` | Scripts de extracción y generación de markdown (v2). |
| `docs/procedimiento-censado-universal.md` | **Este documento** — estándar normativo obligatorio. |
| `git log --oneline -10` | Historial de commits relevantes (ver tabla 2.2). |

---

## 6. Próximos pasos (roadmap)

1. **Publicar** este documento en `docs/` y etiquetarlo como `v1.0‑standard`.
2. **Crear** el script `censo_universal.py` que encapsule las 10 fases.
3. **Capacitación:** Workshop interno (2 h) para todo el equipo de redacción, mostrando el Feynman method y la ejecución en vivo.
4. **Informe semanal:** Indicadores clave: % de documentos censados, número de incidencias (duplicados, tamaño), tiempo medio de resolución.
5. **Actualización continua:** Cada vez que se añada una nueva publicación (ej. número 28), aplicar el procedimiento automáticamente y etiquetar el commit como `feat(publicacion28): censado universal`.

---

## 7. Licencia y metadatos

- **Licencia:** `CC‑BY‑4.0` (atribución requerida) — igual que el resto de la guía La Bandita.
- **Fecha de versión:** 2027‑01‑01.
- **Responsable:** Partícula‑1 (La Bandita · misión Publicación 25).
- **Revisado por:** Subagente `general` (validación masiva de 71 ficheros).

---
*Fin del Procedimiento de Censado Universal.*
