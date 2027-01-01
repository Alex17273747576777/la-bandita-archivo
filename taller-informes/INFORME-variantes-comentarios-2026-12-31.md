# INFORME variantes y comentarios — 2026-12-31

Repo: `~/projects/guia-bandita` · Rama: `fork/14-brujula` · Base: `3076d77` (pieza 06 canónica, no tocada)
Esqueleto guardado en disco al inicio de la sesión y rellenado por secciones el 2026-12-31.

## Resumen ejecutivo

- **M27:** los 11 comentarios **ya están** en su carpeta `publicaciones/comentarios/` desde antes de esta sesión (trazado en el historial git, ver §M27). No se movió nada: moverlos hoy sería una operación vacía. Se deja tabla origen→destino con evidencia.
- **M23:** identificadas por comparación con una regeneración de prueba en `$TMPDIR` (copias, sin tocar originales). **7 piezas** regeneradas de verdad en el repo (su META recuperó una parte entera que faltaba); **5** ya eran idénticas a la regeneración; **4** declaradas sin sobrescribir (la herramienta las deja ROJA o solo añade una nota duplicada). PRIVADA: idéntica a la regeneración en las 16 piezas sin la 06.
- **M76:** monitor MusicBrainz ejecutado el 2026-12-31: raíz `musicbrainz.org` **sana 5/5**; endpoint WS2 usado por la pieza 08, **alerta 2/5** (503×3 seguidos al inicio). Detalle en §M76.
- Pieza 06 excluida y no tocada: verificado con `git status` (sin cambios) y conteos 78.825 / 78.698 / 47.576.

## Escaneo de secretos (previo a commit)

Escaneo por formas reales (`ghp_…`, `github_pat_…`, `sk-…`, `glpat-…`, `PRIVATE KEY`, `AKIA…`) sobre los 8 ficheros de esta entrega y sobre todo `publicaciones/*.md`: **0 formas reales en ambos casos** (no se imprimió ningún valor). No hay credenciales que retirar de estos ficheros.

## M27 — 11 comentarios: ya movidos, no se mueve nada

Contexto maestro: `docs/HIPER-LISTA-PENDIENTES-2026-12-25.md:24` (repo `entorno-de-herramientas-de-trabajo`, solo lectura): «Mover 11 comentarios dentro de su carpeta en `publicaciones/`».

Evidencia en el historial de este repo (HEAD `3076d77`, las tres ramas tienen los 11 en el mismo sitio):

| # | Comentario | Origen histórico | Destino actual (verificado) |
|---|---|---|---|
| 1 | `01-comentario-fijado.md` | nació en `publicaciones/comentarios/` (`21a074c`) | `publicaciones/comentarios/01-comentario-fijado.md` |
| 2 | `01-empezar-aqui-comentario-fijado.md` | raíz `publicaciones/` (`9449591`) → copia a `comentarios/` (`37a1b3c`), raíz podada (`6790876`) | `publicaciones/comentarios/01-empezar-aqui-comentario-fijado.md` |
| 3 | `02-comentario-fijado.md` | nació en `publicaciones/comentarios/` (`21a074c`) | `publicaciones/comentarios/02-comentario-fijado.md` |
| 4 | `02-aprender-y-construir-comentario-fijado.md` | raíz (`9449591`) → `comentarios/` (`37a1b3c`) → poda de raíz (`6790876`) | `publicaciones/comentarios/02-aprender-y-construir-comentario-fijado.md` |
| 5 | `03-comentario-fijado.md` | nació en `publicaciones/comentarios/` (`21a074c`) | `publicaciones/comentarios/03-comentario-fijado.md` |
| 6 | `03-ecosistema-open-source-comentario-fijado.md` | raíz (`9449591`) → `comentarios/` (`37a1b3c`) → poda (`6790876`) | `publicaciones/comentarios/03-ecosistema-open-source-comentario-fijado.md` |
| 7 | `04-comentario-fijado.md` | nació en `publicaciones/comentarios/` (`21a074c`) | `publicaciones/comentarios/04-comentario-fijado.md` |
| 8 | `04-ayudar-y-entender-comentario-fijado.md` | raíz (`9449591`) → `comentarios/` (`37a1b3c`) → poda (`6790876`) | `publicaciones/comentarios/04-ayudar-y-entender-comentario-fijado.md` |
| 9 | `05-comentario-fijado.md` | nació en `publicaciones/comentarios/` (`21a074c`) | `publicaciones/comentarios/05-comentario-fijado.md` |
| 10 | `05-fundamentos-comentario-fijado.md` | raíz (`9449591`) → `comentarios/` (`37a1b3c`) → poda (`6790876`) | `publicaciones/comentarios/05-fundamentos-comentario-fijado.md` |
| 11 | `06-comentario-fijado.md` | nació en `publicaciones/comentarios/` (`21a074c`) | `publicaciones/comentarios/06-comentario-fijado.md` |

Comprobaciones: `git ls-files publicaciones/comentarios` = los 11; en la raíz de `publicaciones/` no queda ningún `*comentario*`; los 5 largos actuales son **byte-idénticos** a su versión de raíz en `9449591` (diff vacío, conteos 892/1011/1020/1056/1052). La carpeta destino coincide además con la de la casa (`la-bandita-archivo/guia-bandita/publicaciones/comentarios/`, mismos 11 nombres). Nota: para 01–05 coexisten dos juegos (corto «La serie» y largo con el título de la pieza); deduplicar no se pidió y no se toca.

**Decisión (con certeza de evidencia): no se ejecuta ningún movimiento en esta sesión.** El pendiente quedó cerrado por los commits citados; repetirlo sería un no-op. Si el dueño quiere otro criterio (p. ej. un solo juego por pieza), es una decisión nueva, no este M27.

## M23 — Piezas no rehechas tras la migración: regeneración META/PRIVADA

### Método (pieza a pieza, sin tocar la 06)

1. Copia de cada base `publicaciones/NN-*.md` a `$TMPDIR/m23-dryrun/` y corrida de `taller-herramientas/generar_variantes.py` (repo entorno) sobre la copia. Criterio de «no rehecha»: la regeneración difiere de la variante actual del repo.
2. Las que difieren se inspeccionaron (diff de secciones) antes de decidir: solo se sobrescribe en el repo si la regeneración **gana contenido real** y pasa la validación de la casa. Si la herramienta deja la META >48.000, pierde secciones o solo duplica la nota de recorte, **no se sobrescribe** y la pieza queda declarada con sus conteos (sin inventar relleno ni retoques manuales).
3. Regeneración real con `generar_variantes.py PIEZA.md --forzar`. Revalidación con `validar_publicacion.py` (regla vigente en `00-REGLA-DE-LONGITUD.md`): PÚBLICA y PRIVADA ≥50.000 y ≤84.000; META con `--minimo 0 --maximo 48000` (excepción Meta medida: el mínimo de la casa no cabe en Meta y se declara). Conteos con `len(texto)` = `wc -m` (verificado en las regeneradas).

Dato previo: las bases del fork son **idénticas byte a byte** a las de la casa para las 16 piezas sin la 06 (comparación por hash/conteo, casa sin `06-*.md` en su `publicaciones/`); es decir, la migración ya trajo las bases al día y lo pendiente era solo la variante META de algunas.

### Regeneradas en el repo (7) — META gana una parte entera, PRIVADA sin cambios

| Pieza | META antes | META después | PRIVADA (sin cambio, ya idéntica) | Parte recuperada en META |
|---|---|---|---|---|
| `02-aprender-y-construir` | 44.814 | **47.853** (+3.039) | 52.656 | «La Bandita 63 · Formularios y datos» |
| `04-ayudar-y-entender` | 45.086 | **47.576** (+2.490) | 51.410 | «La Bandita 70 · El issue perfecto, desmontado» |
| `05-fundamentos` | 45.719 | **47.950** (+2.231) | 52.005 | «La Bandita 73 · SAF…» |
| `07-shizuku-omnishizuku` | 45.682 | **47.727** (+2.045) | 50.886 | «La Bandita 90 · Cuándo NO usar Shizuku» |
| `09-aprender-a-programar` | 45.888 | **47.760** (+1.872) | 51.766 | «La Bandita 135 · Cómo seguir aprendiendo» |
| `11-sistemas-y-hardware` | 45.989 | **47.478** (+1.489) | 51.739 | «La Bandita 189 · Notificaciones» |
| `15-grabar-llamadas` | 46.559 | **47.697** (+1.138) | 50.185 | «La Bandita 293 · Lista de verificación final» |

`git status` tras la regeneración real: solo esas 7 `-META.md` modificadas; ninguna `-PRIVADA.md` cambió (byte-idénticas, la regeneración las reescribió igual) y ninguna base pública se tocó.

### Declaradas sin sobrescribir (4) — la regeneración no mejora o incumple

| Pieza | META actual (conservada) | META regenerada en prueba | Motivo con evidencia |
|---|---|---|---|
| `01-empezar-aqui` | 47.793 | 48.191 (**ROJA**, >48.000) | La herramienta pierde las secciones «6 · Cuando cambias de una app a un fork» y «7 · Qué significa inestable» y deja 5 notas de recorte repetidas. La actual es mejor y VERDE. |
| `03-ecosistema-open-source` | 45.813 | 46.100 | Mismo cuerpo sección a sección; la única diferencia es una **segunda nota de recorte duplicada** (+287 car.). Sin contenido nuevo que ganar. |
| `08-datos-y-verdad` | 46.516 | 46.803 | Ídem 03: mismo cuerpo, solo nota de recorte duplicada (+287 car.). |
| `10-el-taller-de-la-casa` | 46.844 | 48.068 (**ROJA**, >48.000) | La regeneración sí gana «La Bandita 164 · La bitácora del taller», pero se pasa del tope por 68 car.; el recorte posterior de la propia herramienta (`recortar_meta.recortar`, probado en temporal) borra justo esa parte y duplica la nota. Se conserva la actual VERDE y queda declarado para una pasada del molde que recorte sin perderla. |

### Ya rehechas (5) — regeneración idéntica byte a byte, sin cambios

`12-tu-biblioteca` (META 47.444), `13-extensiones-y-fuentes` (47.090), `14-la-brujula-tranquila` (47.341), `14-lista-literaria` (46.803), `16-verificacion-de-desarrolladores` (36.195; META muy recortada pero **idéntica** a la regeneración — es lo que el molde produce para esa pieza, y con `--minimo 0` valida VERDE por la excepción Meta de la casa). PRIVADA idéntica en estas 5 y en las 11 anteriores: 16/16 sin la 06.

Pieza 06 excluida por completo: **no se tocó** (78.825 / 78.698 / 47.576 intactos; `git status` sin entradas para `06-*`).

### Validación final medida (2026-12-31, `validar_publicacion` del entorno)

Las 17 piezas (16 + 06) en PÚBLICA y PRIVADA: **VERDE** y ≥50.000. En META: todas VERDE dentro de ≤48.000 **excepto** la 06, ROJA preexistente por `C22` («www.allmusic.com» con forma de dominio dentro de la META canónica de 47.576) — anterior a esta sesión, fuera del alcance por exclusión expresa, y declarada aquí sin tocarla.

## M76 — Monitor MusicBrainz (pasada del 2026-12-31)

Lo que soportan las herramientas citadas: `clasificar_enlaces_meta.py` clasifica `musicbrainz.org` como **SEGURO** (fuente oficial) y `generar_variantes.py` lo nombra «MusicBrainz» en la sección de compartir de las META. Pasada ejecutada:

- Clasificación sobre `publicaciones/08-datos-y-verdad.md` (la pieza sin la 06 que cita el endpoint WS2): **2 URLs, SEGURO:2** (una de ellas `https://musicbrainz.org/ws/2/release-group?artist=70a3344d-…&fmt=json`, el artista de la 06). Con `--vivo`, la herramienta no imprime el código HTTP de las URLs seguras, así que el sondeo se hizo con `curl` (mismo criterio `--max-time 12`, UA de monitor, ≥1 req/s por la política del servicio).
- Sondas al endpoint WS2 citado (2026-12-31T09:02-04:00): `503, 503, 503, 200, 200` → **2/5**. Con el criterio endurecido documentado en la casa (sano = 3/5; alerta tras 2 fallos seguidos): **ALERTA** en esta pasada, por tres 503 consecutivos al inicio aunque las dos últimas sondas respondieron 200.
- Sondas a la raíz `https://musicbrainz.org/` en la misma pasada: `200 ×5` → **SANO 5/5**.

**Veredicto M76 (2026-12-31): ALERTA acotada al endpoint WS2; servicio web sano.** No es un contenido roto en las piezas (los enlaces siguen clasificando SEGURO y la raíz responde); es el servicio de API devolviendo 503 intermitente en esa ventana. Queda anotado para la siguiente pasada: si el WS2 repite 503×2 seguidos, tratar como degradación del servicio, no de la guía. Re-sondeo hecho antes del push: ver el reporte de entrega (esta línea no se reescribe tras el commit).

## Git — commit y push

- Base `3076d77` en `fork/14-brujula`; `fetch` previo de `origin` (GitHub) y `gitlab` (GitLab) sin force-push; si un push sale rechazado por non-fast-forward: `pull --rebase --autostash` y reintento.
- Este informe va dentro del commit de la entrega (su hash no puede citarse a sí mismo): el hash del commit y la verificación `ls-remote` GitHub = GitLab = HEAD se reportan en la entrega del chat y son comprobables con `git ls-remote origin fork/14-brujula` / `git ls-remote gitlab fork/14-brujula`.

## Riesgos / bloqueos / decisiones pendientes

1. **Molde Meta con defecto en 4 piezas** (01, 03, 08, 10): el bucle de recorte de `generar_variantes.py` + `rehacer_mapa` puede dejar la META sobre 48.000, perder secciones o duplicar la nota de recorte. Declarado en M23; corregir el molde es trabajo del repo entorno, no de esta entrega.
2. **10** ganaría «La Bandita 164» en META si el recorte cupiera sin borrarla: pendiente de una pasada del molde (decisión de la casa).
3. **06 META ROJA C22 preexistente** («www.allmusic.com»): excluida por la tarea; decisión del dueño si se quiere re-sellar la canónica.
4. **M76 WS2 en alerta intermitente** el 2026-12-31: re-sondar en la próxima pasada; las piezas no dependen del WS2 en vivo (lo citan como fuente fechada).
5. Duplicidad de juegos de comentarios en 01–05 (corto y largo): no se pidió deduplicar; decisión nueva si se quiere un solo juego.
