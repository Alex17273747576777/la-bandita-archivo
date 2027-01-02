# Auditoría de variantes META · Bloque B (piezas 09-17) · 2027-01-01

Auditoría de solo lectura. No se ha editado ninguna pieza y no se ha aplicado ninguna
propuesta: este fichero es la única escritura de la tarea.

Punto de partida verificado al empezar: HEAD `a0627c16d`, árbol limpio. Durante la
auditoría apareció en paralelo un commit ajeno a este bloque (`075003c01`, censo
general) que solo añade `taller-informes/AUDITORIA-META-2027-01-01-JARVIS.md`; no toca
ninguna pieza 09-17 medida aquí, y hay una modificación en curso de la pieza 19 que
tampoco se ha tocado.

## Método del validador oficial (localizado primero)

> **El validador oficial cuenta caracteres Unicode —`len(texto)` tras `read_text(encoding="utf-8")`—, no bytes.**

Localización, tal como se pidió:

- `grep -rn "maximo" tools/ Makefile *.py` solo encuentra las variables `minimo, maximo`
  de `tools/vara.py` (G8, líneas 536-559), que leen su banda de `docs/bandas.json`.
- `make verificar` ejecuta `tools/vara.py`, y su compuerta G11 importa
  `tools/manual_gate.py`; pero `manual_gate.py` no acepta `--maximo 48000`: mide la
  banda de `docs/bandas.json` de su canal (p. ej. facebook 900-45000). No es el
  validador del tope META de 48000.
- `00-MOLDE-MEJORADO.md` fija presupuestos «medidos con `wc -m`» (tabla vieja
  WhatsApp/Facebook), sin el tope META.
- El validador del tope META de 48000 es el que documenta
  `taller-informes/correccion-meta-49200-2026-12-31.md` (líneas 7, 21, 29 y 40):
  `validar_publicacion.py`, plataforma `archivo`, `--minimo 0 --maximo 48000`.
  Vive fuera del repo, en
  `/data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py`
  y es el citado en las piezas como `herramientas/validar_publicacion.py`.
  Su comprobación C12 es `n = len(texto)` (línea 144) sobre el texto leído en
  UTF-8 (línea 202).

Comando ejecutado por pieza (16 ficheros META), sin escribir código nuevo:

```text
python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py <META> archivo --minimo 0 --maximo 48000
```

Resultado: los 16 salieron con código 0 y «VERDE: todas las comprobaciones del
molde pasan», y el número literal del validador coincidió en los 16 casos con
`wc -m` de la misma ubicación. Por tanto, que `wc -c` (bytes) supere 48000 no es
SOBRE: el tope oficial se mide en caracteres.

Encabezados: comparación por ubicación con `grep -E '^#{1,6} '` sobre la pública
y su META gemela, conjuntos ordenados (`comm`). Ratios: `100 × META wc -m /
pública wc -m` de la misma ubicación, calculados con `awk`.

Criterio de veredicto aplicado: BIEN = validador oficial ≤ 48000 y sin omisión
no declarada (la omisión de partes de cola declarada en la propia «Nota de
recorte para Meta» y la sustitución de `🔗 Enlaces` por
`📤 Compartir sin enlaces` son el diseño META conocido, no una falta);
SOBRE = oficial > 48000; CORTA = muy por debajo de las hermanas (46k-48k) o
ratio bajo con contenido faltante no declarado.

## Tabla resumen por pieza y ubicación

| Pieza | Ubicación | META `wc -m` | META `wc -c` | Validador oficial (`archivo --minimo 0 --maximo 48000`) | Pública `wc -m` | Ratio META/pub | Veredicto |
|---|---|---:|---:|---|---:|---:|---|
| 09-aprender-a-programar | publicaciones/ | 47808 | 48886 | 47808 caracteres · VERDE | 51728 | 92,4% | BIEN |
| 09-aprender-a-programar | guia-bandita/publicaciones/ | 45888 | 46920 | 45888 caracteres · VERDE | 51626 | 88,9% | BIEN (ajustada) |
| 10-el-taller-de-la-casa | publicaciones/ | 47223 | 48510 | 47223 caracteres · VERDE | 51772 | 91,2% | BIEN |
| 10-el-taller-de-la-casa | guia-bandita/publicaciones/ | 46844 | 48128 | 46844 caracteres · VERDE | 51393 | 91,1% | BIEN |
| 11-sistemas-y-hardware | publicaciones/ | 47550 | 48925 | 47550 caracteres · VERDE | 51751 | 91,9% | BIEN |
| 11-sistemas-y-hardware | guia-bandita/publicaciones/ | 45989 | 47324 | 45989 caracteres · VERDE | 51631 | 89,1% | BIEN (ajustada) |
| 12-tu-biblioteca | publicaciones/ | 47805 | 48904 | 47805 caracteres · VERDE | 51843 | 92,2% | BIEN |
| 12-tu-biblioteca | guia-bandita/publicaciones/ | 47444 | 48533 | 47444 caracteres · VERDE | 51136 | 92,8% | BIEN |
| 13-extensiones-y-fuentes | publicaciones/ | 47968 | 49193 | 47968 caracteres · VERDE | 52521 | 91,3% | BIEN |
| 13-extensiones-y-fuentes | guia-bandita/publicaciones/ | 47090 | 48305 | 47090 caracteres · VERDE | 50082 | 94,0% | BIEN |
| 14-la-brujula-tranquila | guia-bandita/publicaciones/ (solo allí) | 47341 | 48718 | 47341 caracteres · VERDE | 50648 | 93,5% | BIEN |
| 14-lista-literaria | guia-bandita/publicaciones/ (solo allí) | 46803 | 48164 | 46803 caracteres · VERDE | 50062 | 93,5% | BIEN |
| 15-grabar-llamadas | publicaciones/ | 47926 | 49271 | 47926 caracteres · VERDE | 50342 | 95,2% | BIEN |
| 15-grabar-llamadas | guia-bandita/publicaciones/ | 46559 | 47866 | 46559 caracteres · VERDE | 50037 | 93,0% | BIEN |
| 16-verificacion-de-desarrolladores | guia-bandita/publicaciones/ (META solo allí; en publicaciones/ no hay META, solo la pública de 50295) | 36195 | 37063 | 36195 caracteres · VERDE | 50008 | 72,4% | **CORTA** |
| 17-shinku-anizen-y-nox | publicaciones/ (solo allí) | 46379 | 47344 | 46379 caracteres · VERDE | 80588 | 57,6% | BIEN |

Resumen: ninguna pieza del bloque B está SOBRE con el validador oficial. La
única CORTA es la 16. El caso de la 15 queda resuelto en caracteres: 47926 ≤ 48000
es VERDE; los 49271 bytes de `wc -c` son el dato que no manda.

## Detalle por pieza: encabezados y datos ausentes en META

En todas: `## 🔗 Enlaces` de la pública está sustituida por
`## 📤 Compartir sin enlaces` en la META (recursos citados por nombre, sin URLs;
la lista completa queda en pública y privada). Ese reemplazo no se repite en
cada ficha. La firma textual está presente una vez en cada META medida.

### 09 · aprender-a-programar — BIEN / BIEN (ajustada)

- publicaciones/: faltan en META, y están declaradas en su nota de recorte,
  `# La Bandita 136 · Leer código ajeno sin miedo` y
  `# La Bandita 137 · Los diez mensajes de error más comunes (y qué hacer)`
  (con sus `## 2 · El recorrido de 30 minutos`, `## 3 · Las preguntas que abren
  puertas`, `## 5 · Un ejemplo, de la casa`, `## Ejercicio de hoy`,
  `## En esta casa (medido)` y `## La regla de oro`).
- guia-bandita/publicaciones/: además de las dos anteriores, falta
  `# La Bandita 135 · Cómo seguir aprendiendo (sin perderse en el camino)`
  (`## 1 · La regla del proyecto`, `## 2 · La rutina de 1 hora`,
  `## 3 · Qué estudiar después (en orden)`, `## 4 · De dónde sacar proyectos`,
  `## 5 · Las trampas del aprendizaje`), también declarada en su nota.
  Es la copia más baja del bloque, 45888: está a 112 caracteres del suelo de
  46000 de las hermanas, no «muy por debajo».

### 10 · el-taller-de-la-casa — BIEN / BIEN

- Ambas ubicaciones: faltan, declaradas, `# La Bandita 164 · La bitácora del
  taller: memoria entre sesiones` y
  `# La Bandita 165 · El mapa del taller completo (25 herramientas)`
  (`## 1 · El estante`, `## 1 · La forma`, `## 2 · Lo que comparten`,
  `## 2 · Por qué una línea por sesión`, `## 3 · Lo que no son`, `## 3 · Regla`,
  `## 4 · La regla del estante`, `## 6 · Cómo se instala el taller en otro teléfono`).

### 11 · sistemas-y-hardware — BIEN / BIEN (ajustada)

- publicaciones/: faltan, declaradas, `# La Bandita 190 · Los comandos del
  sistema que valen oro` y `# La Bandita 191 · Antes y después de un apagón
  (checklist)` (`## 1 · Antes (30 segundos)`, `## 1 · getprop`, `## 2 · Después
  (3 minutos)`, `## 2 · dumpsys`, `## 3 · La regla de oro`, `## 3 · pm`,
  `## 4 · am`, `## 5 · settings y wm`, `## 6 · El apagón largo (horas)`,
  `## 7 · El apagón de la red (no de la luz)`).
- guia-bandita/publicaciones/: además, `# La Bandita 189 · Notificaciones: por
  qué a veces no llegan` (`## 1 · La cadena de una notificación`,
  `## 2 · La lista de comprobación`, `## 3 · Los canales (Android 8+)`),
  declarada en su nota. 45989 caracteres: a 11 del suelo de 46000.

### 12 · tu-biblioteca — BIEN / BIEN

- Ambas ubicaciones: faltan, declaradas, `# La Bandita 216 · Elegir lector: los
  criterios finales` y `# La Bandita 217 · Emergencia: «mi biblioteca
  desapareció»` (`## 1 · Primero: no hagas nada que borre`,
  `## 1. Los siete criterios (con peso)`, `## 2 · Comprueba lo básico`,
  `## 2. La tabla de bolsillo`, `## 3 · Recupera con respaldo (el camino bueno)`,
  `## 3. La regla de oro`, `## 4 · Si no hay respaldo`, `## 4. Antes de decidir`,
  `## 5 · Lo que NO se debe hacer`, `## 5. En esta casa (medido)`,
  `## 6 · Después: prevenir`, `## 6. Ejercicio de hoy`, `## 9 · Preguntas del susto`).
  En la vigente se condensa además la «Nota final de la serie» (parte 214),
  declarado en su nota de recorte del 31-dic; el encabezado de la parte 214 sigue en META.

### 13 · extensiones-y-fuentes — BIEN / BIEN

- Ambas ubicaciones: falta, declarada, `# La Bandita 234 · Glosario de las
  extensiones` (`## Cómo se usa este glosario`, `## En esta casa (medido)`,
  `## Las tres palabras que más se confunden`). En la vigente se condensan
  además, declarado el 31-dic, la «Nota final de la serie» (parte 214), las
  notas cruzadas lector/extensión, las «Preguntas del susto» (parte 217) y el
  cierre de la parte 233.
- Falso positivo descartado: en la pública vigente hay una línea
  `# Inspecciona una copia local del índice…` (un comentario de ejemplo con
  comando en vivo) que en la META vigente se reescribe sin URL como
  `# Usa el comando file con una copia local de un índice que tengas autorización
  para inspeccionar.`. No es una sección perdida: es el mismo ejemplo saneado.

### 14 · la-brujula-tranquila — BIEN (solo en guia-bandita/publicaciones/)

- Falta, declarada, `# La Bandita 248 · Leer mucho, no muchos (Séneca, carta 2,
  hoy)` (`## 1 · Lo que dice la carta (texto primario, leído hoy)`,
  `## 3 · Lo que la carta NO dice`, `## 4 · Cómo se usa en esta serie`,
  `## 7 · Las líneas que no se citaron`). No existe en `publicaciones/`.

### 14 · lista-literaria — BIEN (solo en guia-bandita/publicaciones/)

- Falta, declarada, `# La Bandita 260 · Las canciones y los libros que
  acompañan` (`## 1 · Canciones (idea, no letra)`, `## 2 · Libros`,
  `## 3 · Cómo se usan`, `## 4 · Lo que no se copia`,
  `## 7 · Una biblioteca mínima en el teléfono`, `## 8 · Cierre`).
  No existe en `publicaciones/`.

### 15 · grabar-llamadas — BIEN / BIEN (caso caracteres vs bytes resuelto)

- publicaciones/: 47926 caracteres (oficial, VERDE) frente a 49271 bytes
  (`wc -c`). Como el validador cuenta caracteres, está dentro del tope de
  48000, a 74 caracteres del límite. La subdir tiene 46559 caracteres, también VERDE.
- publicaciones/: falta, declarada, `# La Bandita 294 · Apéndice de bolsillo:
  comandos y tablas de la serie` (`## 1 · Comandos de seguridad del APK`,
  `## 2 · Comandos de Shizuku/ADB`, `## 2 · Las tablas que valen`,
  `## 3 · Comandos de ficheros y respaldo`,
  `## 5 · El resumen de los números medidos (31-dic)`,
  `## 8 · Las reglas de la serie en cinco líneas`, `## 9 · Cómo estudiar esta serie`).
- guia-bandita/publicaciones/: además, `# La Bandita 293 · La lista de
  verificación final de la serie de grabación` (`## 1. Antes`, `## 2. Durante`,
  `## 3. Después`, `## 4. Si lo guardo`, `## 5. Si lo comparto`), declarada en su nota.

### 16 · verificacion-de-desarrolladores — CORTA (META solo en la subdir)

- En `publicaciones/` no hay META de la 16: solo la pública
  `16-verificacion-de-desarrolladores.md` (50295 `wc -m`). La META auditada es
  `guia-bandita/publicaciones/16-verificacion-de-desarrolladores-META.md`,
  36195 caracteres oficiales: 9805 por debajo del suelo de 46000 de las
  hermanas y ratio 72,4% sobre su pública gemela (50008).
- Lo que le falta frente a su pública, por nombre (la META se detiene en la
  parte 302 y salta directa al cierre `Lo que se probó`):
  `# La Bandita 303 · Resumen de la verificación (una página)`,
  `# La 304 · Detalles técnicos: verificador, servicios de Google y dispositivos`,
  `# La 305 · Caso práctico: instalar un lector open source en un teléfono certificado`,
  `# La 306 · Tu decisión, en tres preguntas`,
  `# La 307 · Seguridad y libertad: cómo pensar el equilibrio (sin bandos)`,
  `# La 308 · Otras plataformas: cómo lo hacen iOS, Windows y Linux`,
  `# La 309 · Cierre de la verificación: lo que se puede afirmar hoy`,
  `# La 310 · Las fuentes de esta serie, explicadas una por una` y
  `# La 311 · Una carta para quien mantiene una app`.
  En total son 175 encabezados en la pública frente a 123 en la META; los
  `##` ausentes son las subsecciones numeradas de 303-311 (la balanza con
  Feynman y las tres preguntas de la 306/307; el detalle del formulario y los
  apartados iOS/Windows/macOS/Linux de la 308; lo que se puede afirmar, lo que
  es hipótesis y las correcciones de la serie en la 309; las fuentes leídas hoy
  frente a las citadas del borrador y por qué la fuente primaria manda en la 310).
  Comprobado por búsqueda: en META no aparecen «Caso práctico», «Otras
  plataformas», «carta para quien mantiene», «Windows», «macOS», «Linux»,
  «balanza» ni «tres preguntas», todos presentes en la pública.
- Grave para el veredicto: su «Nota de recorte para Meta (15-dic)» declara
  omitida solo la parte 303. Las partes 304-311 faltan sin declarar. Por eso
  es CORTA y no un recorte declarado al uso del bloque.

### 17 · shinku-anizen-y-nox — BIEN (solo en publicaciones/)

- Faltan como encabezados `####`, pero su texto está conservado condensado,
  declarado en la cabecera de adaptación de la propia META («los doce casos de
  evaluación y las ocho lentes de decisión se condensan a su párrafo propio más
  una nota común de registro») y en su cuaderno de decisión: los diez casos
  `Cliente con catálogo`, `Cliente sin soporte claro`, `Colección con respaldo`,
  `Lector de archivos locales`, `Lector de fuentes remotas`, `Lectura accesible`,
  `Teléfono con poco espacio`, `Uso comunitario`, `Video desde fuente autorizada`
  y `Video local`, y las ocho lentes `Compatibilidad`, `Confianza de origen`,
  `Contenido y derechos`, `Evidencia`, `Mantenimiento`, `Necesidad`,
  `Permisos y datos` y `Reversibilidad`.
- El ratio 57,6% no es CORTA: la pública es muy larga (80588) y la META queda
  dentro de la banda de hermanas (46379), con mapa, tres fichas, comparativa,
  veredicto, huecos y 12 FAQ conservados.

## Diferencias entre ubicaciones (contexto, no veredicto)

Las copias de `guia-bandita/publicaciones/` no son idénticas a las vigentes:
predatan la re-medición del 31-dic en varias piezas (p. ej. en la 09 los
conteos `.kt` de ShinKu/AniZen, en la 11 los permisos de AniZen y en la 15 las
estrellas/push de ShizuCallRecorder y Shizuku difieren entre ubicaciones).
Por eso cada ratio se ha calculado contra la pública de su misma ubicación.
La 13 vigente incorpora además párrafos de armonización Nox ausentes en la copia.

## Propuestas de edición (sin aplicar)

### SOBRE: ninguna

Ninguna META del bloque supera 48000 con el validador oficial. No hay nada que recortar por tope.

### CORTA: pieza 16 (única propuesta necesaria)

Objetivo: ≤ 48000 oficiales y completa en lo sustantivo, en la banda de
hermanas (algo más de 46000). Hueco actual: 48000 − 36195 = 11805 caracteres.

Propuesta por secciones, restaurando desde la pública vigente
(`publicaciones/16-verificacion-de-desarrolladores.md`, corte 31-dic, no desde
la copia del 17-dic de la subdir), insertando antes de `## 🧾 Lo que se probó`:

1. Restaurar íntegras `# La 304 · Detalles técnicos…`,
   `# La 305 · Caso práctico…`, `# La 306 · Tu decisión, en tres preguntas`,
   `# La 307 · Seguridad y libertad…`, `# La 308 · Otras plataformas…`,
   `# La 309 · Cierre de la verificación…` y
   `# La 311 · Una carta para quien mantiene una app`.
   Medido en la copia gemela, esos siete bloques suman 11027 caracteres
   (1547 + 1598 + 1191 + 1772 + 1612 + 1236 + 2071): 36195 + 11027 ≈ 47222,
   más separadores y la nota corregida, ≈ 47300-47400, dentro del tope.
2. Mantener omitida y declarada la `# La Bandita 303 · Resumen de la
   verificación (una página)` (es el resumen de una página: su sustancia ya
   está en el «En una página» inicial y en el cierre), y corregir la nota de
   recorte para decir también que la 310 queda condensada u omitida (ver 3).
3. La `# La 310 · Las fuentes de esta serie…` (2002 caracteres) no cabe íntegra
   junto al punto 1 sin pasarse: o queda omitida y declarada en la nota, o se
   restaura en síntesis de ≈ 500-600 caracteres (fuentes leídas hoy frente a
   citadas del borrador) recortando ≈ 600 de los matices repetidos de la 307
   o la 308. Restaurar 304-311 enteras sin la 303 sumaría 13029 y dejaría la
   pieza en ≈ 49224: SOBRE por ≈ 1224.

Queda para Jarvis decidir si, corregida, la META de la 16 debe tener además
copia en `publicaciones/` (hoy solo existe en la subdir), sincronizada con la
pública vigente de 50295.

### Observaciones opcionales (no cambian el veredicto)

- 09 (guia): reinsertar la parte 135 desde la META vigente (1934 caracteres
  medidos) dejaría la copia en ≈ 47822 y la igualaría a la vigente.
- 11 (guia): reinsertar la parte 189 desde la META vigente (1552 caracteres
  medidos) la dejaría en ≈ 47541, también igualada a la vigente.
- Sincronizar las copias de la subdir con la re-medición del 31-dic es un
  trabajo de contenido aparte de la longitud; aquí solo se constata.

Verificación de esta auditoría: `git status`, HEAD `a0627c16d` al inicio,
`wc -m`/`wc -c` y validador oficial con `--maximo 48000` sobre los 16 ficheros
META, y comparación de encabezados por ubicación. Único fichero escrito:
`taller-informes/AUDITORIA-META-2027-01-01-bloque-B.md`.
