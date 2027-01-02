# La Bandita 144 · Auditoría de una app, caso real (en 7 dimensiones)

*Aplicar todo lo aprendido a una app de verdad: la que ya auditamos hoy. Qué se miró, qué se encontró y qué veredicto salió.*

---

## 1 · El caso

AniZen (salmanbappi), clonado hoy. 2.276 archivos, 30 MB, Kotlin.

## 2 · Las 7 dimensiones, con su medición de hoy

| Dimensión | Medición | Veredicto |
|---|---|---|
| 1 Arquitectura | 24 módulos (app, domain, data, core…) | sano, modular |
| 2 Dependencias | 17 entradas en `libs.versions.toml` · Gradle 8.14.3 | normal |
| 3 CI/CD | 6 workflows y **0 de 6 ejecutan pruebas** | bandera roja |
| 4 Seguridad | 18 permisos, 0 secretos hardcodeados | aceptable |
| 5 Documentación | README, CONTRIBUTING, LICENSE, CHANGELOG | completo |
| 6 Calidad | 1.220 `.kt` en main · 13 en test · 0 androidTest (~1 %) | bandera |
| 7 Salud | push hoy, 39 issues abiertos, no archivado | vivo |

## 3 · El veredicto

Proyecto vivo y bien documentado, con una debilidad medida y coherente: casi no hay pruebas automatizadas y la CI no las ejecuta. Los issues propios #117, #120 y #113 ya piden arreglar exactamente eso: la auditoría lo confirma con números, no con impresiones.

## 4 · Lo que la auditoría NO dice

- No dice que la app sea mala: dice dónde están las banderas.
- No juzga el código línea a línea (se hace cuando se pide una mejora concreta).
- No inventa: cada cifra tiene comando.

## 5 · La lección

Una auditoría buena termina con acciones concretas, no con adjetivos:
1. Que la CI ejecute `testDebugUnitTest`.
2. Que los módulos sin prueba (9 de 12 en ShinKu; aquí ~1 %) tengan al menos las críticas.
3. Que detekt no declare un baseline inexistente.

## 6 · Un control de honestidad

Mi primer conteo dio «0 kt en main»: era mi `find` mal escrito. Se corrigió antes de anotar el veredicto: 1.220. Auditar incluye auditar tus propias mediciones.
