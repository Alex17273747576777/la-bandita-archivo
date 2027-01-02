# Panel de seguimiento · taller (actualizado 2026-12-17)

| Área | Qué | Estado | Evidencia |
|---|---|---|---|
| Rust · fase 1 | `contar_herramientas.rs` | ✅ | compila · 2 pruebas · binario 573.800 B |
| Rust · fase 2 | `clasificar_enlaces.rs` | ✅ | compila · 2 pruebas · 82 ms vs 732 ms |
| Rust · fase 3 | espejo/empujador en Rust | ⬜ | pendiente |
| Rust · fase 4 | benchmarks | 🟡 | tiempo medido; memoria pendiente (sin `/usr/bin/time -v`) |
| Rust · fase 5 | integración en scripts | ⬜ | pendiente |
| Pruebas Python | validador del molde | ✅ | 14 pruebas |
| Pruebas Python | comprobante de contenido | ✅ | 10 pruebas |
| Publicaciones | 01–05, 07–14 completas | ✅ | validaciones VERDE |
| Publicaciones | 06 | ⛔ | corta por falta de hechos verificados (declarado) |
| Publicaciones | 15 | 🟡 | 32.561 / 50.000 |
| Publicaciones | 16 y 17 | ⬜ | no empezadas |
| Redundancia | local + repositorio | ✅ | `comparar.py`: 0 pendientes de subir |
| Documentación | plan Rust, molde, reglas | ✅ | este panel + PLAN-MIGRACION-RUST.md |
| Revisión periódica | cada dos semanas | ⬜ | fijar fechas |

## Registro de benchmarks

| Fecha | Herramienta | Rust (mediana) | Python (mediana) | Factor | Salida |
|---|---|---:|---:|---:|---|
| 2026-12-17 | clasificar_enlaces | 82 ms | 732 ms | ×8,9 | idéntica (88 URLs) |
| 2026-12-17 | revisar_texto | 467 ms | 22.750 ms | ×48,7 | comparable (Rust sin aspell; declarado) |

## El taller Rust hoy
3 herramientas (`contar_herramientas`, `clasificar_enlaces`, `revisar_texto`), 6 pruebas unitarias, `Makefile` con `make todo` / `make pruebas` / `make limpiar`. Fase 3 (red asíncrona) pendiente: requiere dependencias de cargo con red.

## Revisión de regresiones (cada dos semanas)
- Próxima: 2026-12-31 · ejecutar todas las pruebas (Python y Rust) y comparar con este panel.
- Si algo empeora: se anota la regresión con su número y se corrige antes de seguir.
