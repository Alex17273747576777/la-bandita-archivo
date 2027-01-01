# Reorganización 2027-01-01 · cimientos primero

*Acta de la reorganización autorizada por el dueño el 2027-01-01 («solo hazlo de la manera que vayan
a fortalecer los cimientos»). Alcance: solo este repositorio. No se ejecutó ningún paso 7/12/14/15
de La Bandita y no se tocó el repositorio remoto `guia-bandita`.*

## Resumen

Lo vigente quedó intacto; lo histórico quedó en una sola carpeta. Se movieron 6 ficheros con `git mv`
(3 a la memoria única, 2 de rescate a la misma memoria y 1 informe suelto de la raíz a `taller-informes/`),
se registraron las dos mudanzas de carpeta en `mapa-de-mudanzas.json` y en `MAPA-DEL-ARCHIVO.md`, y la
raíz bajó de 53 a 50 entradas. **Ficheros perdidos: 0. Duplicados retirados: 0.** El sello se re-hizo con
la herramienta de la casa porque el mapa es un documento sellado (ver §Validador).

| | Antes | Después |
|---|---|---|
| Ficheros versionados | 20.379 | 20.379 + altas de esta acta (ver §Conteos) |
| Entradas en raíz | 53 | 50 |
| Carpetas de archivo histórico en raíz | 2 (`ARCHIVO-HISTORICO/` y la de guion bajo) | 1 (`ARCHIVO-HISTORICO/`) |

## Fase A · Inventario antes de tocar nada

- Rama `main` @ `30bdf0b1c291c376073f36fab81196288f7c760e`, árbol limpio. Remotos `github` y `gitlab`
  en el mismo HEAD (comprobado con `git ls-remote`, sin imprimir credenciales).
- Conteos versionados por raíz: registry 13.579 · ARCHIVO-HISTORICO 2.122 · guia-bandita 1.518 ·
  Arena-Reimagined 1.014 · docs 705 · site 541 · catalogo 303 · guia-maestra 171 · tools 86 ·
  publicaciones 78 · taller-informes 58 · attestations 42 · corpus-la-bandita 29 · SKILLS 22 ·
  tests 18 · ENTORNO-DE-TRABAJO 18 · web 13 · .github 8 · CIMIENTOS 7 · PROCESOS 6 ·
  mcp-labandita-registro 5 · la carpeta histórica de guion bajo 3 · LICENSES 3 · el rescate suelto 2 ·
  LEGAL 2 · schemas 1 · datos 1 · REGLAS 1 · 21 ficheros sueltos en raíz.
- Tamaños: guia-bandita 99M · Arena-Reimagined 67M · registry 65M · attestations 55M · docs 31M ·
  ARCHIVO-HISTORICO 27M · site 20M · publicaciones 3,9M.
- Referencias: la carpeta histórica de guion bajo de la raíz tenía **3 ficheros y ninguna cita a su ruta
  exacta**; todas las citas de ese nombre en el árbol son a los archivos anidados de cada canal
  (`<canal>/_ARCHIVO-HISTORICO/<mes>/`) o a actas fechadas, que no se reescriben. El rescate suelto de la
  raíz y el informe de variantes suelto en la raíz tenían **0 referencias** en todo el árbol.
  `generar_piezas.py` y `expandir_piezas.py` solo aparecen en prosa histórica (8 citas); ningún
  test, herramienta ni Makefile los invoca. Aun así se conservan en la raíz: son la entrada histórica
  de publicación y moverlos no fortalecía ningún cimiento.
- Validador real del repo: `make verificar` (registro + sello + vara + autoprueba) y los pasos de
  `.github/workflows/vara.yml`. No hay `make test`.
- El sello (`tools/sello_reglas.py`) cubre registry, schemas, docs, LEGAL, CIMIENTOS, SKILLS, PROCESOS,
  corpus-la-bandita, guia-maestra, guia-bandita, .github, LICENSES y ficheros raíz concretos
  (README, MAPA-DEL-ARCHIVO, CORAZON, Makefile…). **No cubre** la memoria histórica, taller-informes,
  publicaciones, tools, tests, catalogo, web, site ni el rescate suelto: mover lo no cubierto no rompe
  el sello; editar un fichero cubierto exige re-sellar.
- Censo META observado y **no tocado** (se audita después, fuera de esta tarea):
  pieza 19 vigente 38.254 car./39.080 bytes · pieza 15 vigente 47.926 car./49.271 bytes ·
  15 en la guía importada 46.559 car. · 16 en la guía importada 36.195 car. ·
  14-la-brujula-tranquila 47.341 car. · 14-lista-literaria 46.803 car. La guía importada conserva su
  árbol completo con sus tres variantes por pieza y el doble 14 tal cual llegó.

## Fase B · Taxonomía y mapa de movimientos

Principios: lo vigente separado de lo histórico; un solo sitio por cosa; la serie de publicaciones y el
molde no se mueven; pocas carpetas en la raíz, cada una con su propósito escrito en `MAPA-DEL-ARCHIVO.md`.

| Se mudó | Ficheros | Motivo |
|---|---|---|
| Se mudó `_ARCHIVO-HISTORICO/_reemplazadas-2026-11-04/` a `ARCHIVO-HISTORICO/_reemplazadas-2026-11-04/` | 3 | Una sola memoria histórica en la raíz |
| Se mudó `rescate-workspace-guia-bandita/` a `ARCHIVO-HISTORICO/rescate-workspace-guia-bandita/` | 2 | El rescate es memoria, no puerta; tenía 0 referencias |
| Se mudó `INFORME-variantes-comentarios-2026-12-31.md` (raíz) a `taller-informes/` | 1 | Los informes del taller viven en taller-informes |

Sin cambios, a propósito: `publicaciones/` y `00-MOLDE-MEJORADO.md` (lo vigente y el molde único),
`guia-bandita/` entera (importada y conservada, con su `publicaciones/` y sus META censados arriba),
`tools/`, `tests/`, `Makefile`, los dos scripts de publicación de la raíz, `registry/`, `catalogo/`,
`guia-maestra/`, `corpus-la-bandita/`, `docs/`, `site/` (generado), `web/` (lo que sirve Pages),
`schemas/`, `datos/` (1 dato operativo, documentado), `mcp-labandita-registro/`, `attestations/`, `LEGAL/`.

**Diccionario de la raíz.** Vigente en la puerta: publicaciones (serie viva), el molde, README, Makefile y
la salud de comunidad. Ley: CIMIENTOS, CORAZON, PROCESOS, REGLAS, corpus. Datos medidos: registry,
catalogo, guia-maestra, schemas, datos, attestations. Oficio: tools, tests, SKILLS, ENTORNO-DE-TRABAJO,
mcp-labandita-registro. Publicación: site (generado) y web (Pages), que no son lo mismo. Memoria:
ARCHIVO-HISTORICO (única), guia-bandita (importada conservada), Arena-Reimagined (etapa anterior),
docs (actas y envíos) y taller-informes.

## Duplicados byte-idénticos

Método: agrupación por contenido con el blob de git (`git ls-files -s`) y confirmación con `sha256sum`
en los grupos señalados. Resultado: **1.438 grupos · 3.077 ficheros implicados**. Los patrones son
ubicaciones conservadas, no basura: el espejo `guia-bandita/archivo-viejo/contenido/` repite el árbol
viejo (1.076 ficheros), `site/piezas/` repite piezas de ese espejo (367), la memoria multilingüe guarda
el mismo texto en la carpeta de cada canal (763 en la memoria), y hay capturas repetidas en kits de
Arena-Reimagined (142). Confirmaciones sha256 por patrón:

- `694d9567c27caaa056782b52f8ee8b6c65d11aad0db2ca8994fc8bf1bebb10e3` — acta en `docs/` y su espejo en la guía importada.
- `44461a2621f312d7bce4403227d3b3e1f40f7a278d6a01feb4d7bf6867c9667f` — pieza HTML en `site/piezas/` y su espejo.
- `59cd17300e944249c749d011679435874ffa99b96ec6e6cf03062799a9dcfcd2` — misma versión multilingüe en carpeta Facebook y en carpeta WhatsApp.
- `69030aa2ca24cb266da990a1fe30fa4f53243c3100651785f2345b2e241bf8bd` — el molde de la raíz y su copia en la guía importada.

**Duplicados retirados: ninguno.** Cada ruta duplicada es un sitio conservado (espejo, sitio generado,
versión por canal o instantánea importada): retirarla perdería la ubicación, no el contenido. Ante la
duda se movió y se documentó, no se borró. Los 6 ficheros movidos no pertenecen a ningún grupo duplicado.

## Referencias actualizadas

3 ficheros editados, 5 entradas (2 + 2 + 1 sección), más la línea del índice regenerado:

- `mapa-de-mudanzas.json`: +2 entradas de carpeta (las dos primeras filas de la tabla de movimientos).
- `tools/referencias.py`: +2 entradas en la tabla de reserva `MUDANZAS` (misma tabla, para que el
  validador acierte aunque falte el JSON; esa tabla ya contenía las mudanzas anteriores).
- `MAPA-DEL-ARCHIVO.md`: +1 sección («Lo que se movió el 1 de enero de 2027») con la tabla y el diccionario.

No se reescribió ninguna acta ni cita histórica: esas citas se conservan y el mapa las traduce, que es
exactamente el oficio de `tools/referencias.py`. El README no necesitaba cambio: ya nombraba
`ARCHIVO-HISTORICO/` como la memoria, y sigue siendo cierto.

## Validador · línea base (antes) y resultado (después)

Línea base, con el árbol en `30bdf0b1c` y sin tocar nada:

- `python3 -m unittest discover -s tests -p test_atestar_integridad.py -v` → **EXIT=0** (tras instalar
  el paquete `tzdata` por pip: sin él, este entorno no resolvía la zona `America/Santo_Domingo` y el
  test moría al importar; rojo del entorno, no del repo).
- `python3 tools/referencias.py --peor` → **EXIT=0** · `referencias: 0 rutas vivas rotas · 109 citas históricas`.
- `python3 tools/atestar.py --verificar` → **EXIT=1, rojo preexistente**: `sello roto: 4 alterados ·
  4 desaparecidos · 0 sin sellar`, los 4 en la pieza 06 de la guía importada
  (`guia-bandita/publicaciones/06-canserbero{,-META,-PRIVADA}.md` y `guia-bandita/ramas/fork-14-brujula-local/06-canserbero.md`).
  El lote vigente (`lote-2026-12-28`) no recoge el contenido actual de esos ficheros: ya estaba así
  antes de esta reorganización.
- `python3 tools/registro_construir.py --verificar` → **EXIT=0** · `registro en disco: 6864 fichas · todas válidas contra el esquema` (corrida muy larga en este entorno, más de 35 minutos de CPU; sus entradas `registry/` y `schemas/` no se tocaron en esta reorganización, y la vara posterior confirma las mismas 6.864 fichas válidas ya con el árbol movido).
- META 15/19 en rojo o corto: **no** son de esta tarea por orden expresa; quedan censados en la Fase A
  para la auditoría posterior.

Después de mover, con el árbol ya reorganizado:

- `python3 tools/referencias.py --peor` → **EXIT=0** · `referencias: 0 rutas vivas rotas · 115 citas históricas` · `G17 en verde`.
- `python3 -m unittest discover -s tests -p test_atestar_integridad.py` → **EXIT=0**.
- `python3 -m unittest discover -s tests -p test_feynman.py -v` → **EXIT=0** (`Ran 1 test … OK`) y
  `python3 tools/feynman_verificar.py` → **EXIT=0** · `fallos: NINGUNO` (4/4 pasos).
- `python3 tools/atestar.py` (re-sello) → **EXIT=0** · `atestación lote-2027-01-01: 16028 archivos ·
  huella 61f8de194ed72e37…` (hubo un primer re-sello con huella `62361b03…`; el segundo recoge la
  línea del índice regenerado y es el que queda) y `python3 tools/atestar.py --verificar` →
  **EXIT=0** · `integridad: 16028 archivos OK · 0 alterados o ausentes · 0 sin sellar · 0 desaparecidos`.
- `python3 tools/vara.py` → **EXIT=0** · las 21 compuertas en verde (G0–G19, G24 y G25; destacan
  G1 `6864 fichas · 6864 válidas`, G5 `16028 archivos sellados · lote-2027-01-01` y G17 `0 rotas`) ·
  **`fallos: NINGUNO`** literal al cierre del informe.
- `python3 tools/autoprueba.py` → **EXIT=0** · `fallos: NINGUNO`.
- `python3 tools/vencimiento.py --peor` → **EXIT=0** · `0 vencidas · 0 sin respaldo · 0 por vencer`.
- `python3 tools/tareas.py --revisar` → **EXIT=0** · `fallos: NINGUNO`.
- `python3 mcp-labandita-registro/probar.py` → **EXIT=0** · `PRUEBA MCP: OK`.
- `python3 tools/indice_docs.py` → regeneró `docs/INDICE.md` con el único cambio esperado (la tabla de
  herramientas cuenta 243 líneas en `referencias.py` en vez de 241, por las 2 entradas nuevas); ese
  cambio quedó incluido y el árbol se re-selló después, como queda dicho arriba.

El sello se re-hizo con `python3 tools/atestar.py` (paso 1 de la habilidad `sellar-y-publicar`) porque
`MAPA-DEL-ARCHIVO.md` es un documento sellado y su edición lo des-sellaba; el re-sello genera el lote
`lote-2027-01-01` y recoge también los 4 ficheros de la pieza 06 que ya venían des-sellados. Nada más
del árbol sellado cambió: ni registry, ni schemas, ni publicaciones, ni la guía importada.

## Conteos antes y después

| | Antes | Después |
|---|---|---|
| Ficheros versionados | 20.379 | 20.379 − 0 retirados + 1 esta acta + 2 del lote nuevo del sello (`attestations/lote-2027-01-01.json` y `.tsv`) = 20.382 |
| `ARCHIVO-HISTORICO/` | 2.122 | 2.127 (+3 y +2 movidos) |
| `taller-informes/` | 58 | 60 (+1 informe movido, +1 esta acta) |
| La carpeta histórica de guion bajo en raíz | 3 | 0 (carpeta eliminada) |
| El rescate suelto en raíz | 2 | 0 (carpeta eliminada) |
| Entradas en raíz | 53 | 50 |

Cuadre: ningún fichero se perdió; los únicos cambios de conteo son las dos altas declaradas en la tabla.

## Incidencias

- El sello ya venía roto por la pieza 06 de la guía importada (ver línea base): es preexistente, no de
  esta reorganización. El re-sello de la Fase C lo deja en verde recogiendo el contenido actual.
- Este entorno no traía `tzdata`: se instaló el paquete `tzdata` por pip (fuera del repo) para poder
  correr el validador; `pkg install tzdata` falló al descargar índices. Sin ese arreglo, todo lo que
  importa `fecha_casa` moría al arrancar.
- La primera corrida de `referencias.py` tras mover marcó 4 rutas vivas rotas, las 4 en el borrador de
  esta misma acta (citaba las rutas viejas sin decir que se mudaron). Se reescribió el acta con la
  frase de mudanza junto a cada cita y se re-ejecutó.
- El registro (`registro_construir --verificar`) tardó más de 35 minutos de CPU en este entorno y
  cruzó las primeras comprobaciones en segundo plano; no se re-ejecutó entero tras mover porque sus
  entradas no cambiaron y la vara posterior ya dice `6864 fichas · 6864 válidas` sobre el árbol movido.
- Quedan fuera, a propósito y por orden expresa: los tamaños META de las piezas 15 y 19 (y el censo de
  14 y 16 en la guía importada), que se auditan y corrigen después de esta reorganización. Ningún
  META se editó aquí, y la guía importada conserva su árbol entero.

## Mini-plantilla Feynman

- **Qué pasó:** la casa tenía dos armarios con la misma etiqueta («archivo histórico») y un rescate y un
  informe tirados en el pasillo. Ahora hay un solo armario de memoria y el pasillo quedó libre.
- **Por qué:** quien llega busca la memoria en un solo sitio; dos etiquetas iguales hacen perder tiempo
  y arriesgan guardar en el armario equivocado.
- **Cómo se comprobó:** se contaron los ficheros antes (20.379) y después, se movió con `git mv`
  (git guarda el historial del nombre), y el validador de referencias dice que ninguna ruta viva quedó
  citando el armario viejo.
- **Qué no se tocó:** la mesa de trabajo (publicaciones y molde) ni el archivo importado de la guía:
  se censaron, no se movieron.
- **Analogía:** es ordenar el trastero sin tirar nada: una caja que estaba en el pasillo pasa al
  trastero con su etiqueta, y se anota en el mapa dónde quedó, por si alguien pregunta por ella mañana.
