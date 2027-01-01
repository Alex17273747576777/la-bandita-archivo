# Publicación 10 · El taller de la casa: herramientas que piensan

⏱️ Tiempo estimado de lectura atenta: 43–46 minutos

La Bandita · 15 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🪞 El espejo
├── 🧾 Lo que se probó
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La décima guía: cómo funciona el taller con el que esta casa verifica lo que publica. Las herramientas que piensan (espejo, vigía, compuertas, acta) explicadas para que cualquiera las entienda y las pueda copiar.

**Qué se verifica aquí.** Cada herramienta se describe por lo que hace medido, no por lo que promete: su salida es la prueba.

**Qué se aprende.** Qué es un espejo de estado, por qué un vigía busca el commit y no el síntoma, qué hace una compuerta, y por qué el acta con salida detrás vale más que un informe bonito.

**A quién le sirve.** A quien quiera montar su propio sistema de verificación, y a quien lea nuestras piezas y quiera saber con qué se hicieron.

**Qué NO encontrarás.** Infraestructura mágica: son scripts pequeños, con pruebas, que se pueden copiar (y su código está en el taller).

---

# La Bandita 138 · El espejo: saber qué cambió sin clonar nada

*Una de las herramientas del taller: un espejo de estado que lee 13 repositorios por API y apunta qué cambió desde la última vez, sin descargar el código.*

---

## 1 · La idea, con Feynman

El espejo es un vigilante con libreta: cada día mira la fachada de cada casa (la cabeza de la rama, los issues, la última release) y apunta lo que cambió. No entra a las casas (no clona): solo anota.
Así, al volver de un apagón, sabes en un minuto qué se movió mientras no estabas, en vez de redescubrirlo repo por repo.

## 2 · Qué guarda

- Por repo: HEAD de la rama por defecto, fecha del último push, issues abiertos, última release, fecha de lectura.
- Un historial (`cambios.jsonl`): una línea por cambio, con hora.
- El estado se puede releer sin volver a preguntar.

## 3 · Por qué es fiable

- **Repetir no inventa ruido**: un push nuevo sin HEAD nuevo no cuenta.
- **Un repo que falla no borra lo bueno**: se marca parcial y conserva el último estado.
- **Tiene autoprueba**: 12 comprobaciones, incluida una lectura real de GitHub (una prueba que puede fallar).
- **Respeta el límite**: 13 repos en ~20 s con la cuota calculada, no estimada.

## 4 · Cómo lo usas tú

1. Primera vez: una pasada (registra todo).
2. Cada día: una pasada más.
3. Al volver: `cambios` te dice qué pasó desde una fecha.
4. Antes de analizar un repo: `plano` te dice si tu clon coincide con el original.

## 5 · Lo que NO hace

- No trae el código (para eso se clona el que se va a leer, podado).
- No arregla nada.
- No decide por ti.

## 6 · En esta casa (medido)

- Pasada real: 13 repos, 20,3 s, 10 cambios nuevos la primera vez.
- Una segunda pasada seguida: 0 cambios (no inventa ruido).
- Un repo con 404 se declaró `parcial` en vez de borrarse.
- Corrección de portabilidad: `ESPEJO_TOKENS` y `TMPDIR` en vez de rutas fijas de Linux.

## 7 · Ejercicio de hoy

Elige 3 repos que te importen y haz tu espejo mínimo:
```
repo            head          issues   fecha
______          ______        ______   ______
```
La próxima semana lo repites y comparas: eso ya es un espejo.

---

# La Bandita 139 · El vigía: buscar el commit que cierra, no el síntoma

*Segunda herramienta del taller. Un issue cerrado no es un issue arreglado; el vigía busca la prueba: el commit que lo cierra.*

---

## 1 · La idea, con Feynman

El vigía es como un detective que no se fía del cartel «resuelto» pegado en la puerta: busca quién lo arregló, cuándo y dónde. Un issue puede cerrarse por inactividad, por duplicado o por error; el commit es la prueba.

## 2 · Cómo trabaja

1. Lee los issues abiertos del repo por API.
2. Busca en el árbol de hoy si el problema sigue.
3. Clasifica: «probablemente arreglado» (si hay commit que lo cierra), «revisar» (si no hay prueba), «sin símbolos» (si no se puede buscar).
4. Nunca dice «arreglado» por suposición.

## 3 · El resultado real de una pasada

25 issues contrastados → 9 «probablemente arreglado», 15 «revisar», 1 «sin símbolos». 15 comprobaciones, 0 fallos. El vigía ya no da medias verdades.

## 4 · Por qué importa

- Un issue abierto sin ser cierto hace perder tiempo al mantenedor.
- Un issue cerrado sin arreglo engaña al usuario.
- El vigía deja los dos casos con evidencia.

## 5 · Lo que no hace

- No arregla: informa.
- No adivina: marca «revisar» cuando no hay prueba.
- No resucita cerrados: el plan no lo permite.

## 6 · En esta casa (medido)

- El vigía usa `vigia_issues.py` con autoprueba (16 comprobaciones).
- La regla: se cree al commit, no al estado del issue.
- Conteo de issues abiertos consultado el 2026-12-31 por búsqueda de API (excluye PR): ShinKu 13 · AniZen 59.

## 7 · Ejercicio de hoy

Elige un issue de un repo que uses: ¿está cerrado? ¿hay commit que lo cierre? Si no lo hay, escribe «cerrado sin prueba» y por qué crees que se cerró.

---

# La Bandita 140 · Las compuertas: por qué un rojo no siempre es error

*Tercera herramienta del taller. Una compuerta detiene la línea si algo no pasa. Pero un rojo puede ser un fallo real, un límite del entorno o un falso positivo, y distinguirlos es el arte.*

---

## 1 · La idea, con Feynman

Una compuerta es la puerta de un avión: no despega si algo falla. Las hay de mil formas: «¿los enlaces responden?», «¿el sello coincide?», «¿las cifras cuadran?».
Y como la puerta, tiene tres estados: abierta (verde), cerrada (rojo) o «no se pudo comprobar» (sin medir).

## 2 · Los tres estados, que no se confunden

| Estado | Significa | Qué se hace |
|---|---|---|
| Verde | se comprobó y pasa | seguir |
| Rojo | se comprobó y falla | arreglar |
| Sin medir | no se pudo comprobar | declararlo, reintentar |

**La regla:** «no pude mirar» no es «no existe», ni «no compila» es «no funciona». Confundirlos es la media verdad más común.

## 3 · Compuertas de esta casa (ejemplos reales)

- G7 · enlaces: repos citados vivos (o citas fechadas).
- G5 · integridad: el sello coincide.
- G18 · citas de la ley: las rutas citadas existen.
- G19 · retiro: lo declarado retirado está retirado.
- G25 · cotejo: cada cifra de una pieza está en su medición.

Hoy, con el clon completo: **fallos: NINGUNO** (tras corregir G7 con citas fechadas).

## 4 · Las trampas

- Un rojo por un falso positivo (una URL con un backtick pegado) que se «arregla» debilitando la regla: se corrige el detector, no la compuerta.
- Un verde vacío: la compuerta que no mira nada.
- Un rojo ignorado («ya lo arreglaré»): se convierte en verde mentiroso.

## 5 · La regla de la casa

Una compuerta sin prueba se puede vaciar sin que nadie lo note. Cada compuerta entra con su prueba que muerde (se sabotea a propósito y debe ponerse roja).

## 6 · Ejercicio de hoy

Define una compuerta para algo que hagas a diario (por ejemplo, «no publico sin respaldo»):
1. Qué comprueba: ______
2. Cómo se ve el verde: ______
3. Cómo se ve el rojo: ______
4. Cómo se sabotea: ______

---

# La Bandita 141 · El acta: registros que no se pueden inflar

*Cuarta herramienta del taller. El acta es la lista de lo hecho, con su estado y su prueba detrás. Su valor: no se puede marcar «cumplido» sin la salida de herramienta.*

---

## 1 · La idea, con Feynman

El acta es como el cuaderno de un médico: cada visita, su fecha, su diagnóstico y su receta. Un cuaderno que dice «todo bien» sin recetas no sirve.
Aquí cada entrada tiene estado: CUMPLIDO · EN CURSO · PENDIENTE · BLOQUEADO.

## 2 · Las reglas

1. Una entrada sin salida de herramienta no es CUMPLIDO.
2. Lo que no se puede hacer aquí: BLOQUEADO con su razón medida al lado (no «pendiente» para siempre).
3. Si un estado llega a 0, su fila no se borra: 0 es información.
4. La tabla debe cuadrar consigo misma (se re-cuenta).

## 3 · Un fallo real del acta

`acta.py` borraba la fila de PENDIENTE cuando llegaba a 0, y la comprobación siguiente fallaba porque no la encontraba. La herramienta se contradecía a sí misma.
Arreglo: la fila se queda aunque sea 0, y una autoprueba de 8 comprobaciones lo cubre. Se arregla la herramienta, no el documento.

## 4 · Los estados del acta de hoy (de tu workspace)

61 entradas · 57 CUMPLIDO · 3 BLOQUEADO · 1 PENDIENTE (de tu fuente, citado con origen; no re-medido aquí).

## 5 · Por qué no se infla

- Cada cumplido tiene salida detrás.
- Los bloqueos llevan su causa.
- El re-cuento automático caza discrepancias.

## 6 · Ejercicio de hoy

Haz el acta de tu día:
```
[ ] tarea 1 · prueba: ...
[ ] tarea 2 · prueba: ...
```
Y al final: ¿cuántas tienen prueba de verdad? Esa es tu cifra honesta.

---

# La Bandita 142 · La unidad de cierre: los cuatro pasos que no se saltan

*Quinta herramienta del taller. Terminar algo no es «guardarlo»: es una unidad cerrada que no deja el archivo a medias.*

---

## 1 · La idea, con Feynman

Cerrar bien es como salir de casa: no basta con cerrar la puerta; hay que apagar la luz, cerrar la llave del agua y llevarse las llaves. Un cambio sin sus cuatro pasos deja la casa encendida.

## 2 · Los cuatro pasos

1. **Nota en CORAZON**: qué cambió y por qué (la regla queda escrita).
2. **Acta**: el documento que registra la decisión y su evidencia.
3. **Índice**: el mapa de reglas se actualiza (si no, la nota es invisible).
4. **Resello**: el sello se rehace y se encadena (si no, el archivo no cuadra).

Y después: commit, push y CI en verde.

## 3 · Por qué los cuatro juntos

- Solo la nota: la decisión se olvida.
- Solo el acta: sin regla escrita ni sello.
- Sin resello: el sello se rompe (el árbol cambió).
- Sin push: el trabajo vive en un disco que se borra.

Es «todo junto o no es cierre» (la misma regla del Lote 01–70 de la casa).

## 4 · El ejemplo real

El 12-dic se cerró la unidad de G7 y del desfase documental: nota en el CORAZON (2 notas fechadas), acta (`docs/ACTA-2026-12-12-G7-y-conteo.md`), 2 entradas en el índice, resello (`lote-2026-12-12`, 14.538 archivos, huella 4c120685… ← aa13b6a2…), y push verificado 9/9 por raw+sha256.

## 5 · Las trampas

- Resellar sin acta (prohibido por la casa).
- Acta sin sello.
- Push doble «para ver si pasa» (cancela el CI).
- Cerrar con pendientes «que se arreglan luego».

## 6 · Ejercicio de hoy

Piensa un cambio que hiciste hoy y responde:
1. ¿Está escrito en algún sitio? ______
2. ¿Tiene prueba? ______
3. ¿Está subido? ______
4. ¿Se puede deshacer? ______
Si falta alguno, no está cerrado.

---

# La Bandita 143 · El portero: prevenir, no solo registrar

*Sexta herramienta. Un registro dice lo que pasó; un portero impide que pase lo que no debe. Es la diferencia entre un diario y una puerta.*

---

## 1 · La idea, con Feynman

El portero de un edificio no apunta quién entra: decide quién entra. Un portero del taller comprueba que el entorno está apto **antes** de trabajar y se niega si no lo está.

## 2 · Qué comprueba el portero del taller (12 comprobaciones)

- Java 21 o superior (no «hay java», sino la versión).
- Gradle en el PATH.
- La plataforma android-37 con `ApiLevel=37.1` y `android.jar` válido (se abre como ZIP).
- `kotlinc`, `d8`, `aapt2`, `adb` responden (con el argumento que cada uno acepta).
- Disco ≥ 1 GB.
- Sin residuos (`*.tgz`, `*.zip` sueltos) ni candados huérfanos.
- Credenciales con permisos 600/700.
- Ninguna publicación con fallos del molde (salvo el mínimo pendiente).

## 3 · Su primera pasada cazó un falso positivo propio

`aapt2 --version` no existe (es `aapt2 version`): el portero marcaba FALLA por preguntar mal. Se corrigió el portero, no la herramienta. Lección: un chequeo también puede estar mal.

## 4 · Por qué previene y no solo registra

- Un registro te dice después «faltaba Java».
- El portero te dice antes «no empieces, falta Java» (y ahorra la hora perdida).

## 5 · Las trampas

- Un portero que nunca se ejecuta (igual que un acta que nadie lee).
- Un portero que todo lo perdona (no es portero).
- Ejecutarlo y desobedecerlo.

## 6 · En esta casa (medido)

`python3 portero-taller.py` → **VEREDICTO: LISTO · 0 errores · 0 avisos** (12 comprobaciones).

## 7 · Ejercicio de hoy

Escribe tu portero personal de arranque (3 comprobaciones antes de empezar algo importante):
1. ______
2. ______
3. ______
Y promete: si alguna falla, no empiezo.

---

# La Bandita 144 · Auditoría de una app, caso real (en 7 dimensiones)

*Aplicar todo lo aprendido a una app de verdad: la que ya auditamos hoy. Qué se miró, qué se encontró y qué veredicto salió.*

---

## 1 · El caso

AniZen (salmanbappi), árbol upstream consultado el 2026-12-31: 2.591 archivos, 53.766.885 bytes; 1.603 `.kt` en total.

## 2 · Las 7 dimensiones, con su medición de hoy

| Dimensión | Medición | Veredicto |
|---|---|---|
| 1 Arquitectura | 21 módulos incluidos en `settings.gradle.kts` | sano, modular |
| 2 Dependencias | 72 bibliotecas, 15 versiones y 6 plugins en `libs.versions.toml` · Gradle 9.9.3 | normal |
| 3 CI/CD | 6 workflows y **0 de 6 ejecutan pruebas** | bandera roja |
| 4 Seguridad | 23 declaraciones `uses-permission` en el manifest actual; secretos no recontados en esta pasada | dato parcial |
| 5 Documentación | README, CONTRIBUTING, LICENSE, CHANGELOG | completo |
| 6 Calidad | 1.508 `.kt` en `src/main` · 22 en `src/test` | conteo actual |
| 7 Salud | 59 issues abiertos (búsqueda de issues; excluye PR), push en 2026-12-31 | vivo |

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

Mi primer conteo dio «0 kt en main»: era mi `find` mal escrito. En el árbol consultado el 2026-12-31 conté 1.508 `.kt` en `src/main`. Auditar incluye auditar tus propias mediciones.

---

# La Bandita 145 · Cuando el entorno miente (falsos positivos medidos)

*Séptima herramienta. Un rojo que no es rojo, un verde que no es verde: los peores errores son los del que mide.*

---

## 1 · La idea, con Feynman

Es el reloj que se atrasa: si no lo compruebas, crees que llegas tarde cuando vas bien. Un detector roto hace lo mismo: te hace corregir lo que no estaba mal… o creer bueno lo que no lo está.

## 2 · Los casos medidos de esta casa

| Falso positivo / negativo | Cómo se descubrió | Arreglo |
|---|---|---|
| «34 enlaces muertos» en la 01 | era el backtick pegado a la URL | limpiar la extracción → 41/41 vivos |
| `aapt2` «no responde» | no tiene `--version` | usar `aapt2 version` |
| «Git 4 % del registro» (G2) | la compuerta contaba mal | arreglar la compuerta |
| Flutter «se cuelga» | era contención de candado | medir sin otros procesos: 2,9 s |
| «0 kt en main» en AniZen | `find` mal escrito | 1.508 `.kt` en `src/main` al corte 2026-12-31 |
| `NOASSERTION` = «sin licencia» | GitHub no la reconoce | leer el archivo |
| C9 «la mejor ayuda posible» | español normal, no marketing | afinar el patrón |

## 3 · La regla

Antes de «arreglar» algo por un rojo, se pregunta: **¿está bien medido?** Un rojo se reproduce dos veces y se mide con otra vía antes de tocar el objeto.

## 4 · Las trampas

- «Arreglar» debilitando la regla para que pase (lo peor).
- Confiar en un solo detector.
- Cambiar el objeto cuando el error era del instrumento.

## 5 · En esta casa (medido)

- Los casos de la tabla se corrigieron en el mismo turno y se declararon.
- La regla escrita: medir la causa, no el mensaje.

## 6 · Ejercicio de hoy

Recuerda un «no funciona» que luego era otra cosa (cable, red, dedo en el sitio equivocado):
1. Lo que parecía: ______
2. Lo que era: ______
3. Cómo lo descubriste: ______

---

# La Bandita 146 · Una propuesta que un mantenedor acepte

*Octava herramienta: el oficio de proponer. No basta con tener razón; hay que hacer fácil el «sí».*

---

## 1 · La idea, con Feynman

Proponer es como pedir un préstamo: el banco no decide si tu idea es bonita, sino si puede confiar en que la devuelves. Aquí: ¿el mantenedor puede confiar en que tu cambio no le costará horas?

## 2 · La estructura de una propuesta aceptable

1. **El problema, reproducido**: no «estaría bien», sino «al hacer X pasa Y» (con versión y pasos).
2. **La causa, medida**: el fichero y la línea (o la tabla real).
3. **La propuesta pequeña primero**: un cambio mínimo que mejora ya.
4. **El plan grande como destino**, no como primer paso.
5. **La prueba que muerde**: cómo se demuestra que el cambio arregla.
6. **Lo que no cubre**: declarado.
7. **El coste**: qué módulos toca, qué rompe.

## 3 · El tono

- Describir, no juzgar: «el CI no ejecuta pruebas», no «el CI es un desastre».
- Reconocer lo que ya está bien.
- Ofrecer el banco de pruebas.
- Respetar su decisión (puede decir no).

## 4 · Las trampas

- Proponer un PR enorme sin issue.
- Citar de memoria (verificar antes).
- Pedir permiso para todo sin aportar nada.
- Discutir cuando te piden más datos: aportarlos.

## 5 · En esta casa (medido)

- ShinKu #68: respuesta con ficheros, líneas y la pieza que falta (5ª opción), sin pedir nada.
- ShinKu #75: 9 hallazgos, cada uno con línea, hipótesis y cómo medir; sin PR.
- AniZen #117: «CI runs no test» con la medición de 0 de 6 workflows.
- Q4→B: se publica la medición y se espera a que pidan código.

## 6 · La plantilla

```
## Problema
...
## Causa (medida)
fichero:línea ...
## Propuesta
- pequeña: ...
- destino: ...
## Cómo se prueba
...
## Lo que no cubre
...
```

---

# La Bandita 147 · Qué hacer mañana con todo esto

*Cierre del taller: nada de esto sirve si mañana no se usa. Un plan de una semana, pequeño y concreto.*

---

## 1 · La idea, con Feynman

Un castillo de herramientas sin uso es un museo. El plan de mañana es el que convierte lo aprendido en costumbre: una cosa pequeña cada día.

## 2 · El plan de 7 días

| Día | Qué |
|---|---|
| 1 | Haz un respaldo de tu lector principal y verifícalo (parte 27). |
| 2 | Abre la app de extensiones: repositorios, actualizar, caída (parte 26). |
| 3 | Revisa permisos de tres apps (parte 29) y quita uno innecesario. |
| 4 | Lee un repo con la ficha de 10 minutos (parte 15). |
| 5 | Escribe un programa de 20 líneas (agenda, parte 126) y una prueba. |
| 6 | Haz un issue útil (plantilla de 7 datos, parte 70) sobre algo real. |
| 7 | Repasa tu semana: qué se quedó, qué se fue; y elige la siguiente. |

## 3 · Las reglas del plan

- Una cosa al día (no cinco).
- Con prueba (respaldar sin verificar no cuenta).
- Anotar (la libreta del taller).
- Re-medir lo hecho hace tiempo (los datos envejecen, parte 114).

## 4 · En esta casa (medido)

- 10 publicaciones: 01–09 completas con el molde (≥50.000) y la 10 en curso al cierre de esta parte.
- El taller con 20 herramientas, 13 pruebas del molde, portero LISTO.
- Todo subido y leído de vuelta.

## 5 · Lo que no se promete

No se promete que todo salga perfecto. Se promete que lo que salga tendrá fuente, fecha y prueba; y que lo que no se pudo, se dirá.

## 6 · Ejercicio de hoy

Escribe tu día 1 de mañana: ______ (una sola cosa, con su prueba).

---

# La Bandita 148 · El sello encadenado: por qué un archivo no se puede cambiar sin que se note

*Novena herramienta. Un sello es la huella del archivo entero; encadenado, es la huella que lleva dentro la del anterior. Así un cambio en el pasado se detecta en el presente.*

---

## 1 · La idea, con Feynman

Imagina un cuaderno donde cada página lleva pegado un sello con el resumen de la página anterior. Si alguien arranca una página del medio, los sellos dejan de encajar: se nota sin leer todo.
Eso es el encadenado: `huella_actual = f(contenido, huella_anterior)`.

## 2 · Cómo lo hace la casa

1. Recorre el árbol y calcula SHA-256 de cada archivo.
2. Escribe un manifiesto (`lote-AAAA-MM-DD.json` + `.tsv`).
3. El manifiesto incluye la huella del lote anterior.
4. Una compuerta compara el árbol con el manifiesto: si falta o sobra un byte, no cuadra.

## 3 · El ejemplo real

`lote-2026-12-12`: 14.538 archivos, huella `4c120685c9e6…`, anterior `aa13b6a2f624…`. Se verificó al empujar (9/9 ficheros por raw+sha256) y la compuerta G5 lo confirmó después.

## 4 · Qué NO prueba el sello

- No prueba que el contenido sea *bueno*: prueba que es *el mismo* que se selló.
- No sustituye a las pruebas: un archivo malo, bien sellado, sigue malo.
- No es una firma de autor (para eso, Sigstore en CI).

## 5 · Las trampas

- Sellar sin acta (prohibido).
- Editar después de sellar y no resellar (el sello se rompe).
- Sellar un árbol incompleto y llamarlo «roto» (la casa distingue «incompleto» de «roto»).

## 6 · Ejercicio de hoy

En tu carpeta:
```bash
find . -type f | sort | xargs sha256sum | sha256sum
```
1. Huella de hoy: ______
2. Toca un archivo y repite: ______
¿Cambió? Eso es un sello, en pequeño.

---

# La Bandita 149 · La armería: herramientas que se prueban a sí mismas

*Décima herramienta. Una lista de programas que cada uno trae su autoprueba: si una se rompe, la armería lo dice antes de que la use.*

---

## 1 · La idea, con Feynman

La armería es el estante de las herramientas con su etiqueta: qué hace cada una y su prueba. Es como una caja de llaves donde cada llave trae una nota: «esta abre la puerta del patio, probada hoy».

## 2 · Qué hay en el estante (hoy)

- Las herramientas del taller: espejo, vigía, compuertas, acta, portero, validador del molde, recortador de Meta…
- Cada una con su autoprueba o su prueba.
- Un índice (`INVENTARIO-ENTORNO.md`) generado, no escrito a mano: 25 de 25 comandos presentes.

## 3 · La regla de la armería

- Una herramienta sin prueba no entra.
- Una herramienta rota no se usa: se arregla.
- El índice se regenera (nunca se recuerda).

## 4 · El caso real

`inventario_entorno.py` se ejecuta y genera el inventario con fecha, ruta y versión de cada comando. Si un comando desaparece, el inventario lo dice en la siguiente pasada.

## 5 · Las trampas

- Herramientas duplicadas con nombres distintos.
- Una armería que nadie abre.
- Confiar en el índice de hace un mes.

## 6 · Ejercicio de hoy

Haz tu armería de 5 herramientas que uses (con su prueba en una línea):
```
1. ______ · prueba: ______
2. ______ · prueba: ______
```

---

# La Bandita 150 · El contador de herramientas: una cifra que sale de un archivo

*Undécima herramienta. El caso 31/33/84: tres números para lo mismo. La solución no fue discutir: fue un contador que define la regla y cuenta.*

---

## 1 · El problema

- `docs/CODIGO.md` decía 31 herramientas (3-nov).
- README/ARQUITECTURA decían 33.
- `tools/` tenía 84 ficheros `.py` (26.190 líneas).

Tres números reales de tres formas de contar.

## 2 · La regla declarada

> Una herramienta es un `.py` con bloque `if __name__ == "__main__"`. Lo demás son módulos que ella usa.

Medido: 81 programas + 3 módulos = 84 ficheros (82 con el contador).

## 3 · La herramienta

`contar_herramientas.py`: cuenta, lista y (con `--json`) exporta. La cifra publicada es la que devuelve el comando, no la de la memoria.

## 4 · Su prueba que muerde

Un árbol sintético: si un fichero pierde su `__main__`, deja de contarse. La prueba distingue el caso.

## 5 · La lección

Antes de corregir una cifra, define qué se cuenta. Y que lo cuente un programa, con su prueba: así el número de mañana no depende de la memoria de nadie.

## 6 · Ejercicio de hoy

Define y cuenta algo tuyo (por ejemplo, «cuántos libros he leído»):
1. Regla: ______
2. Comando o forma de contar: ______
3. Resultado: ______

---

# La Bandita 151 · El validador del molde: reglas que se ejecutan

*Duodécima herramienta. Una regla escrita en un documento se olvida; una regla escrita en un programa con pruebas se cumple.*

---

## 1 · La idea, con Feynman

El molde de las publicaciones tiene 13 comprobaciones (cabecera, mapa, FAQ, firma, meme, remate, fichas, prohibiciones, promesas, enlaces, longitud…). El validador es el que las ejecuta en vez de que alguien las recuerde.

## 2 · Sus 13 comprobaciones (C1–C13 + las nuevas)

- C1 cabecera: NN de dos dígitos + fecha.
- C2/C2b mapa: 5–12 secciones y **todas existen** de verdad.
- C3/C4/C5 firma y FAQ.
- C6 meme antes de firma; C7 remate después.
- C8 fichas: ★N con URL, fecha y licencia en su línea.
- C9 prohibidas; C10 promesas de vigilancia; C13 meta-comentarios.
- C11 enlaces del cuerpo = sección de enlaces (código excluido).
- C12/C14 longitud (máx/mín de la casa); C16 plataforma; C17 secciones nuevas obligatorias.
- C15 notas al pie con fecha.

## 3 · Lo que enseñó construirlo

Las pruebas del propio validador encontraron **fallos en el validador**: el mapa se comparaba consigo mismo, la FAQ contaba todo el documento, los conjuntos de enlaces se restaban mal. Se corrigió a sí mismo 3 veces antes de aprobar una pieza.

## 4 · Por qué muerde

- Se prueba a propósito la pieza mala (sin firma, con superlativo, con promesa): debe ponerse roja.
- 13 pruebas hoy, todas verdes.

## 5 · Las trampas

- Ajustar el validador a la pieza (en vez de la pieza al molde).
- Falsos positivos que se «arreglan» debilitando la regla.
- No ejecutarlo antes de publicar.

## 6 · Ejercicio de hoy

Toma una regla que te hayas puesto («no como frente a la pantalla») y escríbela como comprobación:
1. Cómo se mide: ______
2. Cuándo es rojo: ______
3. Cómo lo saboteas para probarla: ______

---

# La Bandita 152 · La política de enlaces por plataforma (lo que Meta permite)

*Decimotercera herramienta. Una versión por plataforma: Meta sin enlaces, privada con enlaces de confianza, pública con todos. Y la regla que lo sostiene.*

---

## 1 · La regla leída (no supuesta)

La política de propiedad intelectual de Meta dice que se retira lo que «comparte, promueve o facilita» la infracción de derechos de autor, y los enlaces fuera de su plataforma a sitios de falsificaciones. Permite lo autorizado o de uso legítimo.

## 2 · Las tres versiones

| Versión | Enlaces | Uso |
|---|---|---|
| Pública | todos (41 en la 01) | donde se permite: web, repositorios |
| Privada | solo fuentes de confianza (5) | grupos y chats privados |
| Meta | **0** | Facebook/Instagram |

## 3 · Cómo se generan (medido)

- Un script quita o conserva URLs según el clasificador (SEGURO/REVISAR/ALTO RIESGO).
- Las de Meta sustituyen la sección de enlaces por «📤 Compartir sin enlaces».
- Se verifica: Meta 0 URLs · Privada 5 · Pública 41.

## 4 · El corte medido de Meta

Meta no aceptó los 50.148 caracteres: cortó en 49.166. Por eso las Meta se recortan a 48.000 con el recortador que quita partes del cuerpo y conserva el cierre. Se documenta en `00-REGLA-DE-LONGITUD.md`.

## 5 · Las trampas

- Publicar la versión pública en Facebook.
- Creer que un índice agregador es «seguro» porque funciona.
- Recortar a mitad de frase (nunca: se quitan partes enteras).

## 6 · Ejercicio de hoy

Elige un enlace que compartirías y clasifícalo:
1. URL: ______
2. Categoría (seguro/revisar/alto): ______
3. ¿Lo publicarías en Meta? ______ ¿Por qué?

---

# La Bandita 153 · El recortador de Meta: cuando la plataforma pone el límite

*Decimocuarta herramienta. Medir el corte real, recortar con criterio y declarar lo omitido: la diferencia entre adaptarse y disimular.*

---

## 1 · El hecho medido

Publicación 01-META: 50.148 caracteres escritos; Meta la cortó exactamente al empezar «🧪 Lo que se probó» → **49.166 aceptados**.

## 2 · La decisión

Tope operativo: **48.000** (margen ~1.100). Se recorta quitando **partes enteras del cuerpo** (nunca frases), conservando el cierre (firma, meme, notas, secciones obligatorias) y con una **nota que declara** qué partes se omitieron y dónde está la completa.

## 3 · Los resultados

01 50.148→47.100 · 02 51.159→46.330 · 03 →46.463 · 04 →46.376 · 05 →46.172 · 07 →47.169. Todas validadas con `--minimo 0 --maximo 48000`: en Meta el mínimo de la casa no cabe, y se declara.

## 4 · Un fallo real durante el proceso

La 07 perdió «Cómo se verificó» porque el recortador no la reconocía como inicio de cierre. Se corrigió la lista de marcadores y se regeneró. El error quedó declarado, no escondido.

## 5 · Las trampas

- Recortar a lo bruto y perder la firma.
- No declarar lo omitido.
- Cambiar el tope de la casa (50k) para Meta en vez de declarar la excepción.
- Recortar antes de medir.

## 6 · Ejercicio de hoy

Mide lo que Meta acepta en TU cuenta con una entrada de prueba larga (o revisa una que se cortó):
1. Caracteres escritos: ______
2. Donde cortó: ______
3. Estrategia de recorte: ______

---

# La Bandita 154 · El índice maestro: que una carpeta se pueda navegar

*Decimoquinta herramienta. Cuando hay decenas de informes, el índice deja de ser un lujo: sin él, el trabajo existe y no se encuentra.*

---

## 1 · Qué es

Un solo documento que dice, por cada informe: qué repo, qué tamaño, qué estado de auditoría y dónde está. Como el índice de un libro: no es el libro, pero sin él el libro es un montón de páginas.

## 2 · Cómo se mantiene

- Se actualiza al cerrar cada repo (no al final).
- Cada fila: repo · tamaño · estado · enlace al informe.
- Los hallazgos numerados a continuación, con su estado.
- Las limitaciones de la sesión, al final.

## 3 · Por qué vale

Hoy: 14 repos de la cuenta + antigem + ShinKu oficial, y una decena de publicaciones. Sin índice, encontrar «el informe de kisara» es abrir 20 ficheros. Con él, una línea.

## 4 · La trampa

Un índice que miente (dice «auditado» cuando fue inventariado) es peor que no tenerlo: se confía y se pasa por alto. Cada fila debe distinguir **inventariado** de **auditado a fondo**.

## 5 · En esta casa (medido)

`_informes/00-INDICE.md`: tabla por repo con estado real (estructural/profunda) y los 7 hallazgos consolidados.

## 6 · Ejercicio de hoy

Haz el índice de tus notas:
```
- notas de X · 12-dic · hecho / pendiente
- ...
```

---

# La Bandita 155 · El sincronizador por API: traer el original sin clonarlo

*Decimosexta herramienta. Cuando `git` no puede (sin https en este entorno), la API de GitHub es la vía: leer el árbol, comparar y bajar solo lo que cambió.*

---

## 1 · Cómo funciona (medido)

- Lee la cabeza de la rama por API (1 llamada).
- Compara con el estado guardado (0 llamadas si no cambió).
- Si cambió: descarga el tarball y extrae a un directorio nuevo.
- Solo entonces cambia el espejo (nunca a medias).
- Guarda: cabeza, fecha, nº de ficheros.

## 2 · La prueba

- `--verificar` sin estado: sale 1 (hay cambios pendientes).
- Sincronizar: 47 ficheros en normas-de-diseno.
- `--verificar` de nuevo: sale 0 (sin cambios).
- Candado: dos a la vez no (el segundo se niega).

## 3 · Por qué es robusto

- Idempotente: repetir no rompe.
- Reanudable: si se corta, relanzar.
- Con candado: dos procesos no se pisan.
- Con lectura de la cabeza: no se baja lo que no cambió.

## 4 · Las trampas

- Confundir este sincronizador (descarga) con empujar (sube): son sentidos opuestos.
- Sin candado, dos descargas corrompen.
- Sin verificación de la cabeza, descargas de más.

## 5 · En esta casa (medido)

`herramientas/sincronizar.sh`: RAIZ=padre, candado `.sync/.lock`, estado por repo en `.sync/<repo>.json`.

## 6 · Ejercicio de hoy

Sincroniza un repo con el espejo y anota:
1. Cabeza antes: ______ 2. Cabeza después: ______ 3. Ficheros: ______

---

# La Bandita 156 · El estado vivo: no preguntar lo que se puede leer

*Decimoséptima herramienta. Un comando que responde «¿cómo está la cuenta hoy?»: repos, cabezas, issues, con fecha.*

---

## 1 · Qué responde

- Los 13 repos de la cuenta, con su cabeza de rama y la fecha del último commit.
- Los issues abiertos (y cuántos propios).
- Qué coincide con lo guardado y qué no.

## 2 · Cómo (hoy)

```bash
gh api 'users/OWNER/repos?per_page=100&sort=pushed'
gh api repos/OWNER/REPO/commits/main --jq '.sha + " " + .commit.author.date'
```

13 llamadas + 1 lista: segundos, cuota pequeña.

## 3 · Por qué vale

- Deja de preguntar «¿esto sigue así?»: se lee.
- Detecta lo que cambió desde la última vez (el espejo).
- La fecha viaja con cada dato.

## 4 · Las trampas

- Guardar el JSON sin fecha.
- Confiar en el recuerdo en vez del comando.
- Pedir más datos de los que la cuota permite (paginar sin filtro).

## 5 · En esta casa (medido)

`_trabajo/estado-vivo-2026-12-13.json`: 13 repos con cabeza y fecha, guardados hoy. Y su lección: la memoria de un repo decía «sin issues» cuando la API mostraba 6: se cree a la API con fecha.

## 6 · Ejercicio de hoy

```bash
for r in OWNER/REPO1 OWNER/REPO2; do
  echo "$r $(gh api repos/$r --jq '.pushed_at[:10]')"
done
```
1. Salida: ______ 2. ¿Coincide con tu recuerdo? ______

---

# La Bandita 157 · El comparador local↔remoto: saber si tu copia es la del servidor

*Decimoctava herramienta. Sin esto, trabajas sobre una copia y no sabes si es la buena. Con esto, en un comando: igual, cambiada, nueva o borrada.*

---

## 1 · Qué hace

Compara cada fichero local con su versión remota por **sha de blob** (el identificador exacto de git), no por tamaño:

- `=` idéntico · `M` modificado · `A` solo local · `D` solo remoto.

## 2 · Por qué por sha

Dos ficheros del mismo tamaño pueden ser distintos (un byte cambia todo). El sha lo detecta; el tamaño no. Es la misma idea que el hash de las descargas (parte 101).

## 3 · Sus modos

- `--repo/--carpeta`: un recurso.
- `--todos`: todos los repos del catálogo que tengan carpeta local.
- `--detalle`: lista cada diferencia.
- `--sincronizar subir`: empuja los A/M en un commit.
- `--sincronizar bajar`: trae los D (y los M **solo con --forzar**: pisarían trabajo local).
- `--json`: registro.

## 4 · Resultados reales de hoy

- `entorno-de-herramientas-de-trabajo`: 4 modificados ocultos → subidos (commit `c93abeac`, 4 OK) → después 0.
- `guia-bandita`: 1 modificado + 2 nuevos → subidos (`118ffc24`, 3 OK).
- Árbol upstream de ShinKu consultado el 2026-12-31: 2.350 blobs (no se comparó una copia local en esta pasada).

## 5 · Las trampas

- Sincronizar «bajar» sin pensar: sobreescribe (por eso --forzar).
- Suponer que un D es un borrado tuyo: puede ser un fichero solo remoto.
- No actualizar el catálogo cuando creas un repo nuevo.

## 6 · Ejercicio de hoy

Corre `--todos` y anota:
1. Repo con más diferencias: ______
2. ¿Es local o remoto lo que sobra? ______
3. Qué harás: subir / bajar / nada

---

# La Bandita 158 · El clasificador de enlaces: riesgo antes de publicar

*Decimonovena herramienta. Antes de compartir una lista, saber qué enlaces son fuente oficial, cuáles requieren revisión y cuáles pueden hacer que una plataforma te bloquee.*

---

## 1 · Las tres categorías (regla de la casa)

- **SEGURO**: fuente oficial del proyecto o del dato (GitHub, F-Droid, Wikidata, MusicBrainz, MDN…).
- **REVISAR**: comunidad, foro, invitación, archivo, dominio desconocido.
- **ALTO RIESGO**: agregadores de contenido no autorizado, descargas directas (`.apk`, `.exe`, `.zip`, `.torrent`), acortadores, `http://` sin cifrar.

## 2 · Por qué esas categorías

Por la política de propiedad intelectual de Meta leída hoy (se retira lo que facilita la infracción) + las prácticas habituales (descargas y acortadores ocultan destino).

## 3 · Lo medido hoy

| Fuente | URLs | Seguro | Revisar | Alto riesgo |
|---|---:|---:|---:|---:|
| Publicación 01 | 41 | 5 | 30 | **6** |
| Publicaciones 02–08 | 25 | 12 | 14 | 0 |
| Archivo (367 piezas) | 1.326 | 941 | 379 | **6** |

Los 6 de alto riesgo son los agregadores (fmhy, theindex, thewiki, wotaku, everythingmoe, privateers): por eso la versión Meta los cita sin enlace.

## 4 · Las trampas

- Creer que REVISAR es «peligroso»: no, es «hay que mirar».
- Que un dominio desconocido sea malo: no, es desconocido.
- Clasificar sin abrir el enlace cuando toca.

## 5 · Ejercicio de hoy

Clasifica 5 enlaces de tu carpeta de marcadores y decide cuáles compartirías en cada red.

---

# La Bandita 159 · El empujador por API: publicar sin git

*Vigésima herramienta. Cuando git no puede (falta el helper https), la API de git permite crear el commit y actualizar la rama. Y siempre se lee de vuelta.*

---

## 1 · Los pasos que hace

1. Lee la cabeza de la rama.
2. Lee su árbol base.
3. Sube cada fichero como blob.
4. Crea un árbol con la base + los blobs.
5. Crea el commit con padre la cabeza.
6. Actualiza la referencia (sin forzar).
7. **Lee de vuelta** cada fichero y compara tamaños.

## 2 · La mejora de hoy

Antes: atado a un repo y a una lista fija de ficheros. Ahora: `--repo`, `--raiz`, `--mensaje` y los ficheros que pidas. Y si la rama cambió mientras preparaba el commit (422), **reintenta una vez** releyendo la rama, sin forzar nunca.

## 3 · Lo que siempre hace

- No imprime el token.
- No borra nada del remoto.
- Lee de vuelta (regla B1: no se declara subido nada sin leerlo).

## 4 · Los resultados reales

- Unidades de cierre de la-bandita: `c008c88d` (9 ficheros), `3219b846` (kit), `80445369` (reglas 13–24).
- Publicación de la guía: docenas de ficheros en commits verificados.

## 5 · Las trampas

- Empujar en paralelo al mismo repo (422): de ahí el reintento.
- Olvidar la lectura de vuelta.
- Forzar la referencia (`force`): nunca.

## 6 · Ejercicio de hoy

¿Qué tres cosas comprobarías tras subir un fichero por API?
1. ______ 2. ______ 3. ______

---

# La Bandita 160 · La sonda de sincronización: una prueba que muerde en el espejo

*Vigésima primera herramienta. La sonda comprueba que el espejo de estado sabe distinguir un cambio real de un ruido: sin eso, el espejo podría decir «cambió» siempre (o nunca).*

---

## 1 · Qué comprueba (6 comprobaciones)

- Un HEAD nuevo cuenta como cambio.
- Un `pushed_at` nuevo **sin** HEAD nuevo NO cuenta (evita falsos cambios).
- Un repo que falla se anota como fallo (no «sin cambios»).
- La pasada que tiene fallos se declara parcial.
- Leer dos veces seguidas no duplica.
- Una línea corrupta del historial no invalida las demás.

## 2 · Por qué importa

Un espejo que inventa ruido hace que nadie lo lea; uno que no distingue el fallo del éxito miente. La sonda es el sabotaje permanente del espejo.

## 3 · Su forma

- Se ejecuta con `sonda_sync.py --autoprueba`: 6 comprobaciones, 0 fallos.
- Es una prueba de la prueba: si el espejo se rompe, la sonda se pone roja.

## 4 · Las trampas

- Sonda que siempre pasa (no muerde).
- Probar con datos falsos que no se parecen a los reales.
- No actualizarla cuando el espejo cambia.

## 5 · En esta casa (medido)

`autoprueba sonda_sync: 6 comprobaciones, 0 fallos` (hoy).

## 6 · Ejercicio de hoy

Piensa en algo que compruebes a menudo (¿está subido? ¿cabe?) y escribe su sonda:
1. Qué comprueba: ______
2. Cómo sabes que muerde (un caso malo): ______

---

# La Bandita 161 · La prueba de caos: matar el proceso a mitad

*Vigésima segunda herramienta. «Aguanta fallos» es una esperanza hasta que se prueba: se lanza el proceso y se mata con `kill -9` en mitad. Si el estado sigue válido, se puede declarar.*

---

## 1 · La idea, con Feynman

Es el simulacro de incendio: no esperas al incendio real para saber si las salidas funcionan; las pruebas con humo de mentira. La prueba de caos hace lo mismo con un proceso: lo mata a propósito y mira qué queda.

## 2 · Qué debe aguantar

- El JSON de estado sigue siendo válido (`jq` lo lee).
- No hay registros duplicados.
- Lo ya leído no se pierde.
- Al relanzar, continúa (no empieza de cero).

## 3 · Cómo se hace

```bash
python3 espejo.py actualizar &
PID=$!
sleep 3
kill -9 $PID
jq . estado.json && echo "estado válido tras la muerte"
```
Y se repite tres veces seguidas: la tercera es la que de verdad prueba.

## 4 · Las trampas

- Escribir el estado sin protegerlo (a medias → JSON roto).
- Matar antes de que escriba (no prueba nada).
- Matar después de que acabe (tampoco).

## 5 · En esta casa (medido)

- El estado se escribe al final de la pasada y las líneas del historial son JSONL: una línea corrupta no rompe el resto (comprobado en la sonda).
- Los procesos largos se relanzan idempotentes: la toolchain terminó EXIT=0 tras 5 intentos.

## 6 · Ejercicio de hoy

Haz tu prueba de caos con un comando que escriba un fichero: mata el proceso a mitad y comprueba si el fichero queda válido.
1. Comando: ______ 2. Quedó: válido / roto 3. Cómo lo arreglarías: ______

---

# La Bandita 162 · El certificado de un informe: quién, cuándo y con qué

*Vigésima tercera herramienta. Un informe sin firma ni fecha es un rumor con formato. El certificado lo hace verificable: autor, fecha, fuente, alcance y huecos.*

---

## 1 · Qué lleva un informe certificable

- **Qué**: el asunto en una línea.
- **Quién**: autor (persona o agente) y cómo se hizo (a mano / con IA / con herramienta).
- **Cuándo**: fecha y hora si importa.
- **Con qué**: comandos, versiones, repos y hashes consultados.
- **Alcance**: lo que cubre.
- **Huecos**: lo que no se pudo medir, con motivo.
- **Estado**: VERDE / VENTANA / ROJO.

## 2 · Por qué no basta con «lo revisé»

«Lo revisé» no se puede repetir ni refutar. «Ejecuté pytest en el commit X y dio 13 passed» sí.

## 3 · El certificado en esta casa

Los informes del taller citan: fecha, commit, salida y límites. Ejemplo: «09: 50.083 caracteres · VERDE · medido el 15-dic».

## 4 · Las trampas

- Firma sin fecha (o fecha sin firma).
- Alcance elástico («revisé todo» sin lista).
- Huecos omitidos (el informe parece completo).
- Estado inventado («todo verde» sin salida).

## 5 · Ejercicio de hoy

Firma tu último informe (aunque sea una nota para ti) con el certificado completo de la sección 1.

---

# La Bandita 163 · El plan del día: lo de hoy, no lo de anteayer

*Vigésima cuarta herramienta. Un plan que no tiene fecha es una lista de deseos. El plan del día dice qué toca hoy, qué quedó y qué se movió desde ayer.*

---

## 1 · Qué contiene

- Lo pendiente de ayer (con estado).
- Lo de hoy (priorizado).
- Lo cambiado desde la última pasada (el espejo lo detecta: commits, issues, releases).
- Lo bloqueado, con su razón.

## 2 · Por qué no vale el plan de anteayer

- Un repo puede haberse movido (issues cerrados, releases nuevas).
- Un pendiente puede estar ya resuelto (o empeorado).
- El plan viejo repite trabajo hecho y omite lo nuevo.

## 3 · Cómo se regenera

1. Lee el estado vivo (API, con fecha).
2. Compara con el plan anterior.
3. Marca: hecho / sigue / nuevo / bloqueado.
4. Ordena por impacto.

## 4 · Las trampas

- Plan sin fecha.
- Marcar «hecho» sin salida de herramienta.
- Copiar el de ayer.

## 5 · En esta casa (medido)

- El plan de hoy: `plan.py` no resucita issues cerrados (autoprueba 13 comprobaciones).
- El censo anterior registró AniZen 36 abiertos y ShinKu 6; el corte por API del 2026-12-31 da AniZen 59 y ShinKu 13 (solo issues, sin PR).

## 6 · Ejercicio de hoy

```
Plan de hoy (fecha: ______)
[ ] ______ (estado: ______)
[ ] ______ (estado: ______)
Bloqueado: ______ (razón: ______)
```

---

# La Bandita 164 · La bitácora del taller: memoria entre sesiones

*Vigésima quinta herramienta. Lo que no está escrito se pierde entre sesiones. La bitácora es una línea por sesión: qué se hizo, qué falló y qué quedó a medias.*

---

## 1 · La forma

```
2026-12-15 · sesión 12 · se cerró la 08 (50.025) y la 09 (50.083); la 10 en 43.434
   falló: el patrón de ensamblado dejó fuera dos partes (corregido)
   queda: la 10 a 6.566 del mínimo; la 11 por empezar
```

## 2 · Por qué una línea por sesión

- Barato: 1 minuto.
- Recuperable: al volver, lees la última línea y sabes dónde estás.
- Honesto: el fallo queda escrito (el de hoy, el patrón mal, se anotó).

## 3 · Regla

- Se escribe al cerrar, no al recordar.
- Con fecha.
- Con el fallo, si lo hubo (no solo el éxito).

## 4 · Las trampas

- Bitácora que solo apunta éxitos (entonces miente).
- Sin fecha (no sirve para comparar).
- Al final del proyecto (ya no hay memoria).

## 5 · En esta casa (medido)

`espejos/cambios.jsonl`: una línea por cambio de estado, con hora, repo y campo. Y `PROGRAMA-2026-12-13.md`: el programa con sus fases y estados.

## 6 · Ejercicio de hoy

Escribe la bitácora de hoy (una entrada, con un fallo real si lo hubo):
```
______ · ______
  hice: ______
  falló: ______
  queda: ______
```

---

# La Bandita 165 · El mapa del taller completo (25 herramientas)

*Última pieza de esta serie: el estante entero en una tabla. Cada herramienta, qué hace y qué la prueba.*

---

## 1 · El estante

| # | Herramienta | Qué hace | Su prueba |
|---|---|---|---|
| 1 | `espejo.py` | estado de 13 repos por API, historial JSONL | autoprueba 12 |
| 2 | `sonda_sync.py` | sabe si el espejo distingue cambio de ruido | 6 comprobaciones |
| 3 | `vigia_issues.py` | busca el commit que cierra, no el síntoma | 16 |
| 4 | `compuertas` (vara) | 21+ puertas de una casa de reglas | 110 pruebas |
| 5 | `acta.py` | registra con estado y no borra filas en 0 | autoprueba 8 |
| 6 | `portero-taller.py` | 12 comprobaciones antes de trabajar | LISTO hoy |
| 7 | `validador_publicacion.py` | 13 comprobaciones del molde | 13 pruebas |
| 8 | `clasificar_enlaces_meta.py` | riesgo de enlaces por plataforma | corrido hoy |
| 9 | `recortar_meta.py` | recorta Meta al corte medido (48k) | 8 piezas |
| 10 | `empujar_carpeta.py` | sube carpeta por API + lectura de vuelta | 10+ pushes |
| 11 | `empujar_por_api.py` | sube ficheros concretos, genérico | compila |
| 12 | `comparar.py` | local vs remoto por sha de blob | 13 repos |
| 13 | `sincronizar.sh` | remoto → local, con candado | 47 ficheros |
| 14 | `ojo_indices.py` | rastrea índices a profundidad acotada | 124 enlaces |
| 15 | `clasificar_arbol.py` | árbol de 3 ramas (actual/viejo/beta) | 115/6/3 |
| 16 | `verificar_enlaces.py` | enlaces de la guía maestra | 141 URLs |
| 17 | `contar_herramientas.py` | la cifra desde un archivo | 2 pruebas |
| 18 | `retomar.sh` | reanudar tras apagón | ejecutado hoy |
| 19 | `portero-taller.py` | (véase 6) | |
| 20 | `validar_publicacion.py` | (véase 7) | |
| 21 | `inventario_entorno.py` | el entorno, generado | 25/25 |
| 22 | `doctor.py` | diagnóstico del taller | LISTO |
| 23 | `v2/*` (bancos) | pruebas de lógica portada (15 bancos) | JUnit consola |
| 24 | `ojear.py` | estado real de issues propios | vivo |
| 25 | `plan.py` | el plan de hoy, no el de ayer | 13 |

*(Se cuentan los programas; los números de prueba son los que cada uno imprime hoy.)*

## 2 · Lo que comparten

- Salida de herramienta como prueba.
- Fecha al lado del dato.
- Fallan en voz alta, no en silencio.

## 3 · Lo que no son

No son la app: son el taller de verificación. No publican nada en repos ajenos sin permiso. No sustituyen tu criterio.

## 4 · La regla del estante

Una herramienta sin prueba no entra. Una rota no se usa: se arregla. El índice se regenera (nunca se recuerda).

## 5 · Ejercicio de hoy

Elige tres del estante y léelas (su docstring dice qué hacen). ¿Cuál usarías mañana?
1. ______ 2. ______ 3. ______

## 6 · Cómo se instala el taller en otro teléfono

1. Termux (o AntiGem) con `git`, `python`, `gh` y `jq`: `pkg install git python gh jq`.
2. Autenticar `gh`: `gh auth login`.
3. Traer el taller: `gh repo clone Alex17273747576777/entorno-de-herramientas-de-trabajo` (o tu propio fork).
4. Entrar en `taller-herramientas/` y ejecutar el portero: `python3 portero-taller.py` (debe decir LISTO).
5. Configurar las rutas con variables, no con memoria: `ESPEJO_TOKENS`, `ARBOL_ENTRADA`, `GUIA_DIR` (cada herramienta tiene la suya).
6. Primera pasada segura: `python3 espejo.py --autoprueba` (no toca la red de verdad: es la prueba).
7. Y solo entonces, la pasada real.

En 10 minutos tienes el mismo taller, y con las mismas reglas: cada herramienta con su prueba y cada dato con su fecha.

Y una última cosa: si alguna herramienta de este estante no te sirve, no la uses; si una te miente, repórtalo con su salida; y si mejoras alguna, mándala de vuelta con su prueba. El taller no es mío: es de quien lo use con cuidado.
Y recuerda: el objetivo de este taller no es tener muchas herramientas, sino que cada cosa que publiques tenga detrás una salida que la sostenga.
Ese es el criterio: la salida primero, la opinión después.
Ese es el criterio que sostiene todo el estante: la salida de la herramienta primero, y la opinión solo después de que hable la medida.

---

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-15 con la parte 138, medida con `wc -m`.
- El espejo de la casa se ejecutó hoy con su autoprueba (12 comprobaciones, 0 fallos) y una pasada real de 13 repos.
- Se valida con `validar_publicacion.py` en cada pasada.

## ❓ Preguntas frecuentes

**1 · ¿Qué es un espejo de estado?**
Un registro de lo que declara cada repo (cabeza, issues, release) con su fecha, que sirve para saber qué cambió sin descargar nada.

**2 · ¿Puedo copiar estas herramientas?**
Sí: su código está en el taller del repositorio (con su licencia).

**3 · ¿Necesito un servidor?**
No: son scripts que corren en el teléfono o en un runner.

**4 · ¿Qué es una compuerta?**
Una comprobación que detiene la línea: si no pasa, no se publica.

**5 · ¿Por qué el acta es importante?**
Porque cada cosa hecha tiene su salida de herramienta detrás: sin eso, es una promesa.

**6 · ¿Qué hago si una herramienta falla?**
Se lee su salida, se anota el fallo con su causa y se corrige: su rojo desmiente sin discusión.

## ⚖️ Veredicto

- **Afirmable**: el espejo y su autoprueba funcionan hoy (medido).
- **Hipótesis**: que copiarlas sirva en otros teléfonos.
- **No se sabe**: cuántos las usarán; no se promete.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan el vigía, las compuertas y el acta.
- No se ha probado en otros aparatos.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/antigem/antigem (la casa)
- https://github.com/Alex17273747576777/entorno-de-herramientas-de-trabajo (el taller)

---

—¿Y si el espejo se equivoca?
—Se corrige con la salida de la herramienta, no con la memoria.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: un espejo que no miente vale más que un informe que promete.

---

**Nota del corte (15-dic):** décima publicación, abierta con la parte 138; crece hasta el rango de la casa.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 10 · El taller de la casa: herramienta
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 10 · El taller de la casa: herramienta
- 🪞 **espejo o copia** · 1 vez/veces · primera vez en: Publicación 10 · El taller de la casa: herramienta
- 🧾 **constancia o recibo** · 2 vez/veces · primera vez en: Publicación 10 · El taller de la casa: herramienta
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 10 · El taller de la casa: herramienta
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 10 · El taller de la casa: herramienta
- ★ **estrella o valoración** · 1 vez/veces · primera vez en: 2 · Sus 13 comprobaciones (C1–C13 + las nuevas)
- 📤 **compartir** · 1 vez/veces · primera vez en: 3 · Cómo se generan (medido)
- 🧪 **prueba o medición** · 1 vez/veces · primera vez en: 1 · El hecho medido
- ⚖️ **veredicto** · 1 vez/veces · primera vez en: ⚖️ Veredicto
- 🕳️ **hueco declarado** · 1 vez/veces · primera vez en: 🕳️ Huecos declarados
- 🔁 **actualización o repetición** · 1 vez/veces · primera vez en: 🔁 Actualización

Este índice se genera del texto de la pieza (`anotar_emojis.py`): no se copia de otra lista.


**Nota de la versión privada (15-dic):** 0 enlace(s) se citan por nombre por no ser fuente oficial; la lista completa está en la versión pública.

## Cobertura de formatos de lectura y video: manga, manhwa, manhua, doujinshi, comics, novelas ligeras, novelas visuales, anime, donghua, series, películas, doramas, +18 (animado y real)

Esta pieza **cuenta paquetes en español por sede, no formatos**: el índice de cada sede declara idioma (o nombre de idioma), no el formato de la obra. La distinción de formato se anota **solo cuando el propio índice o el nombre del paquete/fuente la declaran**, con la misma vara que el tipo de fuente: es una anotación de esta casa, no una certificación.

| Categoría | ¿Qué cubre en esta pieza? | Dónde se ficha | Nota metodológica |
|---|---|---|---|
| **Manga** | Obras de historieta japonesa (shonen, seinen, shojo, josei, kodomo, 4-koma, etc.) | Tabla manga (público, META, PRIVADA) | Formato genérico del catálogo; se anota **(manga)** solo cuando el nombre del paquete lo sugiere o el índice lo declara. |
| **Manhwa** | Historieta coreana (webtoon vertical, formato tradicional) | No declarado por ningún paquete en español al corte | Hueco: ningún paquete de la pieza declara *manhwa* en su nombre ni en `language`. Quien lo busque debe revisar la lista de fuentes de cada paquete. |
| **Manhua** | Historieta china | SamuraiScan (`manhuaonline`) | Único caso con **(manhua)** explícito en el nombre del paquete. |
| **Doujinshi** | Comics de aficionados, obras derivadas, fan-works (incl. adulto) | E-Hentai, Hitomi (sede menor Cursed) | Anotado **(doujinshi)** + contenido adulto declarado. No certifica autoría ni legalidad. |
| **Comics** | Cómics occidentales, indie, formato página | Mangas Sin Censura, Lector Hentai, orígenes MangaDex | Sin declarar salvo lo que diga el índice; **doujinshi son comics de aficionados** por definición. |
| **Novelas ligeras (LN)** | Texto fluido con ilustraciones, típicamente serializado | Tabla novelas (público, META, PRIVADA) | Índice LNReader no declara formato por plugin; se infiere del nombre del plugin. |
| **Novelas visuales (VN)** | Texto + imágenes + decisiones (ren'ai, ADV, NVL) | No hay plugins específicos declarados en español | Hueco: ningún plugin de novela declara *visual novel* en su identificador. |
| **Anime** | Animación japonesa (TV, OVA, ONA, película, especial) | Tabla anime (público, META, PRIVADA) | 45 paquetes dedicados `.es.` en Project Nox; formato implícito en `animeextension`. |
| **Donghua** | Animación china | MundoDonghua | Anotado **(fansub)** por ser animación; índice no distingue donghua vs anime. |
| **Series / Películas** | Video live-action, cine, TV general | Cine24h, CineCalidad, Cuevana, PelisPlusHD, etc. | Anotados **(agregador)** por ser video no-animado genérico. |
| **Doramas** | Drama live-action asiático (K-drama, J-drama, C-drama) | AsiaLiveAction, Doramasflix, Doramasyt, EnNovelas, Pandrama | Anotados **(agregador)**; no hay fansub dedicado en la pieza. |
| **+18 Animado** | Hentai, ecchi, animación adulta | Hentaijk, Hentaila, HentaiTk, Samato's Den, TioanimeH, VeoHentai | Anotados **(fansub)** + contenido adulto declarado. |
| **+18 Real** | Video adulto live-action | LocoPelis, MhdFlix, Latanime (parcial) | Anotados **(agregador)** + contenido adulto declarado. |

**Principios de esta casa:**
1. **Formato ≠ procedencia ≠ autorización.** La anotación de formato (ej. *manhua*) no certifica la región de la obra ni su licencia. Un paquete puede traer manhua chino traducido por un fansub español y publicarse en una sede sin licencia.
2. **Evidencia del índice.** Solo se anota lo que el índice declara (`language`, nombre de paquete, `content_type` si existe) o lo que el nombre del paquete/fuente hace explícito. La ausencia es un **hueco declarado**, no una afirmación negativa.
3. **Separación de columnas.** El formato se anota aparte del **tipo de fuente** (oficial/fansub/scanlation/agregador) y del **contenido adulto**, porque cada pregunta tiene su propia evidencia en el índice.
4. **Manhwa pendiente.** Al corte, **ningún paquete en español declara *manhwa* ni *webtoon coreano***. Quien lo busque debe inspeccionar la lista de fuentes de cada paquete o recurrir a lectores especializados (ej. Neko para MangaDex, que sí trae manhwa).
5. **Novelas visuales.** El catálogo LNReader no distingue LN de VN en sus plugins; se ficha todo como novela ligera salvo que el nombre del plugin declare *visual novel* (ninguno lo hace hoy).

## Censo del Proyecto Nox — Extensiones en español

**Corte:** 1 de enero de 2027, 07:45 AST · **Fuentes:** índices del día de ProjectNox-org (manga-extensoes, anime-extensoes, novel-extensoes).

### Resumen global
- Total en español, todos los índices de ProjectNox-org: manga **152** + anime **45** + novela **25** = **222**.
- Dedicadas (.es.): manga 143, anime 45, novela 25 → **213**
- Alcance general (.all.): manga 9, anime 0, novela 0 → **9**
- Adulto (nsfw=1): manga 37, anime 10, novela 0 → **47**
- Versiones: manga 1.6.0 a 1.6.9 · anime 16.115 a 16.86 · novela 1.0.0 a 2.5.0
- Idiomas de fuentes manga: es (155), en (7), pt-BR (5), fr (2), tr (1), ru (1), de (1), th (1). Anime: es (46). Novelas: Español (25).
- Fuentes por entrada (manga): mínimo 1, máximo 5, media 1.1.

Ver detalle completo por extensión en `25-censo-project-nox-espanol.md`.
