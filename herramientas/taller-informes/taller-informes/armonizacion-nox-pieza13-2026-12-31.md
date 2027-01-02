# Armonización de menciones a Project Nox en la pieza 13 · 2026-12-31

**Lector y utilidad:** quien mantenga o publique las tres variantes de la pieza 13; deja claro qué se observó hoy, qué pertenece al registro histórico y cómo repetir las comprobaciones.

## En palabras simples

Una frase que dice «hoy» envejece. Hay que ponerle fecha y volver a mirar la fuente. Una medición vieja se conserva con su fecha para que nadie la confunda con una medición de hoy. El README actual del catálogo de anime enumera tres formatos (`index.pb`, `index.json` e `index.min.json`), pero no dice que cada aplicación tome uno propio; por eso se quitó esa atribución. Los tres formatos respondieron HTTP 200 en la consulta de este 31 de diciembre de 2026.

## Ejemplo

Es como una libreta de inspección: se conserva «el 16 de diciembre respondió 200» en la página del día 16. Si se revisa de nuevo el 31, se agrega una observación fechada el 31; no se cambia la nota vieja para que parezca recién tomada.

## Análisis: hechos, inferencias y límites

- **Hechos:** el README oficial del repositorio lista `index.pb`, `index.json` e `index.min.json`; dice que los dos JSON se mantienen sincronizados para clientes legados y describe `index.min.json` como alternativa cuando una aplicación no acepta `index.pb`. GitHub muestra la licencia AGPL-3.0. El 2026-12-31, las tres URL oficiales bajo `raw.githubusercontent.com/ProjectNox-org/anime-extensoes/repo/` devolvieron HTTP 200.
- **Inferencia retirada:** no se encontró evidencia para afirmar que cada aplicación toma «su» índice. Esa parte se eliminó de la afirmación actual.
- **Historia preservada:** las filas de manga y anime medidas el 2026-12-16 mantienen fecha, código 200, signo de interrogación en el conteo y nota de formato, sin atribuirles vigencia actual.
- **Límite:** HTTP 200 solo prueba que la URL respondió en la consulta; no prueba instalación, compatibilidad, disponibilidad futura ni funcionamiento o seguridad de extensiones individuales. No se inspeccionó ni infirió el estado de extensiones individuales.

## Tabla de menciones

| Fichero | Línea antes | Texto anterior resumido | Acción | Evidencia 2026-12-31 | Línea después |
|---|---:|---|---|---|---:|
| Pública | 1080 | El catálogo tiene tres índices por tipo y cada app toma el suyo. | Reformulada | README oficial enumera `index.pb`, `index.json`, `index.min.json`; indica sincronización de los dos JSON para clientes legados. | 1080 |
| Pública | 1235 | Registro histórico manga (Nox), 200, conteo desconocido, binario. | Conservada | Fecha explícita 2026-12-16; se cotejó que el diff no altera la fila. | 1235 |
| Pública | 1236 | Registro histórico anime (Nox), 200, conteo desconocido, min.json. | Conservada | Fecha explícita 2026-12-16; se cotejó que el diff no altera la fila. | 1236 |
| Pública | 1243 | Los tres índices respondieron 200 «hoy». | Fechada | Consulta HTTP del 2026-12-31: `index.pb`, `index.json` y `index.min.json` devolvieron 200. | 1243 |
| PRIVADA | 1080 | El catálogo tiene tres índices por tipo y cada app toma el suyo. | Reformulada | README oficial enumera los tres formatos; indica sincronización de los dos JSON para clientes legados. | 1080 |
| PRIVADA | 1235 | Registro histórico manga (Nox), 200, conteo desconocido, binario. | Conservada | Fecha explícita 2026-12-16; se cotejó que el diff no altera la fila. | 1235 |
| PRIVADA | 1236 | Registro histórico anime (Nox), 200, conteo desconocido, min.json. | Conservada | Fecha explícita 2026-12-16; se cotejó que el diff no altera la fila. | 1236 |
| PRIVADA | 1243 | Los tres índices respondieron 200 «hoy». | Fechada | Consulta HTTP del 2026-12-31: los tres formatos de anime devolvieron 200. | 1243 |
| META | 1087 | El catálogo tiene tres índices por tipo y cada app toma el suyo. | Reformulada | README oficial enumera los tres formatos; no se agregó URL a META. | 1087 |
| META | 1242 | Registro histórico manga (Nox), 200, conteo desconocido, binario. | Conservada | Fecha explícita 2026-12-16; se cotejó que el diff no altera la fila. | 1242 |
| META | 1243 | Registro histórico anime (Nox), 200, conteo desconocido, min.json. | Conservada | Fecha explícita 2026-12-16; se cotejó que el diff no altera la fila. | 1243 |
| META | 1250 | Los tres índices respondieron 200 «hoy». | Fechada | Consulta HTTP del 2026-12-31: los tres formatos de anime devolvieron 200. | 1250 |

**Texto nuevo en las dos menciones actualizadas:** la observación del README nombra sus tres formatos y fecha la revisión al 2026-12-31; la medición HTTP queda con esa misma fecha. META conserva su regla «Compartir sin enlaces»: no se añadió ninguna URL.

## Conteo de menciones Nox por variante

Conteo literal, sin distinguir mayúsculas/minúsculas, de la palabra completa `Nox`; la cadena `ProjectNox` no cuenta como esa palabra completa:

| Variante | Antes | Después |
|---|---:|---:|
| Pública | 5 | 5 |
| PRIVADA | 5 | 5 |
| META | 5 | 5 |

## Verificado así

- **Reglas leídas:** `reglas/REGLA-APRENDIZAJE-UNIVERSAL-FEYNMAN-2026-12-31.md`, incluyendo R1–R9. Se aplicó R1 al distinguir lo visto de la conclusión; R2 y R8 al registrar la corrección fechada; R3 con consultas actuales; R4 al conservar las mediciones viejas; R5 al buscar primero los bloques existentes; R6 con preguntas pendientes abajo; R7 con esta explicación para quien mantenga las variantes; y R9 dejando la fecha de revisión y los límites observados.
- **Fuente oficial:** [ProjectNox-org/anime-extensoes](https://github.com/ProjectNox-org/anime-extensoes), árbol del repositorio, README y ficha de licencia consultados el 2026-12-31. La página muestra `index.pb`, `index.json`, `index.min.json`, `repo.json` y licencia AGPL-3.0. El README indica que los dos JSON se mantienen sincronizados para clientes legados.
- **Estados HTTP actuales:** `curl -sS -L -o /dev/null -w '%{http_code}'` sobre estas tres rutas, ejecutado el 2026-12-31: `repo/index.pb` → 200; `repo/index.json` → 200; `repo/index.min.json` → 200.
- **Validador:** `/data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py`, plataforma `archivo`. Pública: VERDE, 52.521 caracteres. PRIVADA: VERDE, 52.645. META con `--minimo 0`: VERDE, 49.243.
- **Pieza 14:** búsqueda sin distinción de mayúsculas de `Nox`, `ShinKu` y `AniZen` en pública y PRIVADA: 0 coincidencias en cada archivo.
- **Unidad 221:** las líneas 642 y 656 de pública/PRIVADA y 649 y 663 de META, así como el enlace en la línea 1402 de pública/PRIVADA, no aparecen en el diff. La diff completa muestra solo las seis líneas autorizadas de las tres variantes antes de añadir este informe.
- **Estado Git previo al commit:** rama `fork/14-brujula`, HEAD `a020c918a7cf88d160a35aa5c86970cc7f02469a`. `git ls-remote` confirmó ese mismo HEAD en GitHub (`origin`) y GitLab (`gitlab`). No se hará push.
- **Integridad local:** `git diff --check` limpio antes de añadir este informe. Tras el commit se verificará `git show --name-only` para confirmar el conjunto de archivos tocados.

## Lo que aún no sé / siguiente revisión

No sé si una aplicación concreta acepta los tres formatos ni si responderán igual en otro momento. Para contestarlo se necesitarían pruebas por aplicación y una nueva medición HTTP con su fecha. La publicación no afirma esas compatibilidades ni extiende el resultado de hoy al futuro.
