# Mega-Documento Censado Unificado — La Bandita Archivo (v0.9 en consolidación)

> **Estado (2027-01-01):** documento en consolidación del Paso 4 del
> Mega-Censo Unificado. Fuentes integradas y verificadas hoy: censo fase 1
> de repos (45.973 tracked), mapeo de remotos Paso 2, esquema v1.0 (Paso 3,
> commit `7845a5a81`), limpieza Nox (commits `5a7140591` y `1b07685ca`) e
> informe de verificación del chat anterior. **Pendiente único para cerrar
> v1.0:** el TSV completo de la auditoría Paso 1 de `la-bandita-archivo`
> (en proceso en segundo plano por volumen; el de `entorno` ya está
> cerrado con 634 archivos). El checksum SHA-256 definitivo se genera al
> cerrar v1.0 y se registra en `SHA256SUMS`; no se publica checksum de
> este borrador como si fuera el final.

## 0. Metadatos

| Campo | Valor |
|---|---|
| Título | Mega-Documento Censado Unificado — La Bandita Archivo |
| Versión | v0.9 en consolidación (v1.0 tras cerrar el Paso 1) |
| Fecha | 2027-01-01 |
| Responsable | Manager Jarvis (directo; sin agentes externos con sesión utilizable hoy) |
| Aprobador | Dueño |
| Licencia | CC-BY-4.0 |
| Checksum SHA-256 | Pendiente de cierre (Paso 4) |

## 1. Alcance y limitaciones

Cubre los dos repos propios con espejo GitHub+GitLab
(`la-bandita-archivo`, `entorno-de-herramientas-de-trabajo`), los clones
locales de terceros inventariados, las reglas vigentes completas y el
estado verificado de las 75 publicaciones tras la limpieza Nox de hoy.
Limitaciones declaradas (esquema §13): sin Bitbucket/Azure/Jira/correo/
vault en este entorno; GitLab mapeado por API pública (pueden faltar
privados); auditoría por shell/git sin ejecutar ningún `.py` (Norma 1);
validación por colega de la Norma 3 pendiente por falta de agentes.

## 2. Marco normativo (resumen operativo)

Texto autoritativo completo: `reglas/` en `entorno-de-herramientas-de-trabajo`
y lista destilada `taller-informes/reglas-universales-2027-01-01.md`
(RU-A a RU-G). Resumen vinculante:

- Sincronizar siempre GitHub+GitLab; producción dentro de los repos.
- Issues solo en el repo original (5 pasos + Ready for triage); un issue
  solo si pasa las 4 compuertas de G24; silencio en espacio ajeno (G32);
  jamás push a forks propios; idioma oficial de cada repo.
- Sesión verificada antes de lanzar agentes; agente que entrega vacío o
  reporta hecho lo no hecho queda inhabilitado y se reemplaza.
- Entornos limitados: prohibidos Python/Kotlin/Ruby/JavaScript en
  herramientas del dispositivo; Rust desde cero, sin bibliotecas
  externas, con benchmarks, tests y changelog. El harness Python
  heredado es oráculo transitorio a migrar fase a fase con paridad.
- Antes de cada build: triple lectura documentada, dos reflexiones y
  validación por colega/supervisor; informe posterior con causa raíz y
  métricas. Pasada individual pieza a pieza: medir todo, tocar solo lo
  que falla.
- Medir contra la fuente con repo+comando+ruta en cada cifra; ningún cero
  sin conteo; el medidor se prueba primero contra el original.
- Método Feynman obligatorio en toda anotación nueva o ampliada.
- Publicaciones: sin URLs de sitios de lectura (nombres en backticks),
  etiquetas de tipo de fuente, límites META ≤48k y pública/privada
  50k-84k, .es. vs .all., formato ≠ procedencia ≠ autorización.
- Codeberg abandonado; clave OpenRouter con decisión cerrada de no
  revocarla (no insistir).

## 3. Inventario de repos (censo fase 1, verificado por comando)

| Repo local | HEAD | Tracked | Estado | Remotos |
|---|---:|---:|---|---|
| la-bandita-archivo | `1b07685ca` → esquema `7845a5a81` | 20.404 | Limpio tras pushes | github + gitlab (propio) |
| entorno-de-herramientas-de-trabajo | `7666e9e` (tras `c4e9245`) | 808 | 1 sin trackear (`summary.json`, preexistente) | origin=GitHub + gitlab (propio) |
| AniZen / Hyoukan / Kototoro / ShinKu / Yakuyomi / fmhy-edit / neiro / whisper.cpp | ver censo | 2.588 / 3.567 / 7.653 / 2.276 / 1.427 / 377 / 1.814 / 2.340 | Limpios salvo whisper (2 logs de build sin trackear) | Solo origin GitHub (terceros) |
| Yugen | `e3f608e` | 2.719 | Limpio, **sin remoto** ⚠ | Ninguno (decisión pendiente) |
| audit, migracion-issues, rescate-06…, respaldos | — | — | Sin repo git (solo locales) | — |

Total tracked en repos git: **45.973**. Detalle con comandos exactos:
`taller-informes/censo-universal-2027-01-01.md` (entorno).

## 4. Remotos GitHub+GitLab (Paso 2)

Fuente: `taller-informes/mapeo-remotos-paso2.json` (válido, claves
`reposGitHub`/`reposGitLab`/`total`/`reposConDocPub25`/`origenAnnotaciones`).

- GitHub del dueño: 13 repos (branches/PRs/releases por repo en el JSON;
  propios sin PRs abiertos: la-bandita 0/0 releases, entorno 0 abiertos
  con 1 release).
- GitLab visibles por API pública: 3 (`entorno…`, `la-bandita-archivo`,
  `orion-catalogo-audit`), todos con rama `main`.
- Divergencia registrada: `la-bandita-archivo` 2 ramas en GitHub vs 5 en
  GitLab (Paso 4: listar y decidir con el dueño; no borrar sin orden).
- `reposConDocPub25 = [la-bandita-archivo]` (verificado por `ls-files`).
- Bitbucket/Azure: sin remotos en esas plataformas; solo menciones en
  textos históricos (clones SEO, artefactos de CI ajenos) y en el borrador
  anterior del esquema, ya corregido.

## 5. Publicaciones: estado verificado tras la limpieza (2027-01-01)

75 archivos `.md` en `publicaciones/`. Verificación por grep de hoy:

| Grupo | Archivos | Sección Cobertura anexada | Encabezado Censo |
|---|---|---|---|
| 01-12 (×3 variantes c/u) | 36 | Retirada (`5a7140591`) | Retirado (`1b07685ca`) |
| 13-extensiones-y-fuentes (×3) | 3 | Retirada | **Conservado** |
| 15-grabar-llamadas (×3) | 3 | Retirada | Retirado |
| 16-verificacion-de-desarrolladores | 1 | Retirada | Retirado |
| 17-shinku-anizen-y-nox (×3) | 3 | Retirada | **Conservado** |
| 18-21 (×3 c/u) | 12 | Retirada | Retirado |
| 22-genealogia (×3) | 3 | Retirada | **Conservado** |
| 23-anizen-video (×3) | 3 | Retirada | **Conservado** |
| 24-shinku-tachiyomisy (×3) | 3 | Retirada | **Conservado** |
| 25-censo-project-nox-espanol | 1 | Nunca la tuvo | Es el censo en sí (sin encabezado duplicado) |
| 25-extensiones… META / PRIVADA | 2 | Nunca la tuvieron (hoy: 0 menciones) | **Conservado** |
| 25-extensiones… (pública) | 1 | **Integrada legítima, línea 158, conservada** | **Conservado** |
| 26-biblioteca-propia (×3) | 3 | Retirada | Retirado |
| 27-hikari-video-streaming | 1 | **Variante «(enriquecimiento)» conservada** (pedida al crearla) | Intermedio (línea 84), conservado |

Totales: Cobertura anexada retirada en 70 archivos (1.890 líneas);
bloque Censo anexado retirado en 55 no relacionadas (770 líneas);
0 inserciones en ambas limpiezas.

## 6. Auditoría Paso 1 (archivos por extensión)

- `entorno-de-herramientas-de-trabajo`: **cerrada** —
  `taller-informes/auditoria-paso1-entorno.tsv`, 634 archivos auditados
  (635 líneas con encabezado) con ruta/tipo/tamaño/mtime/último
  commit/banderas.
- `la-bandita-archivo`: **en proceso en segundo plano** con el mismo
  script (`taller-informes/auditoria-paso1.sh`); al terminar se archiva
  su TSV y este apartado se rellena con #archivos, #duplicados (por
  hash de contenido, pasada posterior) y bytes totales por extensión.
  Hasta entonces no se declara el Paso 1 cerrado ni este documento v1.0.

## 7. Trazabilidad (hashes verificados hoy)

| Hito | Repo | Hash |
|---|---|---|
| Tipos de fuente pub. 25 | la-bandita | `ddbed1b36` |
| Cobertura de formatos pub. 25 | la-bandita | `83f5bbe1b` |
| Censo Project Nox | la-bandita | `36c2cd08b` |
| Enriquecimiento global | la-bandita | `521a5d65a` |
| Esquema borrador | la-bandita | `ac36f927d` |
| Limpieza Cobertura (70) | la-bandita | `5a7140591` |
| Limpieza Censo (55) | la-bandita | `1b07685ca` |
| Esquema v1.0 (Paso 3) | la-bandita | `7845a5a81` |
| Informe verificación + addendum | entorno | `45b3147`, `c3add97` |
| Censo fase 1 + reglas universales | entorno | `c4e9245` |
| Mapeo Paso 2 | entorno | `7666e9e` |

## 8. KPIs y estado de pasos

| Paso | Estado 2027-01-01 | KPI |
|---|---|---|
| 1 Auditoría | Entorno cerrado (634); la-bandita en proceso | #archivos, #duplicados, bytes (al cerrar) |
| 2 Remotos | Cerrado | 13 GH + 3 GL visibles mapeados |
| 3 Esquema | Cerrado (`7845a5a81`) | Esquema v1.0 operativo |
| 4 Consolidación | Este documento v0.9; v1.0 + SHA-256 al cerrar Paso 1 | Documento íntegro, checksum verificado |
| 5 Trimestral | Procedimiento documentado (esquema §12) | Primer ciclo: 2027-04-01 |

## 9. Plantilla Feynman

- **En palabras simples:** este mega-documento es la caja fuerte con el
  inventario de la casa: qué hay, dónde está su copia, con qué reglas se
  toca y qué se quitó hoy por error ajeno.
- **Ejemplo:** si mañana se pregunta «¿qué piezas conservan el Censo
  Nox?», la respuesta verificada es la tabla del §5 (19 archivos
  conservados), no la memoria de nadie.
- **Lo que aún no sé / preguntas:** ¿cuántas ramas sobran en GitLab de
  este repo (5 vs 2)? ¿Hay repos privados en GitLab no mapeados? ¿Qué
  contienen los 4 directorios locales sin git? Siguiente verificación:
  cerrar el TSV de este repo, listar ramas por remoto y clasificar esos
  directorios de primer nivel.
- **Verificado así:** greps de verificación de la limpieza (2027-01-01),
  `mapeo-remotos-paso2.json` válido por `jq`, censo por `git ls-files`
  (45.973 tracked), commits pusheados a GitHub+GitLab citados en §7.
