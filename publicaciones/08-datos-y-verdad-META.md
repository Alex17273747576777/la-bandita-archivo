# Publicación 08 · Datos y verdad: cómo no dejarse engañar por un número

La Bandita · 15 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🔢 Una cifra verificable
├── 🧾 Lo que se probó
├── ❓ Preguntas frecuentes
└── 📤 Compartir sin enlaces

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

## 📤 Compartir sin enlaces

Esta versión no lleva ningún enlace: es la que se publica en Meta (Facebook / Instagram), donde los enlaces a recursos externos pueden retirarse.

- Cada recurso se cita por su nombre en el texto. Escribe ese nombre en tu buscador y llegarás a su página oficial.
- Para la lista completa con enlaces, pídela en el grupo: se comparte en las versiones privadas.
- Si un recurso ya no existe, la versión completa lo declara con su fecha; aquí se conserva el nombre.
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
