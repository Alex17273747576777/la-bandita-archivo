# Esquema del Mega-Documento Censado Unificado (v1.0)

> **Objeto:** Estructura oficial del documento único que integrará toda la
> base de conocimiento del proyecto La Bandita (publicaciones, reglas,
> censos, commits, repositorios GitHub/GitLab, auditorías, diagramas y
> decisiones), con el procedimiento de censado universal y el método
> Feynman. Actualizado el 2027-01-01 desde el borrador `ac36f927d` con la
> evidencia de las misiones de ese día (verificación del chat anterior,
> limpieza Nox, censo fase 1 y mapeo de remotos).

---

## 0. Portada y metadatos del documento

| Campo | Valor |
|---|---|
| Título | Mega-Documento Censado Unificado — La Bandita Archivo |
| Versión | v1.0 |
| Fecha de creación | 2027-01-01 |
| Última actualización | 2027-01-01 (Paso 3 del Mega-Censo) |
| Responsable | Manager Jarvis (sesión verificada en uso; sin agentes externos disponibles el 2027-01-01) |
| Estado | Esquema operativo listo para completarse en fases (el mega-documento se consolida en el Paso 4) |
| Licencia | CC-BY-4.0 |
| Checksum SHA-256 | *(se genera sobre el mega-documento consolidado en el Paso 4 y se registra en `SHA256SUMS` del repo)* |

---

## 1. Tabla de contenido automática

*(Se rellena al cerrar el mega-documento con los índices temático,
alfabético y de palabras clave. Este esquema ya declara todos los
capítulos y apéndices.)*

---

## 2. Glosario de términos y acrónimos

*(Definiciones trazables de cada término técnico y acrónimo usado,
con fuente: norma interna o documento fuente. Semilla obligatoria:
Censo Nox, tipo de fuente (oficial/fansub/scanlation/agregador),
dedicada .es. vs alcance general .all., META/PRIVADA/pública,
pasada individual, MR/PR, KPI, SHA-256.)*

---

## 3. Ámbito y marco normativo

### 3.1. Reglas de la casa (vigentes)

1. Sin URLs de sitios de lectura: solo nombres de fuente en backticks.
2. Etiquetas tipo fuente: (oficial), (fansub), (scanlation), (agregador).
3. Límites de tamaño: META ≤48k; pública/privada 50k-84k.
4. Categorización por paquete: .es. (dedicado) vs .all. (general).
5. Tipo de fuente y tipo de formato son preguntas separadas.

### 3.2. Normativa aplicable (real de este entorno)

- Normas permanentes del dueño (2026-12-31) y archivos de `reglas/` en
  `entorno-de-herramientas-de-trabajo`: Normas 1-3, sesión de agentes,
  issues en el repo original, idioma oficial por repo, aprendizaje
  universal Feynman, pasada individual, regla Rust y reglas fortalecidas
  (R/G). Lista destilada vigente: `taller-informes/reglas-universales-2027-01-01.md`
  (RU-A a RU-G) en ese mismo repo.
- Referencias de buenas prácticas (sin certificación formal en este
  entorno): ISO 27001 e ISO 9001 se citan como marco de referencia de
  controles y calidad documental; **no** se afirma cumplimiento
  certificado.
- Plataformas remotas reales: **GitHub + GitLab** únicamente. Codeberg
  quedó abandonado el 2026-12-31 (excepción expresa); Bitbucket y Azure
  DevOps no existen como remotos del dueño (solo aparecen como menciones
  en textos históricos).

---

## 4. Inventario de activos (resultados del Paso 1 y Paso 2)

### 4.1. Repositorios locales auditados

| Repositorio | Tracked (`git ls-files`) | Auditoría Paso 1 | Último commit |
|---|---:|---|---|
| la-bandita-archivo | 20.404 | TSV en curso (segundo plano, volumen) | `1b07685ca` |
| entorno-de-herramientas-de-trabajo | 808 | TSV generado (634 archivos de las extensiones del Paso 1) | `c3add97` al auditar; después `c4e9245`, `7666e9e` |

La auditoría del Paso 1 cubre los ficheros versionados
`.md/.py/.json/.yml/.sh/.txt/.cfg/.ini/.toml` con ruta, tamaño, fecha de
modificación, último commit (hash, autor, fecha, mensaje), tipo y
banderas (Censo del Proyecto Nox / Tipo de fuente / Cobertura de formatos
/ Project Nox). Script: `entorno-de-herramientas-de-trabajo/taller-informes/auditoria-paso1.sh`
(sin Python: git+shell+awk). Sus TSV se archivan en `taller-informes/`
de ese repo con su resumen KPI (#archivos, #duplicados, bytes).

### 4.2. Repositorios remotos (GitHub + GitLab)

Fuente: `taller-informes/mapeo-remotos-paso2.json` (Paso 2, 2027-01-01).

| Origen | Repositorio | Rama por defecto | Branches | PR/MR abiertos | Releases |
|---|---|---|---:|---:|---:|
| GitHub | Alex17273747576777/la-bandita-archivo | main | 2 | 0 | 0 |
| GitHub | Alex17273747576777/entorno-de-herramientas-de-trabajo | main | 2 | 0 | 1 |
| GitLab | Alex17273747576777/la-bandita-archivo | main | 5 | n/d (API pública) | n/d |
| GitLab | Alex17273747576777/entorno-de-herramientas-de-trabajo | main | 2 | n/d (API pública) | n/d |

Totales del mapeo: 13 repos GitHub del dueño, 3 proyectos GitLab visibles
sin autenticación (puede haber privados no listados; completar con token
autorizado vía `glab` si el dueño lo habilita). Divergencia registrada:
`la-bandita-archivo` tiene 2 ramas en GitHub y 5 en GitLab (revisar y
purgar/alinear en el Paso 4, sin borrar historia sin orden).

### 4.3. Archivos por tipo de extensión

*(Se rellena desde los TSV del Paso 1: conteo y bytes por extensión
.md/.py/.json/.yml/.sh/.txt/.cfg/.ini/.toml en ambos repos.)*

### 4.4. Archivos con bloques de censo y cobertura de formatos (estado 2027-01-01)

Tras la limpieza autorizada de hoy (commits `5a7140591` y `1b07685ca`):

| Bloque | Dónde queda | Desde dónde se retiró |
|---|---|---|
| Sección `## Cobertura de formatos de lectura y video: …` (y variantes `###` / `(enriquecimiento)`) | **0 ocurrencias en `publicaciones/`** (retiradas también la `25` L158 y las 3 variantes de `27-hikari` por orden del dueño del 2027-01-01) | 70 anexadas (`5a7140591`) + 4 secciones adicionales (`25` pública y `27-hikari` ×3) |
| Encabezado `## Censo del Proyecto Nox` | **16 archivos conservados**: `13` (pública y PRIVADA = 2), `22` y `24` (pública = 2; en sus META y `22/24`-PRIVADA se sustituyó el bloque redundante por enlace de una línea para respetar 48k/84k chars), `17`, `23`, `25` (×3 = 9) y `27-hikari` (×3 intermedias = 3); `25-censo-project-nox-espanol.md` es el censo en sí | 55 publicaciones no relacionadas (`1b07685ca`) + bloque redundante en `13/22/24-META` y `22/24-PRIVADA` |

---

## 5. Matriz de trazabilidad (Ítem → Origen)

| Ítem/documento | Origen | SHA-1 | Fecha | Responsable | Normativa | Estado |
|---|---|---|---|---|---|---|
| Publicación 25 (tipos de fuente) | commit en la-bandita | `ddbed1b36` | 2027-01-01 | Partícula-1 | Reglas de la casa §3.1 | Activo |
| Publicación 25 (cobertura formatos) | commit en la-bandita | `83f5bbe1b` | 2027-01-01 | Partícula-1 | Reglas de la casa §3.1 | Activo |
| Censo Project Nox (documento) | commit en la-bandita | `36c2cd08b` | 2027-01-01 | Partícula-1 | Reglas de la casa | Activo |
| Enriquecimiento global | commit en la-bandita | `521a5d65a` | 2027-01-01 | Partícula-1 | Reglas de la casa | Activo |
| Procedimiento Censado Universal | commit en la-bandita | `1bcdb37e5` | 2027-01-01 | Partícula-1 | Normas permanentes | Activo |
| Esquema Mega-Censo (borrador) | commit en la-bandita | `ac36f927d` | 2027-01-01 | Partícula-1 | — | Sustituido por este v1.0 |
| Limpieza Cobertura anexada (70) | commit en la-bandita | `5a7140591` | 2027-01-01 | Manager Jarvis | RU-F2 | Cerrado |
| Limpieza Censo anexado (55) | commit en la-bandita | `1b07685ca` | 2027-01-01 | Manager Jarvis | RU-F2, decisión del dueño 13:05 | Cerrado |
| Informe verificación chat anterior | commit en entorno | `45b3147`, addendum `c3add97` | 2027-01-01 | Manager Jarvis | RU-E5, RU-E6 | Cerrado |
| Censo fase 1 + reglas universales | commit en entorno | `c4e9245` | 2027-01-01 | Manager Jarvis | RU-A..RU-G | Cerrado |
| Mapeo remotos Paso 2 | commit en entorno | `7666e9e` | 2027-01-01 | Manager Jarvis | RU-B1 | Cerrado |

---

## 6. Matriz RACI (Responsable, Aprobador, Consultado, Informado)

| Tarea | Responsable | Aprobador | Consultado | Informado |
|---|---|---|---|---|
| Recolección de datos (censo, Paso 1) | Manager Jarvis (directo: sin agentes con sesión el 2027-01-01) | Dueño | Agente verificado si aparece (RU-C1) | Dueño (chat + repo) |
| Mapeo de remotos (Paso 2) | Manager Jarvis | Dueño | APIs GitHub/GitLab | Dueño |
| Esquema (este documento) | Manager Jarvis | Dueño | — | Dueño |
| Consolidación y publicación (Paso 4) | Manager Jarvis | Dueño | Agente verificado (validación Norma 3 pendiente) | Dueño |
| Revisión trimestral (Paso 5) | Manager Jarvis | Dueño | — | Dueño |

---

## 7. Esquema de capítulos y subcapítulos

| Capítulo | Subcapítulos | Descripción breve |
|---|---|---|
| 1. Introducción y alcance | 1.1 Objetivo, 1.2 Alcance, 1.3 Limitaciones | Qué cubre el documento y qué no (ver §13). |
| 2. Marco normativo | 2.1 Reglas de la casa, 2.2 Normas del dueño y reglas universales | Normas obligatorias vigentes (§3). |
| 3. Metodología Feynman | 3.1 Descomposición de conceptos, 3.2 Ejemplos concretos, 3.3 Plantilla obligatoria | Cómo se explica cada proceso paso a paso. |
| 4. Censo de datos | 4.1 Índices JSON, 4.2 Auditoría shell del Paso 1, 4.3 Estadísticas | Proceso de recolección y validación. |
| 5. Publicaciones (inventario) | 5.1 Publicación 25, 5.2 Resto (01-27), 5.3 Variantes META/PRIVADA | Detalle de cada pieza tras la limpieza 2027-01-01. |
| 6. Repositorios remotos | 6.1 GitHub, 6.2 GitLab, 6.3 Forks y clones de terceros | Mapeo completo del Paso 2 (sin Bitbucket/Azure: no existen). |
| 7. Trazabilidad | 7.1 Matriz ítem→origen, 7.2 SHA-256 por fichero consolidado, 7.3 Historial de commits | Auditoría. |
| 8. Plan de mantenimiento | 8.1 Ciclo trimestral, 8.2 Procedimiento de actualización, 8.3 Alertas por eventos | Cómo se mantiene vigente (§12). |
| Apéndices | A. Glosario, B. Checksums SHA-256, C. FAQ, D. Diagramas BPMN/Gantt/PERT | Material de apoyo. |

---

## 8. Plan de fases y hitos (por la orden del dueño, 2027-01-01)

| Paso | Hito | Entregable | Fecha límite | KPI |
|---|---|---|---|---|
| 1 | Auditoría exhaustiva local (7 días hábiles) | TSV por repo + resumen | 2027-01-12 | #archivos auditados, #duplicados, bytes totales |
| 2 | Mapeo de repositorios remotos (7 días hábiles) | `mapeo-remotos-paso2.json` | 2027-01-12 | #repos mapeados (13 GH + 3 GL visibles) |
| 3 | Esquema del mega-documento v1.0 (10 días) | Este documento | 2027-01-22 | Esquema validado, #secciones definidas |
| 4 | Consolidación y publicación (15 días) | Mega-documento + SHA-256 en GH+GL | 2027-02-06 | Documento íntegro, checksum verificado |
| 5 | Revisión trimestral | Procedimiento §12 en uso | Trimestral | Ciclos ejecutados, desviaciones cerradas |

Validación/etiquetado: 3 días hábiles tras la recolección (hasta
2027-01-15), según la orden. *Nota de fechas: se computan desde el
2027-01-01 excluyendo fines de semana para el Paso 1; si un paso se
adelanta (el Paso 2 ya está hecho), los siguientes plazos se recorren
solo con constancia escrita, sin reescribir este plan en silencio.*

---

## 9. Métricas y KPIs de calidad

| Indicador | Meta | Frecuencia de medición |
|---|---:|---|
| % de ítems censados | 100 % | Cada ciclo |
| Errores detectados y corregidos | 0 residuales | Cada ciclo |
| Tiempo medio de revisión por ítem | < 4 horas | Cada ciclo |
| Tasa de cumplimiento de plazos | ≥ 95 % | Cada ciclo |
| Paridad GitHub=GitLab en repos propios (HEAD, ramas) | 100 % | Cada ciclo |

---

## 10. Diagramas y artefactos visuales (pendientes de dibujo)

- Diagrama BPMN: flujo de censado universal.
- Diagrama de secuencia: validación de datos entre scripts y repositorios.
- Diagrama de Gantt: plan de fases del mega-documento.
- Diagrama PERT: dependencias entre hitos.
- Diagrama de arquitectura: repositorios locales ↔ remotos ↔ mega-documento.

---

## 11. Apéndices

- **A.** Glosario detallado.
- **B.** Tabla de checksums SHA-256 de cada fichero consolidado (Paso 4).
- **C.** Preguntas frecuentes (FAQ).
- **D.** Índice de palabras clave.
- **E.** Historial de cambios (changelog) con fecha, responsable y descripción.

---

## 12. Procedimiento operativo de revisión trimestral (Paso 5)

1. Reejecutar `auditoria-paso1.sh` en ambos repos y comparar los TSV
   (nuevas entradas, cambios de tamaño/fecha/hash, banderas nuevas).
2. Reejecutar `mapeo-remotos-paso2.sh` y comparar conteos y ramas
   (incluida la divergencia GitHub/GitLab si persiste).
3. Actualizar el mega-documento y este esquema con anexo fechado (nunca
   reescribir en silencio, RU-A3), regenerar SHA-256 y commitear en ambos
   repos con push verificado.
4. Calendario: revisión el primer día hábil de cada trimestre
   (2027-04-01, 2027-07-01, 2027-10-01, 2028-01-02) o antes si cambia una
   norma o un repo remoto.
5. Alertas: la misión Jarvis y sus eventos sustituyen a correo/Jira en
   este entorno (no existen); ningún issue se abre fuera del repo original
   ni sin las 4 compuertas de G24 y el proceso de 5 pasos (RU-B3/RU-B4).

## 13. Limitaciones declaradas del entorno

- Sin agentes externos con sesión utilizable el 2027-01-01 (cuotas 100 %,
  Claude sin login, dsh sin saldo, opencode sin conexión al lanzar): la
  validación por colega de la Norma 3 queda pendiente de cualquier agente
  verificado; no se simula.
- Sin Bitbucket, Azure DevOps, Jira/Asana/Trello/ClickUp, correo ni
  vault de secretos: los equivalentes son GitHub+GitLab, `SHA256SUMS` en
  el repo y los eventos de la misión. Nada de esto se inventa.
- GitLab por API pública: pueden faltar proyectos privados y conteos de
  MR/releases; se completa si el dueño habilita `glab` autenticado.
- La auditoría no ejecuta ningún `.py` del inventario (Norma 1): los
  ficheros Python se censan como ítems, no se corren.

## 14. Plantilla Feynman de este esquema

- **En palabras simples:** este documento es el plano de la casa antes de
  guardar los muebles: dice dónde va cada cosa, quién la revisa y cómo
  saber que no falta nada.
- **Ejemplo:** la tabla §4.4 ya no dice «todas las piezas tienen Cobertura
  y Censo» (eso era el error), sino que registra 0 ocurrencias de Cobertura en
  `publicaciones/` y exactamente los 16 archivos que conservan el encabezado Censo.
- **Lo que aún no sé / preguntas:** ¿cuántas ramas sobran en GitLab de
  `la-bandita-archivo` (5 frente a 2 en GitHub) y quién las creó? ¿Hay
  repos privados en GitLab no visibles? Siguiente verificación: listado
  de ramas por remoto en el Paso 4 y, si el dueño habilita `glab`, mapeo
  GitLab autenticado.
- **Verificado así:** lectura completa del borrador anterior (164 líneas,
  commit `ac36f927d`); `mapeo-remotos-paso2.json` válido (13 GH, 3 GL);
  commits `5a7140591`/`1b07685ca` con grep posterior; censo fase 1
  `c4e9245`. Todo el 2027-01-01, sin Python.
