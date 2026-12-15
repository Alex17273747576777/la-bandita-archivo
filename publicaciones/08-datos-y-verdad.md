# Publicación 08 · Datos y verdad: cómo no dejarse engañar por un número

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
