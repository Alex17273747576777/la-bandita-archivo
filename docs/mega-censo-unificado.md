# Mega-Documento Censado Unificado — La Bandita Archivo (v1.0)

> **Estado (2027-01-01):** v1.0 cerrada en Paso 4. Fuentes integradas y
> verificadas hoy: censo fase 1 de repos (45.973 tracked), mapeo de
> remotos Paso 2, esquema v1.0 (Paso 3, commit `7845a5a81`), limpieza Nox
> (commits `5a7140591` y `1b07685ca`), auditoría Paso 1 completa en ambos
> repos (TSV archivados en `entorno-de-herramientas-de-trabajo/taller-informes/`)
> e informe de verificación del chat anterior. El checksum SHA-256 de este
> documento se registra en `docs/SHA256SUMS` y se verifica con
> `sha256sum -c` desde la raíz del repo.

## 0. Metadatos

| Campo | Valor |
|---|---|
| Título | Mega-Documento Censado Unificado — La Bandita Archivo |
| Versión | v1.0 (cierre del Paso 4, 2027-01-01) |
| Fecha | 2027-01-01 |
| Responsable | Manager Jarvis (directo; sin agentes externos con sesión utilizable hoy) |
| Aprobador | Dueño |
| Licencia | CC-BY-4.0 |
| Checksum SHA-256 | Registrado en `docs/SHA256SUMS` (verificado con `sha256sum -c` al cierre) |

## 1. Alcance y limitaciones

Cubre los dos repos propios con espejo GitHub+GitLab
(`la-bandita-archivo`, `entorno-de-herramientas-de-trabajo`), los clones
locales de terceros inventariados, las reglas vigentes completas y el
estado verificado de los 88 archivos (29/29 publicaciones completas) tras la limpieza Nox de hoy.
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

- `entorno-de-herramientas-de-trabajo`: **643 archivos, 19.894.295 bytes**
  (md 415 · py 110 · json 55 · sh 31 · txt 25 · toml 5 · yml 2).
  Banderas verificadas contra `git grep` crudo: `project_nox` 60, `tipo` 5,
  `censo` 3, `cobertura` 2. Duplicados por SHA-256: 11 hashes ×2 rutas
  (espejos internos del repo).
- `la-bandita-archivo`: **19.321 archivos, 169.630.570 bytes**
  (json 14.335 · md 4.578 · py 224 · txt 172 · sh 7 · yml 4 · toml 1).
  Banderas en TSV: `project_nox` 116, `censo` 23, `cobertura` 6, `tipo` 27
  (el crudo de «tipo de fuente» es 29: el merge perdió esa bandera en los
  2 ficheros «Tratado Bandita» de 1,4/1,2 MB, delta documentado en el
  resumen del Paso 1 en entorno). Duplicados por blob git: 1.041 hashes
  en 2.283 rutas (119 con más de 2 copias), propios del archivo histórico.
- TSV completos: `taller-informes/auditoria-paso1-entorno.tsv` y
  `auditoria-paso1-la-bandita.tsv` en el repo de entorno, con el resumen
  KPI y la cadena de incidencias del medidor (tabulación literal, glob de
  bash, merge duplicado y timeout de 600 s) en
  `taller-informes/auditoria-paso1-resumen.md`. Script: `auditoria-paso1.sh`
  v2.1 (una pasada de git log + stat por lotes + un `git grep` por bandera,
  sin Python). La fila de la pieza 27 quedó auditada a mitad de su
  enriquecimiento (32.973 bytes, último commit `825f14292`): sus ediciones
  posteriores del mismo día se constatan en su propio commit.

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
| Enriquecimiento pieza 27 (pública) | la-bandita | `825f14292` |
| Orden de repos propios (README addendum) | la-bandita | `e3e650fa4` |
| Auditoría Paso 1 entorno + duplicados + ramas | entorno | `1d98d0f`, `9a4380a`, `8ae8e03`, `8147931` |
| Cierre Paso 1 y v1.0 de este documento | ambos | este commit (ver `docs/SHA256SUMS`) |

## 8. KPIs y estado de pasos

| Paso | Estado 2027-01-01 | KPI |
|---|---|---|
| 1 Auditoría | Cerrado en ambos repos (643 + 19.321 archivos) | #archivos, #duplicados y bytes en el resumen del Paso 1 |
| 2 Remotos | Cerrado | 13 GH + 3 GL visibles mapeados |
| 3 Esquema | Cerrado (`7845a5a81`) | Esquema v1.0 operativo |
| 4 Consolidación | Cerrado: este documento v1.0 + `SHA256SUMS` verificado | Documento íntegro, checksum verificado |
| 5 Trimestral | Procedimiento documentado (esquema §12) | Primer ciclo: 2027-04-01 |

## 9. Plantilla Feynman

- **En palabras simples:** este mega-documento es la caja fuerte con el
  inventario de la casa: qué hay, dónde está su copia, con qué reglas se
  toca y qué se quitó hoy por error ajeno.
- **Ejemplo:** si mañana se pregunta «¿qué piezas conservan el Censo
  Nox?», la respuesta verificada es la lista actualizada del 2027-01-01 (**16 archivos**
  conservados, **0** ocurrencias de `Cobertura de formatos`, ver `docs/esquema-mega-censo-unificado.md` §4.4), no la memoria de nadie.
- **Lo que aún no sé / preguntas:** las ramas ya están listadas con hash
  de ambos remotos (GitLab suma `backup/pre-sync-2026-12-27`, `gh-pages` y
  `mantenimiento-integridad-2026-11-10`); lo que falta es tu decisión de
  conservarlas o alinearlas. Siguen sin saber: si hay repos privados en
  GitLab no mapeados (hace falta `glab` autenticado tuyo) y por qué el
  merge de la auditoría pierde una bandera en los 2 «Tratado» de >1 MB.
  Siguiente verificación: primera revisión trimestral (2027-04-01) según
  el esquema §12, o antes si cambian una norma o un remoto.
- **Verificado así:** greps de verificación de la limpieza (2027-01-01),
  `mapeo-remotos-paso2.json` válido por `jq`, censo por `git ls-files`
  (45.973 tracked), commits pusheados a GitHub+GitLab citados en §7.
