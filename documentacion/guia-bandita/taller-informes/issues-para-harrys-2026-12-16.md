# Issues abiertos para la revisión de Harrys (ShinKu) · 2026-12-16T00:35:45Z

Contexto: Harrys está de vacaciones y vuelve la próxima semana; aquí queda cada issue nuestro con su estado y qué espera.

## #78 [open] · perf(data): whole-file reads and runBlocking on data paths (file:line, how to measure)
- creado: 2026-12-16 · actualizado: 2026-12-16 · comentarios: 0
- resumen: ## Summary  A whole-source scan of `app/src/main` (1,040 Kotlin files, read from the `main` tree of 2026-12-14, release 2.8.9) found the same family of costs in…

## #77 [open] · feat(reader): 10 options from the reader lineage (source hub, language filter, easy downloads, novels, self-host, tracker metadata, help, trusted repo index, empty states, large screens)
- creado: 2026-12-15 · actualizado: 2026-12-15 · comentarios: 0
- resumen: ## What I would like  Ten options gathered from the reader lineage (indexes like wotaku.wiki and everythingmoe.com, read today), each with why and how it could …

## #75 [open] · perf(reader): 9 measured spots in the page path (memory and time), each with its line and how to measure it
- creado: 2026-12-14 · actualizado: 2026-12-15 · comentarios: 2
- resumen: ## Summary  A static pass over the page path of the reader (`TachiyomiImageDecoder.kt`, `ReaderPageImageView.kt`, `PagerPageHolder.kt`, `PageLoader`/`ChapterLoa…

## #74 [closed] · bug(library): duplicate detection is a substring match — 5 false positives and 1 false negative on 8 real pairs
- creado: 2026-12-12 · actualizado: 2026-12-14 · comentarios: 1
- resumen: ### Steps to reproduce  1. In the library, keep two entries that are **different works** where one title is contained in the other: `Naruto` and `Naruto: Boruto…

## #72 [open] · Comunidad: primer conector de comentarios (Shikimori) — 12 pruebas y 5 sabotajes
- creado: 2026-12-08 · actualizado: 2026-12-15 · comentarios: 5
- resumen: ## El primer conector de comunidad de Shinku — Shikimori  Shinku **no tiene ninguna capa de comentarios**: ni uno de sus trece rastreadores sabe de ellos. Así q…

## #71 [closed] · Duplicate scan runs on the UI thread: 41 ms per emission, measured, with the fix and 2 new tests
- creado: 2026-12-08 · actualizado: 2026-12-09 · comentarios: 3
- resumen: ## Summary  `LibraryDuplicateScanner.findDuplicateGroups` runs inside the `combine` of `LibraryManagementScreenModel`, i.e. on the UI dispatcher. Every emission…

## #70 [closed] · A measured pass over main: no test runs on main, 16 format violations in :data, 9 of 12 modules untested
- creado: 2026-12-06 · actualizado: 2026-12-14 · comentarios: 3
- resumen: ## Summary  This is the long-form version of the four points in #69, re-measured today against `main` (`67434a0`, 2026-11-28) rather than against a copy, and wi…

## #69 [closed] · Four measured problems in main: CI never runs, spotless blocks it, a 33k-line baseline profile, and three costs in the reader page path
- creado: 2026-12-06 · actualizado: 2026-12-09 · comentarios: 6
- resumen: # Informe · cuatro problemas medidos en `main`, con la corrección concreta de cada uno  **Desde:** un colaborador externo · **Medido:** 2026-12-06 sobre `main` …

## #66 [closed] · feat(library): make merge-group source priority real, and put title_override/cover_override to use
- creado: 2026-11-29 · actualizado: 2026-12-08 · comentarios: 3
- resumen: Three improvements to the merge-group feature that are already **half-built in the schema** but not reachable from the code, plus one behaviour that silently lo…

## #65 [closed] · bug(library): grouping an already-grouped duplicate crashes on UNIQUE constraint merge_group_manga.manga_id
- creado: 2026-11-29 · actualizado: 2026-12-08 · comentarios: 1
- resumen: Grouping two library entries from **Library → Manage duplicates** can hard-crash the app with an unhandled `SQLiteConstraintException` on `merge_group_manga.man…

## #64 [closed] · bug(extensions): the 16 MiB index cap is measured on the compressed body, so a gzip bomb is bounded only by device memory
- creado: 2026-11-28 · actualizado: 2026-12-08 · comentarios: 2
- resumen: El tope de 16 MiB que protege la lectura del índice de extensiones **se comprueba antes de descomprimir**, así que mide el tamaño equivocado. Un índice `.pb` de…

## #63 [closed] · bug(extensions): signing-key comparison is not normalized, and the NOFINGERPRINT state can outlive the migration
- creado: 2026-11-28 · actualizado: 2026-12-08 · comentarios: 2
- resumen: Un repositorio de extensiones se guarda con el fingerprint de firma que declara su `repo.json`, pero la comprobación de confianza **compara el fingerprint guard…

## #62 [closed] · feat(feed,suggestions): add AniZen-style typed personalized Suggestions and Feed duplicate-order protection [post-v2.8.6]
- creado: 2026-11-27 · actualizado: 2026-11-28 · comentarios: 1
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`) — **Post-v2.8.6 Freeze Zone / v2.9+ enhancement**  ### 1. Core Conc…

## #61 [open] · feat(backup): add bidirectional Kototoro & Usagi export (.bk.zip / JSON) and dedicated direct Export buttons [post-v2.8.6]
- creado: 2026-11-27 · actualizado: 2026-11-27 · comentarios: 0
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`) — **Post-v2.8.6 Freeze Zone / v2.9+ enhancement**  ### 1. Core Conc…

## #60 [closed] · bug(build): :app fails to resolve JitPack artifact com.github.arkon.FlexibleAdapter:flexible-adapter:c8013533
- creado: 2026-11-26 · actualizado: 2026-11-27 · comentarios: 2
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`), verified with Android SDK (`platforms;android-37.0`, `build-tools;…

## #59 [closed] · feat(notifications): add optional Discord & generic JSON Webhooks for chapter, library update, and backup events
- creado: 2026-11-26 · actualizado: 2026-11-28 · comentarios: 1
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`) — cross-app inspiration from `PineappleTwilight/hyoukan`  ### 1. Co…

## #58 [closed] · feat(library): add hierarchical Library Subcategories (parentId nesting) for large libraries
- creado: 2026-11-26 · actualizado: 2026-11-28 · comentarios: 1
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`) — cross-app inspiration from `PineappleTwilight/hyoukan`  ### 1. Co…

## #57 [closed] · bug(extensions): ExtensionApi calls unbounded readByteArray() on remote protobuf extension indexes
- creado: 2026-11-26 · actualizado: 2026-11-27 · comentarios: 1
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`)  ### 1. Core Concept & Motivation ShinKu already hardened `BackupDe…

## #56 [closed] · bug(prefs): InMemoryPreferenceStore.getStringSet throws NotImplementedError
- creado: 2026-11-26 · actualizado: 2026-11-27 · comentarios: 1
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`)  ### 1. Core Concept & Motivation `InMemoryPreferenceStore` is used…

## #55 [closed] · bug(recs): BrowseRecommendsScreenModel calls runBlocking with non-null !! on missing manga
- creado: 2026-11-26 · actualizado: 2026-11-27 · comentarios: 1
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`)  ### 1. Core Concept & Motivation `BrowseRecommendsScreenModel.reco…

## #54 [closed] · bug(track): Kavita, Komga, and Suwayomi trackers throw NotImplementedError in search()
- creado: 2026-11-26 · actualizado: 2026-11-27 · comentarios: 1
- resumen: **Target / Codebase Context:** `Harrys-HQ/ShinKu` (`main` / `v2.8.6-preview.3` @ `4b02e731`)  ### 1. Core Concept & Motivation Self-hosted trackers (`Kavita`, `…

## #53 [closed] · feat(backup): preserve extension repository list & organization in backup/restore (ExtensionStoreRestorer)
- creado: 2026-11-26 · actualizado: 2026-11-27 · comentarios: 1
- resumen: ### Describe your suggested feature  #### 1. Core intuition (why this matters) When you move your reading setup to a new phone, restoring your `.tachibk` brings…

## #52 [closed] · feat(library): per-category update scheduling intervals to cut background source load
- creado: 2026-11-26 · actualizado: 2026-11-28 · comentarios: 1
- resumen: ### Describe your suggested feature  #### 1. Core intuition (why this matters) Imagine checking every bookshelf in your house every 12 hours—even the shelf of f…

## #50 [closed] · feat(diagnostics): add app diagnostics, extension health insights, and optional live telemetry
- creado: 2026-11-22 · actualizado: 2026-11-27 · comentarios: 2
- resumen: ## Purpose  Give users and maintainers a trustworthy way to understand why ShinKu or an extension is failing, distinguish a temporarily unreachable website from…

## #49 [closed] · feat(ai): require per-request consent before sending reader context
- creado: 2026-11-22 · actualizado: 2026-11-28 · comentarios: 3
- resumen: ## Problem  ShinKu has local and remote AI features, and supports configurable AI engines. Before context such as OCR text, diagnostic logs, or library metadata…

## #48 [closed] · perf(ai): make library clustering deterministic and incremental
- creado: 2026-11-22 · actualizado: 2026-11-28 · comentarios: 3
- resumen: ## Problem  The current `AiClustering` initializes k-means centroids from a shuffled embedding list and then performs repeated distance scans. It also retrieves…

## #47 [closed] · feat(ai): add per-series glossary and cross-page translation consistency
- creado: 2026-11-22 · actualizado: 2026-11-27 · comentarios: 3
- resumen: ## Problem  ShinKu already documents OCR and AI translation, including translating pages and areas. Manga dialogue often repeats character names, honorifics, in…

## #46 [closed] · bug: restore stalls or is killed on large libraries on Tecno Spark 20 Pro+
- creado: 2026-11-22 · actualizado: 2026-12-07 · comentarios: 5
- resumen: ## Title `bug: restore stalls or is killed on large libraries on Tecno Spark 20 Pro+`  ## Summary Restoring a large ShinKu backup took a little over three hours…

## #44 [closed] · docs(comparison): feature gap comparison across Hyoukan, Reikai, ShinKu (and Suwayomi-Tsumiru)
- creado: 2026-11-21 · actualizado: 2026-12-09 · comentarios: 3
- resumen: ## Scope Full-clone comparative analysis across: 1. **`PineappleTwilight/hyoukan`** (`42ea727d8`) — newest fork/baseline 2. **`unseensnick/Reikai`** (`00206fe6a…

## #43 [open] · feat(browse,library,extensions): multi-select bulk add, tab ordering, library management screen & batch extensions
- creado: 2026-11-21 · actualizado: 2026-11-27 · comentarios: 2
- resumen: ## Summary Following a full source comparison of `ShinKu` against `Hyoukan`, `Reikai`, and `Suwayomi-Tsumiru`, we implemented and tested a set of missing browse…

## #41 [closed] · Evaluate Kotatsu, Usagi and Kototoro backup import; assess parser JAR support separately
- creado: 2026-11-20 · actualizado: 2026-11-21 · comentarios: 2
- resumen: # Feature request — evaluate Kotatsu/Usagi/Kototoro backup migration and parser support   ## Suggested title Evaluate Kotatsu, Usagi and Kototoro backup import,…

## #40 [closed] · OutOfMemoryError in ProtobufDecoder while validating a large backup (512 MiB heap limit)
- creado: 2026-11-20 · actualizado: 2026-11-21 · comentarios: 3
- resumen: # Bug report — OOM validating a large backup before restoration   ## Suggested title OutOfMemoryError in ProtobufDecoder while validating a large backup (512 Mi…

## #33 [closed] · Library at scale: persisted merge groups + one-tap duplicate grouping (as in Reikai), plus the performance package
- creado: 2026-11-15 · actualizado: 2026-11-17 · comentarios: 3
- resumen: ## Summary  ShinKu can hold a big library, but two things get in the way as it grows: **the same series from two sources stays as two entries** unless the user …

## #32 [closed] · Feed: multi-tab feed categories (as in AniZen), 25 sources per tab instead of a flat 10, and language-aware suggestions (feed defaults to en)
- creado: 2026-11-15 · actualizado: 2026-11-17 · comentarios: 4
- resumen: ## TL;DR  Proposal for the Feed tab: multi-tab feed categories (as AniZen already ships), raise the per-tab source cap from 10 to 25 with unlimited tabs, stop d…

## #13 [closed] · # ShinKu: Feature Roadmap & Architecture Proposal — Part 2 of 2
- creado: 2026-07-30 · actualizado: 2026-11-12 · comentarios: 0
- resumen: **Withdrawn.** This body was machine-generated text, not a request anybody wrote or verified. The issue is closed and nothing here needs action; this line is on…

## #12 [closed] · # ShinKu: Feature Roadmap & Architecture Proposal
- creado: 2026-07-30 · actualizado: 2026-11-12 · comentarios: 0
- resumen: **Withdrawn.** This body was machine-generated text, not a request anybody wrote or verified. The issue is closed and nothing here needs action; this line is on…

## #8 [closed] · 🐳🩵 SHINKU MASTER PLAN: FROM FUNCTIONAL APP TO SACRED OCEAN OF READING PT.2 🏩🩷
- creado: 2026-06-01 · actualizado: 2026-11-12 · comentarios: 0
- resumen: **Withdrawn.** This body was machine-generated text, not a request anybody wrote or verified. The issue is closed and nothing here needs action; this line is on…

## #7 [closed] · 🐋 SHINKU MASTER PLAN: FROM FUNCTIONAL APP TO SACRED OCEAN OF READING
- creado: 2026-06-01 · actualizado: 2026-11-12 · comentarios: 0
- resumen: **Withdrawn.** This body was machine-generated text, not a request anybody wrote or verified. The issue is closed and nothing here needs action; this line is on…

## #6 [closed] · 🌊🐳💙 SHINKU "COSMOS" PROPOSAL — THE INTELLIGENT READING BRAIN 🐳💙🌊
- creado: 2026-04-29 · actualizado: 2026-11-12 · comentarios: 0
- resumen: **Withdrawn.** This body was machine-generated text, not a request anybody wrote or verified. The issue is closed and nothing here needs action; this line is on…

## #5 [closed] · 🌊🐳💙 INVENTORY OF SUGGESTED IMPROVEMENTS FOR SHINKU — TOWARD THE DEFINITIVE FORK 🐳💙🌊
- creado: 2026-04-29 · actualizado: 2026-11-12 · comentarios: 1
- resumen: **Withdrawn.** This body was machine-generated text, not a request anybody wrote or verified. The issue is closed and nothing here needs action; this line is on…

## #2 [closed] · Ultra-Refined, Comprehensive Recommendations for ShinKu A Next‑Generation TachiyomiSY Fork Integrating Komikku's UI Innovations and AniZen's AI Capabilities
- creado: 2026-04-13 · actualizado: 2026-11-12 · comentarios: 2
- resumen: ### Describe your suggested feature     Reference Repositories:  · Komikku (xkana-shii/komikku) · AniZen (salmanbappi/AniZen)  Target Project: ShinKu (Harrys-HQ…

## Prioridad sugerida para su regreso
1. #75 (motor de renderizado: 9 hallazgos + comentario con el escaneo profundo).
2. #78 (lecturas completas y runBlocking en datos).
3. #77 (10 funciones del linaje, opcionales).
4. Los que ya marcó como arreglados en 2.8.10-preview.1 (#68, #70, #72, #74): cerrar cuando confirme.
