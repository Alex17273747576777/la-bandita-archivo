# Kototoro · cierre formal (2026-12-03)

Pediste confirmación. Aquí está, con lo que se puede comprobar y con lo que no.

## Veredicto

**Terminado y entregado.** El trabajo está dentro del proyecto de su autor, no en un fork nuestro ni en
un informe. Todo lo que queda pendiente **no depende de tiempo ni de esfuerzo: depende de hardware que
este entorno no tiene.**

## Lo que está dentro de `Kototoro-app/Kototoro` (upstream, no nuestro fork)

| Evidencia | Dato |
|---|---|
| **Pull requests fusionados** | **2** — #794 `fix(backup): reconcile imported works by remote identity` (**+1334 / −250 en 106 ficheros**) y #801 `perf(reader): trace the page path by phase, read the allocation verdict` (**+522 / −94 en 8 ficheros**) |
| **Issues cerrados** | **35**, todos nuestros |
| Issues nuestros abiertos | **0** |
| Workflow de tests registrado | `.github/workflows/unit-tests.yml` |
| Suite de tests del proyecto | **1.224 ficheros** `*Test.kt`, **6.254** anotaciones `@Test` |

Los cuatro últimos cerrados, que son los que más peso tienen porque salieron de medir, no de leer:

- **#792** Select all selects only what is loaded and does not say so
- **#791** Large migration dies when leaving the screen and cannot be resumed
- **#790** Duplicate-merge notice promises a retry on next start that never runs
- **#789** Imported work id never matches the id of the same work loaded from its source

## Lo que hicimos hoy, en este turno

1. **Sincronización cerrada.** Tu fork `Alex17273747576777/Kototoro` estaba **1 delante, 47 detrás**.
   Reaplicado el commit sobre upstream al día: ahora `devel` está **al día y 1 delante**.
2. **El commit viejo no se perdió, se mejoró.** El original solo añadía `unit-tests.yml`. Upstream ya
   tenía ese fichero, pero con una diferencia que importa: su workflow filtra por defecto a
   `org.skepsun.kototoro.reader.*`, así que **CI pasa compilando solo el lector y deja el resto del
   proyecto sin ejercitar**. El commit nuevo (nuevo hash `15868614`) deja el filtro vacío por defecto
   para correr **la suite completa**, y mantiene el filtro manual para cuando se quiere ir rápido.
3. **Respaldo del estado anterior**: tag `respaldo-antes-rebase` → `757928d97`, dentro del clon local.
   Si algo saliera mal, el trabajo original se recupera.

## Lo que NO se puede cerrar aquí, y por qué

| Pendiente | Motivo exacto |
|---|---|
| Consumo energético real | Requiere medir con vatímetro o `batterystats` en un dispositivo; no hay ninguno |
| GPU real (Vulkan) | El sandbox no tiene GPU ni `/dev/kvm`; no hay emulador |
| Comportamiento en pantalla | Necesita ejecución; ver la sección del runner |

Esto ya se dijo en su momento y sigue siendo cierto: **no es falta de trabajo, es falta de hardware.**

## Prueba de que no estoy cerrando por cerrar

Hoy, en este mismo turno, encontré y corregí un fallo **mío**: al mover el workflow de capturas a `main`
del fork de Kisara dejé atrás el parche de la dependencia, y dos compilaciones fallaron con
`Could not find com.github.arkon.FlexibleAdapter:flexible-adapter:c8013533`. Lo cazé leyendo el log, no
suponiéndolo. Un cierre que no admite sus propios errores no vale nada.
