# INDICE DE REGLAS — La Bandita

*Corte: lunes 1 de diciembre de 2026 (UTC-4). Este índice **señala** la ley viva;
no la sustituye. En conflicto de reglas manda la precedencia de `CIMIENTOS/01-PRECEDENCIA.md`.
Ninguna regla se cambia de pasada: primero se mide, luego se escribe aquí y en el fichero que
toca, con nota fechada.*

## Capa 1 · La ley

- **`CORAZON-LA-BANDITA.md`** (raíz) — ley operativa única: molde (l.1061), notas fechadas (§13),
  bandas (§14, sincronizada al corte 2026-11-14/15), protocolo de erratas (l.810), sello con
  acta (l.806).
- **`CIMIENTOS/`** — 00-INDICE · 01-PRECEDENCIA · 02-CONTRATO-DATOS · 03-LICENCIAS-Y-RAYA-LEGAL ·
  04-VOZ-Y-CIERRE · 05-METODO-DE-MEDICION · 06-PROTOCOLO-DE-ERRORES.
- **`PROCESOS/`** — 00-INDICE · 01-PIEZA · 02-LOTE · 03-PUBLICACION (**retirado el 2026-11-15**:
  se conserva como historia, ya no rige) · 04-CADENCIA · 05-FRONTEND.

## Capa 2 · La medida operativa

- **`docs/bandas.json`** — bandas por canal; manda sobre el texto del CORAZON (CORAZON:442).
  Desde el 2026-11-15 no quedan canales de publicación activos: las claves viven como historial
  y como banda lista si las publicaciones renacen (`es-dominicano`, `en-ingles`: cuerpo 6.000-45.000).
  **Corte 2026-11-29:** el fichero lleva `_nota_retiro` porque declara 99 piezas de series
  borradas; G19 impide que vuelva a declarar piezas inexistentes sin decirlo.
- **`Makefile`** — ritual, verificar, sellar, push. **El push exige `GHP_A`**; sin él, todo queda
  local y espejado.
- **`tools/vara.py`** (G0-G19, G24, G25) y **`tools/vara_idiomas.py`** (G20-G23) — las compuertas.
  **Corte 2026-11-29:** 21 compuertas. Las nuevas son G18 (citas de la ley: ninguna ruta ni cifra
  de la ley apunta a algo que el árbol no sostiene), G19 (estado de retiro: lo retirado está
  retirado del todo o se declara historial) y G24 (frontera de la casa: ninguna herramienta
  escribe en el flujo de aprobación de un tercero). G17 deja de decir «0 rutas · 0 rotas» como si
  fuera un logro: declara que no vigila la ley.
  **Corte 2026-11-29 (segunda pasada):** G7 deja de ser una compuerta sin objeto. Antes solo contaba
  `https?://` y, con una pieza que cita los repositorios en `backticks`, informaba «0 enlaces» y
  pasaba sin abrir nada. Ahora pide cada `owner/repo` a la API y cierra si está borrado o archivado;
  un error de red se informa como «sin medir», no se cobra a la pieza. G19 y G24 tienen 12 pruebas,
  G7 tiene 6. **79 pruebas.**
  Las compuertas que miden piezas (G0, G6, G8, G10, G12, G13-piezas) quedan **retiradas hasta
  nuevo aviso** desde el 2026-11-15: informan «SIN PIEZAS» y pasan; no miden aire. Desde el
  2026-11-21 `tools/vara_idiomas.py` sigue el mismo criterio en ausencia de `01-PUBLICACIONES`
  comprobando los moldes canónicos de `ENTORNO-DE-TRABAJO/moldes/`, y aplica G20-G23 estrictas en
  cuanto exista la carpeta o se indique una ruta explícita.
- **`docs/REGLAS-DE-PUBLICACION-Y-ARCHIVO.md`** — síntesis operativa de publicaciones vigentes,
  envíos congelados (`docs/envios/`), guía maestra (`guia-maestra/`), web pública (`web/`) y
  criterios de reapertura.

## Capa 3 · Habilidades y parches

- **`SKILLS/`** — habilidades de oficio por carpeta, más `DEPRECADOS.md` y `LECCIONES.md`.
- **`Arena-Reimagined/HABILIDADES/`** — índice de habilidades, evolución y bitácora de lecciones.
- **`ENTORNO-DE-TRABAJO/`** — registro de fallas y contraparches, checkpoint, reaplicación del
  clon tras reinicios, y moldes medidos. La meta-capa: cómo sobrevive el trabajo.

## Registro fechado de cambios de reglas

- **(8-nov-2026)** se retira el «mínimo 45.000 de Facebook»: no existía en Facebook; banda de
  cuerpo 6.000-45.000 y fijado 900-4.000.
- **(14-nov-2026)** reestructura por idioma: `es-dominicano` (FB+WA+IG en un maestro adaptable)
  y `en-ingles` (Reddit+X+Discord), ambas en Telegram; G8 mide por canal y cubre 01-45; la firma
  💓 se exige también en derivados; nacen G20-G23.
- **(14/15-nov-2026)** decisión del dueño: **todas las publicaciones se borran** («son basura»).
  El repositorio pasa a ser casa de reglas y entorno de trabajo. Compuertas de pieza retiradas
  hasta nuevo aviso; `PROCESOS/03-PUBLICACION.md` queda como historia; los moldes medidos se
  conservan en `ENTORNO-DE-TRABAJO/moldes/`.
- **(21-nov-2026)** norma obligatoria del **Método de Richard Feynman completo (4 pasos)** para
  toda tarea, lista de textos, análisis y recurso (`CORAZON-LA-BANDITA.md`, `CIMIENTOS/04-VOZ-Y-CIERRE.md`,
  `PROCESOS/01-PIEZA.md`, `docs/METODO-FEYNMAN-OBLIGATORIO.md`, los 12 capítulos de `guia-maestra/` y
  `tools/feynman_verificar.py`). Ver `docs/ACTA-FEYNMAN-2026-11-21.md`.
- **(21-nov-2026 — reglas de publicación y retiro en `vara_idiomas`):** consolidadas las reglas de
  publicaciones vigentes vs. retiradas en `CORAZON-LA-BANDITA.md` y
  `docs/REGLAS-DE-PUBLICACION-Y-ARCHIVO.md`; `tools/vara_idiomas.py` verifica los moldes canónicos
  cuando `01-PUBLICACIONES/` está retirada y exige G20–G23 si hay publicaciones o ruta explícita
  (`tests/test_vara_idiomas.py`). Ver `docs/ACTA-REGLAS-Y-PUBLICACIONES-2026-11-21.md`.
- **(21-nov-2026 — eliminación de cifra fija en `G13` y registro de estado Pieza 01):** `tools/vara.py`
  (`g13_novedad`) deja de reportar `"4/7 piezas pasan M24–M28"` cuando no existen piezas activas y pasa
  a declarar `"SIN PIEZAS · serie retirada (M24–M28 inactivo)"` o a medir piezas reales presentes
  (`tests/test_vara_retiro.py`); además se consolida en `docs/REGLAS-DE-PUBLICACION-Y-ARCHIVO.md`
  el bloqueo factual de Pieza 01 (`F01`–`F04`) hasta verificación integral.
- **(21-nov-2026 — G13 ejecuta M24–M28):** la compuerta reutiliza `tools/novedad_gate.py` para validar
  cada pieza activa y el calendario de novedades; cualquier pieza ROJA o calendario inválido falla.
  Sin piezas activas conserva la declaración explícita de retiro. Casos positivos y negativos en
  `tests/test_vara_retiro.py`; el árbol sintético de `tools/autoprueba.py` ahora ejercita una serie activa.

- **(29-nov-2026 — G18, G19 y G24, y las citas muertas de la ley):** la vara pasó de 17 a 21
  compuertas al descubrir que G17 informaba «0 rutas citadas · 0 rotas» en verde durante los catorce
  días en que cuatro documentos de la ley mandaban a una carpeta borrada (solo miraba las piezas, y
  las piezas están retiradas). G18 mide las rutas y las cifras de los 20 documentos de la ley —171
  rutas hoy—, distinguiendo una cita viva de una cita fechada y un patrón `<canal>`; G19 mide que lo
  declarado retirado lo esté, con `_nota_retiro` en `docs/bandas.json` (99 piezas declaradas, 5
  conservadas en su envío congelado); G24 prohíbe que una herramienta de `tools/` escriba en el
  flujo de aprobación de un repositorio ajeno, regla que sale del caso del mismo día: 17 issues
  abiertos en otra tienda con la etiqueta `approved` puesta, que es la que dispara su bot. Se
  corrigieron 14 citas muertas en ARQUITECTURA, MANIFIESTO, MAPA, CORAZON, CIMIENTOS/02 y
  PROCESOS/05 sin reescribir ninguna acta. Ver `CORAZON-LA-BANDITA.md`, «NOTA DE REGLA — G18, G19 y
  G24», y `tests/test_vara_g18.py` (7 pruebas, probadas por mutación).

- **(29-nov-2026 — reapertura de la serie con la pieza 02):** vuelve `Arena-Reimagined/01-PUBLICACIONES/`
  con **un canal vivo** (`es-dominicano`) y un maestro de 10.545 car.; `docs/bandas.json` gana `_vivo`
  por canal, `_retirada` en la pieza 01 y la lista `derivados` de la 02. La pieza destapó seis
  defectos de herramientas y dos errores míos, todos corregidos y con prueba: fecha del generador,
  WhatsApp sin partir, G22 sin medir WhatsApp, markdown en WhatsApp, G8 y G10 bandeando recortes, G13
  pidiendo M24 a un epígrafe, un `id` duplicado en el calendario y una ruta vieja dentro de una prueba.
  Envío congelado en `docs/envios/02-2026-11-29/`. Ver la «NOTA DE REAPERTURA» del CORAZON.

- **(29-nov-2026 — G18 mira los cortes, los nombres sueltos y las mudanzas):** la compuerta abría
  solo la ley y `PROCESOS/`/`CIMIENTOS/`, así que un corte publicado en `docs/` podía prometer
  archivos inexistentes sin que nada cerrara —`docs/CORTE-EMO-2026-11-27.md` prometía cuatro y
  ninguno estaba—. Ahora abre los documentos medidos de `docs/` (CORTE, MEDICION, MEDIDO, CENSO,
  TABLERO, INFORME; nunca actas ni addenda), mide también los nombres sueltos de archivo citados en
  backticks y resuelve las citas en tres intentos (exacta, por base, por nombre de archivo), porque
  la casa mudó `herramientas/` a `tools/` y `datos/apps/` a `guia-maestra/` y las citas vivas se
  estaban contando como fechadas. **Regla nueva:** toda cifra publicada deja su JSON en el árbol y
  toda tabla de «archivos de este corte» nombra archivos que existen o dice que no. G17 y G18
  comparten `_resuelve_cita`. 87 pruebas. Ver la «NOTA DE REGLA — G18 mira también los cortes» del
  CORAZON.

- **(30-nov-2026 — el molde se comprueba, y G9 deja de escribir su cero):** `docs/bandas.json` gana
  `paquete_minimo` por canal (mapa 5-12, «En una página» 3-5 párrafos, preguntas 6-12, fichas con
  licencia, y la lista de lo exigible); `tools/manual_gate.py` cuenta párrafos y preguntas de verdad,
  reconoce el canal por idioma, exige la cabecera con fecha larga en vez de una palabra suelta y
  distingue pieza de derivado declarado; `tools/vara.py` reescribe **G9** (mensajes con firma, tope de
  WhatsApp, `LEEME` sin maestros ausentes y huella del maestro comparada con la de hoy) y **G7** deja
  de mandar a la API las rutas propias. Con eso se escribe la **pieza 03** y su envío congelado
  (`docs/envios/03-2026-11-30/`). 97 pruebas. Ver «NOTA DE REGLA — G9 medía archivos, no mensajes».


- **(1-dic-2026 — G11 deja de ser un adorno, y el tablero declara su corte):** `tools/vara.py`
  reescribe **G11**, que devolvía `pasa = True` y publicaba «5/5 piezas VERDE» mientras
  `manual_gate --verificar` contaba 10 textos vivos: ahora importa `manual_gate`, evalúa la misma
  carpeta con el mismo código y no se pone verde sin piezas que evaluar (la ventana es aviso, el rojo
  fallo). `tools/tareas.py` lee los canales del árbol en vez de una lista a mano que solo conocía las
  carpetas por red retiradas el 15-nov, y `docs/TAREAS.md` —90 filas del 3-nov, intactas— declara su
  fecha junto a `docs/TAREAS-ORIGEN.json`. **Regla nueva:** *una compuerta sin prueba se puede vaciar
  sin que nadie lo note*; las nuevas y las arregladas entran con prueba que muerda (se le quita la
  firma a la pieza 03 y G11 se pone roja). 110 pruebas. Ver «NOTA DE REGLA — una compuerta sin prueba
  se puede vaciar sin que nadie lo note» en el CORAZON.


- **(1-dic-2026 — G7 distingue un 403 de un 404, y el flujo pasa `GITHUB_TOKEN`):** la CI se puso
  roja a las 01:24 UTC con cuatro «error 403» de la API —sin credencial son 60 peticiones por hora—.
  G7 ya no mezcla «el repositorio no existe» (404, errata de la pieza: cierra) con «la API me negó la
  credencial» (403/429: se declara **SIN MEDIR por credencial** y nombra al flujo como culpable) ni
  con «no se pudo mirar por la red» (504: sin objeto para ese repo). El job `compuertas` pasa
  `GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}`, de solo lectura y caducado con el job. **Regla nueva:** un
  «no puedo» no es un «no existe»; si una compuerta se queda sin credencial, la salida lo dice.
  3 pruebas nuevas en `tests/test_vara_g7.py` (113 en total).


- **(1-dic-2026 — lo que se puede bajar se baja; el meme va al cierre):** la pieza 04 nace de haber
  descargado y abierto los seis zips de una familia del 27-nov: mismo `.exe` de 1.050.048 B (SHA-256
  `63d0d02d…`) y mismo `libvlc.dll` en los seis. **Regla nueva:** cuando una pieza afirme algo sobre el
  contenido de un adjunto, el adjunto se descarga y la huella se calcula aquí. `tools/derivar_plataformas.py`
  pega el meme al cierre —no en la primera firma— y en el epígrafe de Instagram antes de las etiquetas,
  porque el recorte de 2.000 caracteres se lo comía. `docs/bandas.json` declara 15.341 car. medidos con
  `len()`, no 14.868 estimados. 6 pruebas nuevas (125). Ver la «NOTA DE REGLA — el archivo se mide
  bajándolo» del CORAZON.

- **(1-dic-2026, segunda pasada — una regla que solo se cumple a mano no es una regla):** `tools/coteja.py`
  existía desde el 4-nov para comprobar que cada cifra de una pieza está en su medición, y no corría en
  ninguna compuerta: se lanzaba cuando alguien se acordaba. Con la 04 se vio el precio —una suma de
  bifurcaciones de seis repositorios cuando eran ocho, y una proporción que juntaba dos conjuntos que no
  se suman—. **Regla nueva:** `vara.py` suma **G25**, que coteja cada pieza viva contra el archivo
  `docs/MEDICION-PIEZA-NN-*.json` que ella misma declara, cifra por cifra, y cierra la puerta si alguna
  no está. Además, el cotejo aprendió el dialecto de la serie reabierta (`filas`/`estrellas`/`licencia`/
  `creado`): antes se caía con `KeyError` y el cotejo de la 04 no llegaba a correr. Resultado del día:
  **04 · 112 cifras · 0 fuera**. Con prueba que muerde (`tests/test_g25_cotejo.py`: una cifra inventada
  cierra la compuerta y una respaldada la abre) y con el mapa de códigos al día. **131 pruebas.**

- **(12-dic-2026 — G7 distingue una cita fechada de una errata, y un «no se pudo medir» no es un fallo):** la pieza 04 es una tabla fechada (versión, 27-nov, tamaño, hash) y seis de sus repositorios ya no existen, uno responde 451. G7 informaba todo como errata y cerraba la puerta por citar historia. Ahora: una cita con fecha explícita en su línea se informa como fechada y no cierra; sin fecha, sigue cerrando. Los errores 504/DNS/451 van a «sin objeto», no al recuento de fallos. `tools/vara.py` → `fallos: NINGUNO`. `tests/test_vara_g7.py`: 13 pruebas (una nueva + control negativo). Ver «NOTA DE REGLA — G7 distingue una cita fechada…» en el CORAZON y `docs/ACTA-2026-12-12-G7-y-conteo.md`.

- **(12-dic-2026 — la cifra de herramientas sale de un archivo):** `docs/CODIGO.md` decía 31, README/ARQUITECTURA 33, y `tools/` tiene 84 `.py` (26.190 líneas). Medido: 81 con `__main__` (programas) y 3 módulos; 82 con el contador nuevo. La regla vive en `tools/contar_herramientas.py` y la cifra publicada es la que él devuelva. La diferencia 31 vs 33 no tiene acta: se declara hueco, no se inventa. `tests/test_contar_herramientas.py`: 2 pruebas que muerden. Ver «NOTA DE REGLA — la cifra de herramientas…» en el CORAZON.

## Cómo se cambia una regla

1. Nota fechada en el CORAZON (o addendum a una nota existente).
2. Sincronización el mismo día entre `docs/bandas.json` y el CORAZON si toca bandas.
3. Acta si el cambio toca ficheros sellados (CORAZON l.806), y resello encadenado.
4. Entrada en este índice con su fecha. Sin los cuatro pasos, el cambio no existe.
