# Publicación 08 · Datos y verdad: cómo no dejarse engañar por un número

⏱️ Tiempo estimado de lectura atenta: 43–46 minutos

La Bandita · 15 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🔢 Una cifra verificable
├── 🧾 Lo que se probó
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La octava guía de La Bandita: la parte de leer números sin que te mientan. Porcentajes, promedios, fechas, benchmarks y las trampas que todos cometemos al citar una cifra.

**Qué se verifica aquí.** Cada regla se aplica a un caso que ya pasó en esta casa: el 31/33/84 de las herramientas, el 4.096 MB frente a 1.982 MB de memoria, una fecha de muerte con dos valores, un +26 que era 74.

**Qué se aprende.** A pedir la fuente de un número, a desconfiar de una tabla cuando cambia el denominador, a leer una fecha con su zona horaria, a distinguir media de mediana y a no repetir un benchmark fuera de su escenario.

**A quién le sirve.** A cualquier lector (o programador) que cita cifras cada día, y a quien redacta informes que otros van a repetir.

**Qué NO encontrarás.** Fórmulas sin ejemplo, ni estadística académica: lo justo para no ser engañado, con los errores de la casa al lado.

---

# La Bandita 92 · Una cifra verificable

*Una cifra sin fuente es una opinión con número. Esta parte enseña a convertir cualquier número en dato (o a descartarlo).*

---

## 1 · La idea, con Feynman

Una cifra es como un billete: vale si alguien puede cambiarlo por algo. La pregunta que lo cambia: **¿de dónde sale?**
Si la respuesta es «lo leí en algún sitio», el billete es de juguete.

## 2 · Los cuatro datos que toda cifra necesita

1. **Qué mide** (no «usuarios»: usuarios de qué, dónde, cuándo).
2. **Quién lo midió y cómo** (método).
3. **Cuándo** (fecha del dato, no de la publicación).
4. **Cuántos casos** (el denominador).

Con los cuatro, se puede repetir. Sin uno, es un rumor.

## 3 · Los tres filtros

- **¿Se puede repetir?** (un comando, una fuente abierta).
- **¿Coincide con otra medición independiente?** (dos fuentes mejor que una).
- **¿Qué se dejó fuera?** (el hueco declarado).

## 4 · Ejemplos reales de la casa

- «31 herramientas, 33 herramientas, 84 ficheros»: tres números reales de cosas distintas; el bueno salió del comando (`contar_herramientas.py`: 81 programas + 3 módulos).
- «4.096 MB de swap»: real, y no resolvió el build; el techo era otro (1.982 MB de RAM).
- «+26 llamadas» que resultó 74: un número aproximado citado como exacto.

## 5 · Las trampas

- Citar una cifra de otra fecha como si fuera de hoy.
- Confundir el número del documento con el de la realidad.
- «Aproximadamente» usado para no medir.
- Una cifra sin denominador («3 de 5» ≠ «3 de 5.000»).

## 6 · El criterio de la casa

Ninguna cifra va de memoria: sale de un fichero o de un comando con su fecha. Donde no se midió, se dice «no medido». Un hueco declarado vale más que un dato inventado.

## 7 · Ejercicio de hoy

Coge una cifra de un anuncio o de un vídeo:
1. La cifra: ______
2. Qué mide: ______
3. Quién/cómo: ______
4. Cuándo: ______
5. ¿Se puede repetir? ______
Veredicto: dato / adorno.

---

# La Bandita 93 · Tablas que mienten (y cómo pillarlas)

*Una tabla parece la forma más honesta de dar datos. Puede mentir sin una sola cifra falsa: basta con cambiar el denominador, el orden o lo que se compara.*

---

## 1 · La idea, con Feynman

Una tabla es una balanza: el número es el peso y la columna es el platillo donde se pone. Si cambias el platillo, cambia el veredicto aunque el número sea el mismo.

## 2 · Las cinco trampas

1. **Denominador escondido.** «3 de 5 fallan» no es lo mismo que «3 de 5.000». Se pregunta siempre: ¿de cuántos?
2. **Promedio sin distribución.** «Media de 2 segundos» puede ser 2 s en todos o 0,01 s en 999 y 2.000 s en uno.
3. **Comparar peras con manzanas.** Dos apps «más rápidas» medidas en teléfonos distintos.
4. **Sumar porcentajes.** 50 % + 30 % no es 80 % si los grupos son distintos.
5. **Eje cortado.** Un gráfico que empieza en 98 hace parecer enorme una diferencia de 1.

## 3 · La tabla que pasó en esta casa

| Qué | Qué decía | Qué era |
|---|---|---|
| Herramientas | 31 (un documento) · 33 (otro) | 84 ficheros, 81 programas + 3 módulos (medido con el comando) |
| Volumen | «+26 llamadas» | 74 al contarlas |
| Memoria | «4 GB de swap» | real, pero no resolvió: el techo era otro |
| Piezas | «5 discos después de su muerte» | 3 con fecha comprobable; uno solo dice «2015» (no se afirma) |

## 4 · Cómo leer una tabla

1. Lee el título: ¿qué se compara exactamente?
2. Busca el total y el denominador.
3. Mira el orden: ¿está ordenada a favor de una conclusión?
4. Comprueba una fila: ¿de dónde sale?
5. Repite: ¿sale lo mismo con otra fuente?

## 5 · Las trampas al hacer tú una tabla

- Elegir columnas que favorecen tu tesis.
- Ocultar las filas que no encajan.
- Mezclar fechas distintas sin decirlo.
- Redondear siempre hacia arriba.

## 6 · En esta casa (medido)

El contador de herramientas se hizo porque tres documentos decían tres cifras distintas. La regla nueva: **toda cifra publicada sale de un archivo o comando**, y las tablas dicen su corte.

## 7 · Ejercicio de hoy

Coge una tabla de una noticia:
1. ¿Qué compara? ______
2. ¿Cuál es el total o denominador? ______
3. Una fila que comprobarías: ______
4. ¿La ordenan a favor de algo? ______

---

# La Bandita 94 · Fechas y zonas horarias (y por qué se pierde la medianoche)

*Toda cifra tiene fecha y toda fecha tiene hora. Sin hora y sin zona, «hoy» es un dato que se rompe a medianoche.*

---

## 1 · La idea, con Feynman

Una fecha es una dirección: día, mes, año… y dónde estabas cuando lo dijiste. «El 15 a las 23:00» en Santo Domingo es «el 16 a las 04:00» en Madrid: el mismo momento, dos días distintos.

## 2 · Los tres formatos que se confunden

- **2026-12-15** (ISO): año-mes-día. Sin ambigüedad: el mejor.
- **15/12/2026** (día/mes): en EE. UU. sería 12/15/2026: misma cosa escrita al revés.
- **15-dic** (corto): sin año, sirve en notas recientes.

Regla: en un documento serio, ISO o fecha larga («15 de diciembre de 2026»). Nunca «12/15» a secas.

## 3 · Las zonas horarias

- UTC: referencia mundial.
- AST (Santo Domingo): UTC-4.
- Un commit a las 23:30 AST es del día siguiente en UTC (03:30Z).

Por eso los logs y los commits usan UTC, y las notas humanas usan la hora local con su nombre.

## 4 · Las trampas reales

- Un sello de archivo que dice «13-dic» cuando el trabajo se hizo el «14-dic» porque se guardó en UTC.
- Un reporte «de hoy» que es de ayer en otra zona.
- Un deadline «el 15» sin hora: ¿antes de cenar de quién?
- Un commit a medianoche que cae en otro día.

## 5 · En esta casa (medido)

- El archivo usa `fecha_casa` (Santo Domingo) para fechar sus documentos, y UTC para los logs de procesos.
- La verificación de hoy: `date -u` dio 2026-12-15T10:30Z (martes 15, 06:30 en Santo Domingo) cuando el dueño escribió «ya amaneció»: la diferencia de 4 horas es exactamente la zona.
- Un dato con dos fechas de muerte (la 06): se declaran las dos, no se elige una.

## 6 · Regla de la casa

Toda nota lleva fecha: `(14-dic)` o `2026-12-15`. Toda medición lleva hora si la fecha puede cambiar a medianoche: `2026-12-15T10:30Z`.

## 7 · Ejercicio de hoy

1. La hora de tu teléfono ahora: ______
2. En UTC: ______ (resta 4 si es AST)
3. Si un commit dice 2026-12-16T02:00Z, ¿qué día fue en tu casa? ______

---

# La Bandita 95 · Estadística de bolsillo (la que sirve para decidir)

*Cinco ideas, cero fórmulas: con esto no te engañan y no engañas.*

---

## 1 · La idea, con Feynman

La estadística es el arte de resumir muchos casos en pocos números **sin perder lo que importa**. Como resumir un libro en su título: útil si el título es fiel, peligroso si no.

## 2 · Las cinco ideas

### 1 · Media y mediana
- Media: suma dividida entre casos. Se la lleva un extremo.
- Mediana: el del medio. Más robusta.
- Cuando se miden tiempos o tamaños, mira las dos: si la media es mucho mayor que la mediana, hay un caso extremo.

### 2 · Distribución, no solo el centro
Dos grupos con la misma media pueden ser muy distintos: 10,10,10 y 0,10,20 tienen media 10. Se mira también el mínimo y el máximo.

### 3 · Porcentaje con su base
«El 50 % falla»: ¿de cuántos? Con 2 casos, el 50 % es 1.

### 4 · Correlación no es causa
Dos cosas que suben juntas no se causan: los helados vendidos y los ahogados suben con el calor (la causa es el calor).

### 5 · Muestra pequeña, conclusión pequeña
Con 5 casos no se afirma nada del mundo; con 5.000, se afirma algo con cuidado.

## 3 · Una tabla de ejemplo

| Grupo | Media | Mediana | Mín | Máx |
|---|---:|---:|---:|---:|
| A | 10 | 10 | 10 | 10 |
| B | 10 | 10 | 0 | 20 |

La misma media, dos mundos: B tiene un caso de 20 y uno de 0.

## 4 · En esta casa (medido)

- RAM: se cita el total (3,8 GB) y el disponible (~750 MB): dos números, no uno.
- El build: media de intentos y el techo real (el peor caso, el OOM): el peor caso es lo que decide.
- Piézas con 46 KB y 27 KB útiles: el tamaño bruto y el útil, los dos.

## 5 · Las trampas

- Un solo número para describir un conjunto.
- Promedios de grupos distintos.
- Porcentajes que suman >100 %.
- Gráficos con eje cortado.

## 6 · Ejercicio de hoy

Coge cinco tiempos de algo que hagas (5 páginas que abriste), apunta:
1. Tiempos: ______
2. Media: ______ 3. Mediana: ______ 4. Peor: ______
¿Dónde está la diferencia entre media y mediana?

---

# La Bandita 96 · Benchmarks: cuándo un número no vale nada

*«X es 3× más rápido»: la frase más repetida y la más difícil de comprobar. Esta parte enseña qué tiene que declarar un benchmark para valer.*

---

## 1 · La idea, con Feynman

Un benchmark es una báscula para comparar: pesa dos cosas con la misma balanza. Si una se pesa en la de la farmacia y otra en la del mercado, la comparación es un cuento.

## 2 · Lo que todo benchmark honesto declara

1. **Qué se mide** (tiempo de arranque, memoria, latencia de página…).
2. **El aparato** (modelo, RAM, versión de Android).
3. **La versión de cada app** (la misma que se compara).
4. **El escenario** (con biblioteca vacía o con 40.000 entradas; en frío o en caliente).
5. **El método** (cuántas repeticiones, cómo se toma el tiempo).
6. **Los números en bruto**, no solo el porcentaje.
7. **Qué no cubre**.

Con los siete, se puede repetir. Con cinco, es publicidad.

## 3 · Las trampas clásicas

- **Primera ejecución** (JIT, caché fría): siempre más lenta; se descarta o se declara.
- **Teléfono caliente**: el rendimiento baja; el thermal throttling existe.
- **Otra app en segundo plano**: contamina la medida.
- **Un solo intento**: la varianza manda; mínimo 3, mejor 5.
- **Escenario elegido a favor**: medir con 10 entradas cuando la queja es con 40.000.
- **El X20 prometido sin escenario**: sin aparato, versión y escenario, no es un dato.

## 4 · Los tres estados de una medida

- **Medido**: salió un número con el método declarado.
- **Estimado**: se razona pero no se ejecutó → se dice.
- **No medido**: no se probó → no se afirma.

La casa no publica X6–X20 del motor de ShinKu: está abierto el issue #75 con 9 puntos y cómo medirlos, porque aquí no se puede compilar (daemon de Gradle sin arrancar por RAM). Esa es la respuesta honesta.

## 5 · Cómo leer un benchmark ajeno

1. Busca el aparato y la versión.
2. Mira qué se midió exactamente.
3. ¿El escenario es el tuyo?
4. ¿El número bruto está o solo el porcentaje?
5. ¿Lo repitió alguien?

## 6 · En esta casa (medido)

- Gradle: `gradlew --version` funciona; el daemon no arranca con 3,8 GB de RAM. Medido varias veces, declarado como límite.
- El espejo: 13 repos en ~20 s con la cuota calculada (no estimada) en el COMO-SE-PROGRAMA.
- Flutter: 2,9 s medidos con `time` cuando se dejó de competir por el candado.

## 7 · Ejercicio de hoy

Coge un «X es más rápido» de un video:
1. Aparato: ______ 2. Versión: ______ 3. Escenario: ______
4. Número bruto: ______ 5. ¿Lo repetirías? ______
Veredicto: dato / adorno.

---

# La Bandita 97 · Comparar dos versiones de una app (sin perderte)

*Actualizaste y algo cambió. ¿Mejoró, empeoró o solo cambió? Esto enseña a comparar versiones con evidencia.*

---

## 1 · La idea, con Feynman

Comparar dos versiones es como comparar dos fotos de la misma calle en días distintos: para saber qué cambió, se miran las dos con la misma luz, no una de día y otra de noche.

## 2 · Qué se compara

| Aspecto | Cómo |
|---|---|
| Versión y fecha | `versionName`/`versionCode`, changelog |
| Tamaño del APK | bytes, antes y después |
| Funciones | lo que hacía y ya no, lo que no hacía y ya hace |
| Fallos | el que te tocó a ti: ¿sigue? |
| Memoria | `dumpsys meminfo` en ambas |
| Estabilidad | ¿se cierra igual? |

## 3 · El método

1. Guarda el APK anterior (si no, no hay con qué comparar).
2. Lee el changelog: lo que el autor declara.
3. Prueba tu caso concreto en ambas versiones.
4. Mide: tamaño, memoria, tiempo de arranque.
5. Anota: «antes hacía X, ahora hace Y».

## 4 · Las trampas

- Comparar de memoria («antes iba más rápido»): sin el APK viejo no hay comparación.
- Una sola versión de prueba no es tendencia: mira releases intermedias.
- El changelog puede omitir cosas (no es mentira, es un resumen).
- Atribuir un fallo a la app cuando es la extensión o la red.

## 5 · En esta casa (medido)

- ShinKu 2.8.8 → 2.8.9: la memoria del proyecto declara OK de compile/tests en `2.8.9` (su propia afirmación, fechada en su documento).
- El issue #70 de ShinKu: en `main` no corre ningún test y hay 16 violaciones de formato: un dato de versión concreta, no una impresión.
- La comparación se cita con el commit cuando se puede.

## 6 · La ficha de comparación

```
App:        ...      Vieja: ... (fecha)   Nueva: ... (fecha)
Tu caso:    ...
Antes:      ...      Ahora: ...
Tamaño:     ... → ...   Memoria: ... → ...
Veredicto:  mejoró / igual / empeoró / no comprobado
```

## 7 · Ejercicio de hoy

Compara la versión que tienes con la última (sin instalar nada aún): lee el changelog y anota tres cosas que cambian y una que no sepas si cambió.

---

# La Bandita 98 · Leer un informe sin creerlo (y sin rechazarlo)

*Un informe de un proyecto, de una auditoría o de una noticia: casi siempre mezcla hechos, inferencias y opiniones. Separarlos es la habilidad.*

---

## 1 · La idea, con Feynman

Un informe es una sopa: hechos sólidos, opiniones suaves y alguna suposición que nadie ha probado. Se lee con cuchara: se separa lo que flota (lo comprobable) de lo que se hunde (lo que solo se cree).

## 2 · Las tres capas

1. **Hechos**: «el push fue el 15-dic», «el 404 es de este enlace». Se pueden comprobar.
2. **Inferencias**: «probablemente el autor lo abandonó». Razonables, no comprobadas.
3. **Opiniones**: «es una gran app». Del autor, no del mundo.

Un buen informe las marca; uno malo las mezcla en la misma frase.

## 3 · Las preguntas al leer

- ¿Quién lo escribió y con qué interés?
- ¿Cada cifra tiene fuente y fecha?
- ¿Lo que dice se puede repetir?
- ¿Qué no menciona? (el hueco suele ser lo importante)
- ¿Distingue «no lo encontré» de «no existe»?

## 4 · En esta casa (medido)

- El informe de la v1 decía «Gradle falta, Java 11»; la medición del 2026-12-31 dio Gradle 9.9.4 y OpenJDK 21.0.13.1: un informe puede envejecer en horas.
- Una tabla de la casa dio «31 herramientas» y otra «33»; la cifra buena salió del comando (81+3).
- El hueco «31 vs 33 no tiene acta» se declara: no se inventa la explicación.

## 5 · Cómo escribir uno (si te toca)

- Cada afirmación con su evidencia al lado.
- Separar lo medido de lo supuesto con secciones o etiquetas.
- Listar los huecos al final.
- Fechar el corte.

## 6 · Ejercicio de hoy

Abre un informe cualquiera (una review, un post-mortem) y marca:
1. Un hecho: ______
2. Una inferencia: ______
3. Una opinión: ______
Con eso ya lo lees mejor que su autor a veces.

---

# La Bandita 99 · El hueco declarado: la parte más honesta de un trabajo

*«No se pudo medir» no es una excusa: es un dato. Esta parte enseña por qué un hueco bien dicho vale más que un dato inventado.*

---

## 1 · La idea, con Feynman

Un mapa sin «zonas sin explorar» miente: parece que todo está dibujado. El hueco declarado es la brújula que dice dónde no sabes nada, para no caminar hacia allí creyendo que sabes.

## 2 · Los tres huecos

- **No medido**: no se intentó o no se pudo.
- **Medido y fallido**: se intentó y no respondió (403, busy).
- **Ausencia firmada**: se buscó con método y no hay (sin licencia, sin fichero).

Cada uno se escribe distinto. El tercero es el más valioso: «se buscó LICENSE en los diez archivos el 10-sep y no apareció» es un hallazgo fechado; «no tiene licencia» es una suposición.

## 3 · Cómo se declara bien

1. Qué se buscó.
2. Dónde y con qué método.
3. Qué se encontró (o no).
4. Fecha.
5. Qué haría falta para cerrarlo.

## 4 · Las trampas

- Rellenar el hueco con una estimación y presentarla como dato.
- Decir «no existe» cuando fue «no lo encontré».
- Ocultar el hueco para que el informe parezca completo.
- Confundir «blocked» (bloqueado) con «done» (hecho).

## 5 · En esta casa (medido)

- La 06: el 14-dic se anotaron 139 pistas, sin listar títulos como si se hubieran revisado; el endpoint de grabaciones devolvió HTTP 503 el 31-dic y el recuento actual queda sin verificar.
- El #75 de ShinKu: 9 hallazgos con su línea, y las metas X6–X20 **no** prometidas: no se pudieron medir aquí.
- Los respaldos: «no verificado al corte» con su motivo, en vez de un cero.

## 6 · La plantilla del hueco

```
Hueco:      ...
Buscado:    ...
Método:     ...
Resultado:  no encontrado / bloqueado / pendiente
Fecha:      ...
Para cerrarlo: ...
```

## 7 · Ejercicio de hoy

Elige un tema que no sepas y completa la plantilla con honestidad: qué buscaste, qué no salió y qué haría falta.

---

# La Bandita 100 · Medir antes y después (sin engañarte)

*El antes/después es la base de toda mejora: rendimiento, batería, memoria, tamaño. Y es donde más se miente sin querer.*

---

## 1 · La idea, con Feynman

Medir antes y después es pesarse antes y después de la dieta: sirve si usas la misma báscula, a la misma hora y con la misma ropa. Si cambias de báscula, no sabes si fue la dieta.

## 2 · Las cuatro condiciones

1. **Misma máquina** (o se declara la distinta).
2. **Misma versión de lo demás** (extensión, sistema, red).
3. **Mismo escenario** (con 40.000 entradas, en frío, con la misma serie abierta).
4. **Varias repeticiones** (mínimo 3; mejor 5) y se da mediana y peor caso.

## 3 · El formato

```
Antes:   3,4 s · 2,1 s · 3,0 s  → mediana 3,0 s
Después: 1,9 s · 1,7 s · 2,0 s  → mediana 1,9 s
Mejora medida: 3,0 → 1,9  (×1,58)
Aparato: TECNO BG7 · Android 13 · misma app 2.8.9 → 2.9.0
```

Sin las últimas dos líneas, la mejora no es un dato: es una sensación con decimales.

## 4 · Las trampas

- Medir la primera ejecución como «antes».
- Cambiar dos cosas a la vez (¿cuál ayudó?).
- Elegir el mejor intento de cada lado.
- Medir en un teléfono caliente.
- Olvidar la versión.

## 5 · En esta casa (medido)

- Flutter en el contenedor: intentos de 150–550 s (parecía colgado) frente a 2,9 s cuando se dejó de competir por el candado: la medición encontró la causa.
- El build de ShinKu: 4 OOM medidos con 1.982 MB; con swap pasó a «GC overhead», no al éxito: el antes/después parcial se declara.
- Los enlaces: 82 URLs revisadas; al corregir el extractor, 41/41 de la 01 responden 200.

## 6 · El sabotaje (una prueba que muerde)

Si tu mejora es real, el código viejo debe fallar ante la prueba: se vuelve atrás a propósito, se comprueba que la prueba se pone roja, y se restaura. Si no falla, la prueba no prueba nada.

## 7 · Ejercicio de hoy

Mide algo que hagas hoy (abrir una app, compilar algo) tres veces antes y tres después de un cambio. Escribe mediana y peor caso de cada lado.

---

# La Bandita 101 · Verificar una descarga (hash y firma, en la práctica)

*Te bajaste un APK o un ZIP. ¿Es el que el autor publicó? Esto se hace en un minuto y evita el 90 % de los sustos.*

---

## 1 · La idea, con Feynman

El hash es la huella del archivo; la firma es el sello del autor. La huella dice «es el mismo contenido»; el sello dice «lo hizo él». Las dos juntas: es suyo y está entero.

## 2 · Los comandos

```bash
sha256sum archivo.apk
```
Compara con el hash que publica el autor (en la release, en SHA256SUMS.txt, en el README).

Para APK, además:
```bash
apksigner verify --print-certs archivo.apk
aapt dump badging archivo.apk | head -3
```

## 3 · Dónde está el hash oficial

- En la página de la release (assets).
- En un archivo `SHA256SUMS.txt` o `.sha256`.
- En el README del proyecto (ojo: puede ser de una versión vieja).

Regla: el hash de la release manda, no el del README de hace un año.

## 4 · Las trampas

- Hash y archivo descargados del mismo sitio comprometido (no prueba independencia).
- Comparar «a ojo»: usa `sha256sum -c`.
- Confundir `md5` (débil) con sha256.
- Copiar el hash mal (un carácter cambia todo).
- Instalar sin verificar «porque la web parecía oficial».

## 5 · En esta casa (medido)

- El ZIP del SDK: SHA-256 del catálogo oficial comparado antes de usar (una descarga anterior llegó truncada, 78 MB en vez de 172).
- Los tarballs de repos: un clon fue truncado por timeout y se detectó comparando con la API.
- Los pushes propios: se leen de vuelta por API (sha del commit y tamaño de cada fichero) antes de decir «subido».

## 6 · La tabla de bolsillo

| Comprobación | Comando | Qué prueba |
|---|---|---|
| Huella | `sha256sum f` | integridad |
| Firma | `apksigner verify` | autor |
| Paquete | `aapt dump badging` | identidad |
| Enlaces | `curl -sI URL` | disponibilidad |

## 7 · Ejercicio de hoy

Descarga un APK open source de su release oficial y comprueba las cuatro filas de la tabla. Anota: hash publicado ______ / calculado ______ / ¿coinciden? ______

---

# La Bandita 102 · Contar sin confundirse

*Contar parece lo más fácil del mundo y es donde más errores se cometen: contar ficheros, URLs, líneas, repos. Esta parte da el método.*

---

## 1 · La idea, con Feynman

Contar es como contar ovejas con la puerta abierta: si no defines qué es una oveja (¿los corderos cuentan?), el número no significa nada.

## 2 · Primero define qué cuentas

- Herramientas = ¿ficheros `.py`? ¿programas con `__main__`? ¿los 3 módulos?
- URLs = ¿las que están dentro de bloques de código cuentan?

Sin la definición antes, cada documento cuenta una cosa distinta (y pasó: 31, 33, 84).

## 3 · Luego el comando, no el ojo

```bash
find . -type f | wc -l                       # ficheros
find . -name '*.py' | wc -l                  # de un tipo
grep -c '^pattern' fichero                   # líneas que casan
grep -rl 'texto' . | wc -l                   # ficheros que lo contienen
grep -ohE 'https?://[^ )"<>]+' f.md | sed 's/[.,;:`]*$//' | sort -u | wc -l   # URLs únicas
```

El último es el que me enseñó la lección: sin `sort -u` se cuentan repetidas; sin el `sed`, la puntuación pegada rompe la URL y da 404 falsos.

## 4 · Las trampas medidas en esta casa

- 31 vs 33 vs 84: tres formas de contar lo mismo.
- 82 URLs contadas, 34 «muertas»: eran URLs con un backtick pegado. Corregido: 41/41 vivas.
- 90 issues al censar, 87 al volver a contar: cambian mientras trabajas; se fecha el conteo.
- «+26 llamadas» que eran 74.

## 5 · La regla del conteo

1. Define qué cuentas.
2. Usa el comando.
3. Fecha el número.
4. Si otro número discrepa, busca cuál es la diferencia antes de decidir cuál es el bueno.

## 6 · Ejercicio de hoy

Cuenta los enlaces de una web que te guste con el comando de la sección 3 y compáralo con lo que diga la página. La diferencia es la lección.

---

# La Bandita 103 · Automatizar la verificación (un espejo de estado)

*Repetir a mano cada día lo mismo no es trabajo: es castigo. Un espejo de estado automatiza lo repetible y deja lo humano para lo humano.*

---

## 1 · La idea, con Feynman

Un espejo de estado es como un vigilante que cada día anota en la libreta: «estas casas siguen en pie, estas cambiaron, esta no la pude ver». No arregla nada: informa, con fecha.

## 2 · Qué hace un espejo

1. Lee el estado de cada recurso (por API).
2. Lo compara con la última lectura.
3. Apunta los cambios (JSONL).
4. Marca lo que falló como `parcial` (sin borrar lo bueno anterior).
5. Se puede relanzar sin duplicar ni inventar cambios.

## 3 · Lo que NO hace

- No descarga el código (dice cuándo merece la pena clonarlo).
- No arregla lo que encuentra.
- No decide por ti.

## 4 · Cómo se monta (en general)

```
estado.json      ← última lectura por recurso (con fecha)
cambios.jsonl    ← una línea por cambio
espejo.py        ← lee, compara, escribe
autentico.py     ← autoprueba: sabe fallar
```

## 5 · Las trampas

- Contar un fallo de red como «sin cambios».
- Perder la fecha de lectura.
- Espejar repos ajenos sin permiso.
- Guardar secretos en el estado.

## 6 · En esta casa (medido)

- El espejo: 13 repos, 12 leídos, 1 con 404 declarado `parcial`; autoprueba de 12 comprobaciones.
- La pasada diaria: dos pasadas seguidas dieron 0 cambios (no inventa ruido).
- El workflow diario en GitHub Actions está pensado para correr sin nadie.

## 7 · Ejercicio de hoy

Piensa en una tarea repetida tuya (mirar si una app saca versión nueva) y escribe cómo la automatizarías:
1. Qué se lee: ______
2. Dónde se guarda: ______
3. Qué harías al detectar un cambio: ______

---

# La Bandita 104 · Gráficos que mienten (y cómo hacerlos honestos)

*Un gráfico es un argumento dibujado. Puede convencer con la verdad o con trucos visuales. Estas son las trampas y su antídoto.*

---

## 1 · La idea, con Feynman

Un gráfico es una balanza dibujada: la barra alta parece más pesada. Si la balanza está trucada (el eje empieza en 98, la barra se recorta, el color grita), el ojo decide antes que la cabeza.

## 2 · Las seis trampas

1. **Eje que no empieza en cero** para barras: 1 unidad parece 100.
2. **Escala logarítmica sin decirlo**: la curva parece recta.
3. **Área en vez de longitud** (círculos que crecen al cuadrado): parece ×4 cuando es ×2.
4. **Recortar la imagen** (3D, sombras, perspectivas): engaña al ojo.
5. **Colores con carga**: rojo para una cifra neutra.
6. **Comparar series distintas** en el mismo eje.

## 3 · El antídoto

- Barras desde cero; si no, dilo en el título.
- Misma escala para lo que se compara.
- Números sobre las barras.
- El título dice qué se muestra, no qué concluir.
- La fuente y la fecha, debajo.

## 4 · Un ejemplo medido

«Los 41 enlaces de la 01: 34 muertos» parecía dramático. Al revisar el extractor: eran URLs con un backtick pegado. Recontado bien: **41 de 41 vivos**. El gráfico del miedo era falso; el corregido, aburrido y verdadero.

## 5 · En esta casa (medido)

- Se citan medias y medianas cuando el gráfico de un solo número esconde el extremo (parte 95).
- Las cifras de una tabla se dan con su denominador.

## 6 · Ejercicio de hoy

Encuentra un gráfico de una noticia y respóndele:
1. ¿Eje desde cero? ______
2. ¿Escala igual? ______
3. ¿Qué oculta? ______
4. Cómo lo harías honesto: ______

---

# La Bandita 105 · Encuestas: cómo se pregunta decide la respuesta

*«El 80 % prefiere X»: depende de cómo se preguntó. Esta parte enseña a leer una encuesta con criterio y a hacer una pregunta justa.*

---

## 1 · La idea, con Feynman

Una pregunta es una puerta: según cómo la pintes, la gente entra por un lado u otro. «¿Está de acuerdo con la medida?» no es lo mismo que «¿Está de acuerdo con la medida o prefiere la alternativa?».

## 2 · Lo que cambia una respuesta

- **El orden** de las opciones.
- **El texto**: positiva/negativa, con o sin explicación.
- **Las opciones**: con «no sé» o sin él.
- **Quién responde**: una muestra sesgada (solo fans) da respuestas de fans.
- **Dónde**: una app de fans vs. una encuesta general.

## 3 · Lo que toda encuesta debe decir

1. Cuántos respondieron (y de dónde).
2. Cómo se eligió la muestra.
3. La pregunta exacta.
4. Todas las opciones.
5. El margen (aproximado) si generaliza.

Sin eso: «encuesta» es un titular.

## 4 · Las trampas

- Preguntas que llevan la respuesta dentro («¿no cree que…?»).
- Opciones que suman más del 100 %.
- Resultados de 20 personas como si fuera el país.
- Afiliación: «la mayoría» ¿de quién?

## 5 · Cómo hacer una pregunta justa

- Neutral: sin adjetivos cargados.
- Con «no sé / no aplica» como opción.
- Una cosa por pregunta.
- Con contexto mínimo pero suficiente.
- Probada con dos personas antes.

## 6 · En esta casa (medido)

- Las preguntas de la casa se hacen como cuestionarios con opciones, ventajas y desventajas: la forma decide la decisión.
- El censo de issues (101 → 87) cambia mientras trabajas: se fecha el conteo.

## 7 · Ejercicio de hoy

Reescribe esta pregunta para que sea justa:
«¿Te gusta la nueva actualización?» → ______
(Pista: qué cambió, qué opciones, qué opción de «no sé», sin adjetivos.)

---

# La Bandita 106 · Datos abiertos: qué pedir y cómo usarlos

*«Datos abiertos» son datos que cualquiera puede usar, sin pedir permiso. Saber qué hay y cómo pedirlos te da poder sin depender de nadie.*

---

## 1 · La idea, con Feynman

Un dato abierto es como el agua de una fuente pública: cualquiera puede llenar su botella, y nadie es dueño del agua. Uno cerrado es como el agua embotellada de una marca: la compras y la usas como el dueño dice.

## 2 · Dónde hay datos abiertos

- **Gobiernos**: datos.gob.es, data.gov (EE. UU.), datos abiertos de tu país.
- **Forjas**: la API de GitHub (repos, issues, commits) es pública (con límite).
- **Proyectos**: Wikimedia (Wikidata: la 06 lo usa), MusicBrainz.
- **Ciencia**: Zenodo, OpenAlex, PubMed.
- **Ciudades**: transporte, presupuestos.

## 3 · Cómo pedirlos (API)

1. Lee la documentación del endpoint.
2. Respeta el límite (rate limit).
3. Guarda la respuesta cruda (con fecha) antes de analizarla.
4. Cita la fuente y su licencia.

## 4 · Qué mirar antes de usarlos

- **Licencia**: CC0, CC BY, ODbL… (la mayoría pide atribución).
- **Fecha**: los datos son una foto, no el mundo.
- **Calidad**: pueden tener errores; se contrastan.
- **Privacidad**: que sean agregados, no personales.

## 5 · Las trampas

- Publicar datos personales que venían en el dataset (no lo hagas).
- Citar sin la fecha.
- Usar un dataset viejo como si fuera de hoy.
- Ignorar el límite de la API y que te bloqueen.

## 6 · En esta casa (medido)

- Wikidata: la entidad Q18821745 (Canserbero) leída hoy: 40 propiedades, P570 con dos valores (consulta JSON de Wikidata, 2026-12-31).
- MusicBrainz: 25 agrupaciones confirmadas por la respuesta de release-groups; el endpoint de grabaciones devolvió HTTP 503, así que el total de grabaciones no se verifica en esta pasada (2026-12-31).
- La API de GitHub: 13 repos de estado en ~20 s con la cuota calculada.

## 7 · Ejercicio de hoy

Busca un dataset abierto de algo que te interese (transporte, música, tu ciudad) y anota:
1. URL: ______
2. Licencia: ______
3. Fecha: ______
4. Una pregunta que responderías con él: ______

---

# La Bandita 107 · Reproducibilidad: que otro pueda repetir lo que hiciste

*Una medición que solo tú puedes repetir no es ciencia: es testimonio. La reproducibilidad es la diferencia.*

---

## 1 · La idea, con Feynman

Es como una receta: si dices «cocina hasta que esté», no se puede repetir; si dices «20 minutos a 180 grados», sí. Un resultado reproducible lleva su receta completa: aparato, versión, comando, fecha.

## 2 · La receta mínima

```
Qué:      (el comando exacto)
Con qué:  (versión de la app / herramienta)
En:       (aparato, sistema, arquitectura)
Cuándo:   (fecha y hora, zona)
Salió:    (la salida, pegada)
No cubre: (lo que no se probó)
```

Con esos seis, otro puede repetirlo y obtener lo mismo (o saber por qué no).

## 3 · Las trampas

- «Lo probé y funciona» sin comando.
- Una salida recortada a favor.
- Un entorno distinto (mi teléfono vs el tuyo) sin declararlo.
- Resultados que dependen de un secreto (token) que otro no tiene.

## 4 · Qué hacer cuando no se puede reproducir

- Declararlo: «no reproducible en este entorno, por X».
- Dar la parte que sí: el comando, la salida, el aparato.
- Pedir a otro que lo corra (el mantenedor del repo, la comunidad).

## 5 · En esta casa (medido)

- Cada informe lleva su comando o su fuente, y su fecha.
- La regla de la casa: lo que no se midió se declara; y cada cifra sale de un archivo o comando.
- Los push se leen de vuelta (commit + tamaño) antes de decir «subido».

## 6 · Ejercicio de hoy

Elige algo que hiciste hoy y escribe su receta con los seis campos. Si alguno queda vacío, ya sabes qué le falta para que otro lo repita.

---

# La Bandita 108 · Cómo citar una fuente (para que otro la encuentre)

*Citar bien es un acto de generosidad: el que te lee puede ir a la fuente y comprobar. Citar mal es pedir fe.*

---

## 1 · La idea, con Feynman

Una cita es una dirección: si falta la calle, el cartero no llega. Autor, título, dónde, cuándo: sin eso, el lector no puede verificar.

## 2 · La cita mínima (para la web)

```
Autor o proyecto. «Título». URL completa. Consultado el AAAA-MM-DD.
```

Ejemplo:
`MusicBrainz. «Canserbero · release-groups». https://musicbrainz.org/ws/2/release-group?artist=70a3344d-3f48-4843-ac93-e9e031d86b01&fmt=json. Consultado el 2026-12-15.`

## 3 · Para diferentes fuentes

- **Código**: repo, fichero y línea (`ShinKu App.kt:292`), commit si se puede.
- **Documento**: título, autor, versión, fecha, URL.
- **Dato de API**: endpoint, parámetros, fecha.
- **Conversación**: quién, dónde, cuándo (no se inventa).
- **Tu propia medición**: comando + salida + fecha.

## 4 · Las trampas

- URL sin fecha (la página cambia).
- Citar el buscador en vez de la fuente.
- «Según internet» (no es una cita).
- Citar de memoria (la cita se abre antes).
- Copiar la cita de otro sin abrirla (puede estar mal).

## 5 · En esta casa (medido)

- La regla de honestidad: cada dato con su fuente, y si no se pudo, se dice.
- Se citó `ShinKu App.kt:135` y `:292` tras leerlos en el clon, no de memoria.
- Una licencia se citó mal en el pasado (de memoria) y se corrigió leyendo el archivo: la lección quedó escrita.

## 6 · Ejercicio de hoy

Cita estas tres fuentes correctamente:
1. El issue #75 de Harrys-HQ/ShinKu.
2. El JSON de Wikidata de Q18821745 consultado hoy.
3. Una conversación con alguien sobre una app.

---

# La Bandita 109 · Redondeos y unidades: el centavo que no cuadra

*Las cuentas que «no cuadran» casi siempre son redondeos o unidades mezcladas. Esta parte enseña a sumar sin perder centavos.*

---

## 1 · La idea, con Feynman

Redondear es recortar: como doblar un mapa por el borde, queda más chico pero se perdió una franja. Si doblas muchas veces, la pérdida suma.

## 2 · Los dos errores clásicos

1. **Redondear antes de sumar**: 1,4 + 1,4 + 1,4 → redondeado cada uno: 1+1+1 = 3; sin redondear: 4,2 → 4. Diferencia: 1.
2. **Mezclar unidades**: 1 GB (1.000 MB) no es 1 GiB (1.024 MiB). Un APK de «50 MB» puede ser 50.000.000 B o 52.428.800 B.

## 3 · La regla

- Suma con todos los decimales; redondea al final.
- Escribe la unidad siempre (`MB`, `MiB`, `segundos`, `%`).
- Si presentas un porcentaje, di de qué total.

## 4 · En esta casa (medido)

- El APK mínimo: 874.416 B = 0,874 MB decimales o 0,834 MiB: el mismo archivo, dos números.
- RAM: «3,8 GB» (decimal) o «3.611 MiB» según la unidad; por eso se cita la salida de `free -m` (1.982 MB disponibles).
- Tiempo: `real 2,939s` de `time` frente a «unos 3 segundos»: el decimal es la medida.

## 5 · Ejercicio de hoy

1. Suma 0,1 + 0,2 en tu calculadora: ______
2. ¿Es exactamente 0,3? ______
3. Explica en una frase por qué: ______
(Es el ejemplo más famoso del redondeo en los ordenadores.)

---

# La Bandita 110 · La paradoja de Simpson: cuando el total miente y los grupos no

*Un promedio puede subir en cada grupo y bajar en el total. No es magia: es mezcla de grupos de tamaños distintos. Y pasa en las noticias todo el tiempo.*

---

## 1 · La idea, con Feynman

Imagina dos clases: en la A, la nota media es 8; en la B, 6. Si la A tiene 5 alumnos y la B tiene 100, el promedio total se parece a la B (la de 100) aunque la A sea mejor.
Cambia cuántos hay de cada grupo y el total se invierte: el grupo pequeño desaparece en el promedio.

## 2 · El ejemplo clásico

Tratamiento nuevo: cura más en hombres Y más en mujeres, pero cura menos en total. ¿Cómo? Porque se dio más a los casos leves del grupo que ya curaba más.
La mezcla (quién recibe qué) invierte la conclusión.

## 3 · Dónde aparece

- Rendimiento por app: más rápido en cada teléfono, más lento en total (porque se midió más en el lento).
- Notas por curso: mejor en cada curso, peor en la universidad (cambió la proporción de estudiantes).
- Precios: tu app subió y el índice bajó (pesan más las baratas).

## 4 · El antídoto

- Mira los grupos, no solo el total.
- Pregunta cómo se mezclaron (asignación).
- Si comparas, compara grupos con proporciones parecidas o con el mismo criterio.

## 5 · En esta casa (medido)

- Issues por repo: el total de la cuenta cambia (101 → 87) mientras los grupos cambian distinto.
- RAM: el total (3,8 GB) y el disponible (~750 MB) cuentan historias distintas.
- El conteo 31/33/84: el total escondía tres definiciones distintas.

## 6 · Ejercicio de hoy

Inventa dos grupos con estos datos y cambia los tamaños para que el total se invierta:
Grupo A: 10 casos, media 9. Grupo B: 10 casos, media 1.
¿Cuántos casos de A harían falta para que el total pase de 8 a 5? ______

---

# La Bandita 111 · Cuánto puedes confiar (intervalos sin fórmulas)

*«Tarda 2 s» es una medida; «tarda 2 s ± 0,5» es una medida honesta. La incertidumbre no es debilidad: es parte del dato.*

---

## 1 · La idea, con Feynman

Una medida es un tiro al blanco: un número es el centro del disparo, la incertidumbre es el círculo que abarca los demás. Sin círculo, no sabes si el siguiente tiro cae lejos.
Decir «2 s» sin el círculo es afirmar que todos los tiros dieron en el centro: casi nunca es verdad.

## 2 · De dónde sale la incertidumbre

- Variación natural (cada ejecución tarda algo distinto).
- El aparato (unos teléfonos más rápido que otros).
- Lo que se dejó fuera (medido con la app abierta o cerrada).
- Redondeo.

## 3 · Cómo se comunica (simple)

- «Mediana 2 s, peor caso 3,4 s, en 5 intentos, en este teléfono».
- «Entre 1,5 y 2,4 s según la serie abierta».
- «No medido: cuánto tarda con 40.000 entradas».

Tres formas, todas honestas, sin fórmulas.

## 4 · Las trampas

- Dar el mejor caso como si fuera el típico.
- Comparar dos números ± grandes sin decir que se solapan.
- Ocultar la varianza con un decimal de más.

## 5 · En esta casa (medido)

- Build de Gradle: intentos de 150–550 s; el daemon nunca arrancó: se declara el rango, no un número.
- Flutter: 2,9 s medido (con `time`: 2,939).
- Enlaces de la 01: 41/41 respondieron en el corte histórico del 15-dic; al revalidar el 31-dic, 40 respondieron HTTP 200 y un sitio devolvió 403 (resultado no concluyente sobre si sigue publicado).

## 6 · Ejercicio de hoy

Mide 3 veces algo que tardes en hacer y escribe el resultado con el formato de la sección 3.
1. ______ 2. ______ 3. ______
Mediana: ______ Peor: ______

---

# La Bandita 112 · Cómo se escribe un informe que otros puedan usar

*Un informe no es para ti: es para quien decide después. Esta parte da la estructura que sirve (y la que solo parece profesional).*

---

## 1 · La idea, con Feynman

Un informe es una herramienta: la usa alguien que no estuvo allí. Si tiene que adivinar qué pasó, la herramienta no corta.

## 2 · La estructura que funciona

1. **Resumen (3 líneas)**: qué se hizo y qué se encontró.
2. **Veredicto**: verde / rojo / con huecos, en una tabla.
3. **Hechos con su fuente**: cada uno.
4. **Lo que se probó**: comandos y resultados.
5. **Lo que no se pudo**: con motivo y fecha.
6. **Recomendación**: qué hacer con esto.

Y al final: fecha, autor y versión.

## 3 · Lo que lo hace inútil

- Adjetivos sin números («muy mejorado»).
- Cifras sin fuente («un 40 % más rápido»).
- «Se revisó» sin desglose.
- Mezclar hecho, inferencia y opinión.
- Sin fecha: no se sabe si sigue siendo cierto.

## 4 · La regla de oro

Cada afirmación del informe debe poder responderse:

- ¿Cómo lo sabes? (fuente/comando)
- ¿Cuándo? (fecha)
- ¿Qué no cubre? (límites)

Si una afirmación no pasa las tres, se quita o se marca como duda.

## 5 · En esta casa (medido)

- Los informes de auditoría: ficha, 7 dimensiones, veredicto, acciones.
- El informe de enlaces: 70 repos vivos, 141 URLs, 1 muerto sustituido.
- El acta: cada cumplido con salida de herramienta detrás.

## 6 · Ejercicio de hoy

Toma un informe que hayas recibido (de cualquier cosa) y evalúalo con la sección 3: marca cada ítem que le falta.

---

# La Bandita 113 · Datos personales: qué sale de tu teléfono y qué exige la ley

*Tu teléfono genera datos que salen hacia apps y servicios. Algunos son necesarios; otros, moneda. Esta parte explica qué sale, qué exige la ley y qué puedes hacer.*

---

## 1 · La idea, con Feynman

Dar un dato es como dejar una llave: una app de linterna no necesita la de tu casa. La pregunta no es «¿me importa?» sino «¿qué abre esta llave y quién la guarda?».

## 2 · Qué sale de un teléfono (habitualmente)

- Identificador de la app o del dispositivo (advertising ID).
- Tipo de teléfono, versión del sistema.
- Errores y uso (analytics).
- Datos que tú escribes (cuenta, comentarios, búsqueda).
- Ubicación (solo con permiso, y casi nunca hace falta).

## 3 · Lo que la ley exige (en general)

- **Consentimiento**: que aceptes o rechaces (RGPD en Europa, leyes locales en otros sitios).
- **Minimización**: que la app pida solo lo necesario.
- **Transparencia**: una política de privacidad legible.
- **Borrado**: que puedas pedir que se borren tus datos.
- **Seguridad**: que se guarden cifrados.

Cada país tiene su ley; la idea es la misma: tú decides.

## 4 · Qué mirar en una app

1. ¿Qué permisos pide? (Ajustes → Permisos)
2. ¿Tiene rastreadores? (en open source, `grep` del código)
3. ¿Funciona sin cuenta? (mejor)
4. ¿Puedes exportar y borrar tus datos?

## 5 · Las trampas

- «Iniciar sesión con Google» en una app que no lo necesita: otra cuenta más que te rastrea.
- Aceptar todo sin leer: el banner de cookies también es un aviso.
- Creer que «modo incógnito» de una app oculta de la red.
- Publicar capturas con tus datos.

## 6 · En esta casa (medido)

- AniZen: 23 declaraciones `uses-permission` en el manifest upstream consultado el 2026-12-31; no se volvió a escanear el árbol entero para buscar secretos hardcodeados.
- Los tokens de la casa viven con permisos 600 y carpetas 700; nunca se imprimen.
- La política de Meta leída ayer: los datos de terceros no se reproducen en las piezas.

## 7 · Ejercicio de hoy

Revisa una app en 5 minutos:
1. Permisos: ______
2. Cuenta: sí/no
3. Exportar tus datos: sí/no
4. Borrar tu cuenta: sí/no
Con eso tienes el mapa de tus llaves.

---

# La Bandita 114 · El dato que cambia: versiones, fechas y citas que envejecen

*Hoy leíste «143 estrellas». En marzo puede ser 200 o 50. Un dato sin fecha envejece en silencio; uno con fecha se puede volver a medir.*

---

## 1 · La idea, con Feynman

Un dato es una foto: bonita, verdadera y del día que se tomó. Si la muestras como si fuera el presente, mientes sin querer.
La fecha es lo que separa «es» de «era».

## 2 · Qué cambia (y rápido)

| Dato | Cambia en… |
|---|---|
| Estrellas, issues, push | días |
| Precios | meses |
| Enlaces | meses o años |
| Licencias | años (pero cambia) |
| Números de versión | semanas |
| Cifras del registro de la casa | cuando se vuelve a medir |

## 3 · Cómo se cita un dato que cambia

```
143 estrellas (15-dic-2026) · o «al corte del 15-dic» · o «medido hoy, puede cambiar»
```

La fecha siempre al lado del número, no en otro párrafo.

## 4 · Las trampas

- Copiar una tabla de un año y presentarla como de hoy.
- Dos cifras de fechas distintas en el mismo párrafo sin decirlo.
- Un «hoy» que se lee en tres meses como hoy.
- Una cita de un dato que ya no existe.

## 5 · En esta casa (medido)

- La 07 declara dos cambios de licencia respecto a octubre (OmniShizuku, lista curada) en vez de ocultarlos.
- Los repos de la familia se midieron hoy (15-dic) y la tabla dice la fecha.
- El issue #305 se corrigió con una segunda medición: el dato viejo se quedó a la vista, no se borró.

## 6 · Ejercicio de hoy

Busca un dato en una guía de hace un año y vuelve a medirlo:
1. Dato: ______ (viejo) 2. Hoy: ______ 3. ¿Cambió? ______

## 7 · La fecha al lado, siempre

Escribe la fecha junto al número, no en otro párrafo: «143 estrellas (15-dic)» se puede volver a medir; «143» suelto se convierte en mentira en un mes.

Y si citas dos cifras de fechas distintas, dilo en la misma frase: «34 issues hoy, 12 en noviembre». Sin eso, el lector suma lo que no se suma.

La regla de la casa lo resume: toda nota lleva fecha; toda medición, hora cuando la fecha puede cambiar a medianoche; y toda cifra que no se puede re-medir, se cita como lo que es: una foto.

---

# La Bandita 115 · El titular y el número: leer una noticia con criterio

*«Sube un 300 %», «la mitad de los usuarios», «récord histórico»: titulares con números que se deshacen al leerlos con cuidado. Esta parte enseña a desmontarlos sin volverse cínico.*

---

## 1 · La idea, con Feynman

Un titular es la portada del informe: resume y atrae. El número del titular suele ser verdadero **y** engañoso a la vez: «sube un 300 %» es verdad si pasó de 1 a 4.
La regla: el titular es una pregunta, no una respuesta.

## 2 · Las preguntas al titular

1. ¿Un 300 % de qué? (el número base)
2. ¿Comparado con qué fecha? (un mes malo infla cualquier subida)
3. ¿Medido por quién? (el interesado o un tercero)
4. ¿Cuántos casos? (10 usuarios o 10 millones)
5. ¿Qué no dice? (lo que baja mientras lo otro sube)

## 3 · El ejemplo de la base

- «Sube un 300 %»: de 1 a 4. Impresionante… con 4 casos.
- «La mitad de los usuarios»: 50 % de 2 es 1.
- «Récord histórico»: récord desde que se mide (¿cuándo empezó?).
- «+26 llamadas»: eran 74.

## 4 · Cómo se escribe un titular honesto

- Con el número y su base: «de 1 a 4 casos (+300 %)».
- Con la fecha: «en noviembre».
- Con la fuente: «según el espejo del 15-dic».
- Sin superlativos sin criterio.

## 5 · Las trampas

- Creer el titular y no leer la nota.
- Compartir antes de comprobar.
- Confundir correlación con causa en la frase del periodista.
- Enfadarse con el medio por un número que el propio informe matiza.

## 6 · En esta casa (medido)

- Titular posible: «el taller tiene 84 herramientas». Real: 84 ficheros, 81 programas + 3 módulos.
- Titular posible: «la toolchain terminó». Real: EXIT=0 tras 5 relanzamientos; lo anterior había muerto sin EXIT.
- Titular posible: «Flutter no funciona». Real: funciona (2,9 s); el cuelgue era contención de candado.

## 7 · Ejercicio de hoy

Coge un titular con número y responde las 5 preguntas de la sección 2. Después reescríbelo honesto:
Titular: ______
Honesto: ______

---

## 8 · El número que falta (y por qué se nota)

A veces el titular esconde el número que importa: «la app ya tiene 1 millón de descargas» no dice cuándo, ni de qué versión, ni si es acumulado desde siempre. El dato que falta suele ser el denominador o la fecha.

La pregunta de rescate, siempre la misma: **¿comparado con qué, medido por quién, cuándo y de cuántos?** Si las cuatro respuestas aparecen, el titular se convierte en dato; si no, se queda en portada.

Y una regla para ti, que escribes: si tu titular no sobrevive a las cuatro preguntas, el número no está listo para el titular; está listo para el cuerpo, con su tabla al lado.

## 9 · Ejercicio final: tres titulares, tres reescrituras

1. «Sube un 300 %» → *de ______ a ______, en ______, medido por ______.*
2. «La mitad de los usuarios...» → *______ de ______ usuarios (fuente, fecha).*
3. «Récord histórico» → *el mayor desde ______ según ______.*

Si no puedes rellenar los huecos, el titular no tenía número: tenía ruido. Y si puedes, acabas de convertir una portada en un dato que cualquiera puede comprobar.

Y un último recordatorio: el número que no puedes repetir no es un dato, es un rumor bien peinado; el que puedes repetir, con su fecha y su fuente, es una verdad que aguanta.

---

## 🧾 Lo que se probó

- Esta pieza se inició el 2026-12-15 con la parte 92 («una cifra verificable»), medida con `wc -m`.
- Se valida con `validar_publicacion.py` en cada pasada; hoy su único rojo verdadero es la longitud pendiente.
- Los ejemplos numéricos del cuerpo (31/33/84, +26 vs 74, 1.982 MB) salen de auditorías fechadas de la casa.

## ❓ Preguntas frecuentes

**1 · ¿Por qué tanto insistir en la fuente?**
Porque un número sin fuente no se puede corregir: no sabes qué estaba mal.

**2 · ¿Un promedio es siempre malo?**
No: pero puede ocultar un caso extremo que lo cambia todo. Se mira la mediana también.

**3 · ¿Por qué la fecha importa tanto?**
Porque un dato de hace un año puede ser falso hoy: se cita con su fecha o no se cita.

**4 · ¿Cómo sé si un benchmark aplica a mi caso?**
Si midió tu mismo aparato, versión y escenario. Si no, es una pista, no un hecho.

**5 · ¿Qué es un «hueco declarado»?**
Decir «esto no se pudo medir, y por qué» en vez de inventar un cero.

**6 · ¿Y si dos fuentes se contradicen?**
Se anotan las dos, con su fecha, y se dice cuál no se pudo resolver. Como las dos fechas de muerte de la 06.

## 🔗 Enlaces

- https://github.com/antigem/antigem (proyecto de referencia de la casa)
- https://musicbrainz.org/ws/2/release-group?artist=70a3344d-3f48-4843-ac93-e9e031d86b01&fmt=json (ejemplo de cita de API en la parte 108)

---

—¿Cuánto pesa?
—Pesa lo que diga la báscula, no lo que yo recuerde.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el número que no puedes repetir no es un dato, es un rumor bien peinado.

---

**Nota del corte (15-dic):** octava publicación, abierta con la parte 92; crece por partes hasta el rango de la casa.

## ⚖️ Veredicto

- **Afirmable**: las reglas de la parte 92 y los ejemplos citados salen de mediciones fechadas de la casa.
- **Hipótesis**: que un lector nuevo pueda aplicarlas sin más contexto.
- **No se sabe**: si el resto de la serie llega al mínimo con hechos verificados; se medirá parte a parte.

## 🕳️ Huecos declarados

- La pieza está iniciada: faltan las partes de tablas, fechas y estadística.
- No se ha probado con lectores reales.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte; cada añadido se mide con `wc -m` y se valida con el molde. Vigencia del dato: 30 días.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 08 · Datos y verdad: cómo no dejarse e
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 08 · Datos y verdad: cómo no dejarse e
- 🔢 **cifra** · 1 vez/veces · primera vez en: Publicación 08 · Datos y verdad: cómo no dejarse e
- 🧾 **constancia o recibo** · 2 vez/veces · primera vez en: Publicación 08 · Datos y verdad: cómo no dejarse e
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 08 · Datos y verdad: cómo no dejarse e
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 08 · Datos y verdad: cómo no dejarse e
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
