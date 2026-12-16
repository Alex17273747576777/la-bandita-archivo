# Publicación 15 · Grabar llamadas sin root: la app y la vara del consentimiento

La Bandita · 16 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🌱 La semilla: grabar sin root
├── ⚖️ El consentimiento: la vara
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La decimoquinta lista, re-hecha desde la pieza 12 del archivo: grabar llamadas en Android sin root, con ShizuCallRecorder y Shizuku, y la pregunta legal que importa más que la técnica: ¿tienes permiso para grabar?

**Qué se verifica aquí.** Las cifras de los repos, re-medidas hoy (16-dic): `kitsumed/ShizuCallRecorder` (https://github.com/kitsumed/ShizuCallRecorder) ★2.363 · GPL-3.0 · push de hoy · y `RikkaApps/Shizuku` (https://github.com/RikkaApps/Shizuku) ★36.870.

**Qué se aprende.** Qué hace posible la grabación sin root (el permiso prestado), qué no puede hacer, cómo se configura con honestidad y cuándo grabé está permitido o no (con la advertencia de que cada país tiene su ley).

**A quién le sirve.** A quien graba sus llamadas por trabajo (como la prima que vende teléfonos) y a quien quiere entender el límite antes de usarlo.

**Qué NO encontrarás.** Consejos para saltarte la ley, ni la promesa de que «sin root es más seguro»: se mide y se declara.

---

# La Bandita 261 · La semilla: grabar llamadas sin root

*Grabar una llamada en Android fue durante años cosa de root. Hoy hay una puerta a medio abrir: el permiso prestado. Esto es lo que de verdad permite y lo que no.*

---

## 1 · La idea, con Feynman

Grabar una llamada necesita dos cosas:
1. **Oír** el audio de la llamada (el micrófono o el canal de voz).
2. **Guardarlo** en un fichero.

Sin root, Android no deja a una app normal oír la llamada directamente: el canal de voz es del sistema. Lo que sí puede es:
- usar el **micrófono** (oyendo la llamada por el altavoz, calidad regular),
- o recibir un **permiso prestado** (Shizuku/ADB) para acceder a lo que el shell puede.

**Con Feynman:** es como grabar una conversación con el teléfono en la mesa (micrófono) o pedir prestado el micrófono de la sala (permiso). Lo primero funciona siempre con peor calidad; lo segundo depende de la sala.

## 2 · Qué hace ShizuCallRecorder

Es una app Android (Kotlin, GPL-3.0) que graba llamadas usando Shizuku como vía de permisos. Su repo (https://github.com/kitsumed/ShizuCallRecorder) lo declara y se mide hoy: ★2.363 · último push 2026-12-16 · licencia GPL-3.0 leída del árbol.

Lo que **no** se ha verificado aquí: su código, línea a línea. Se dice antes de instalarla, no después.

## 3 · Los límites reales (medidos en esta casa)

Con Shizuku (permisos de `adb shell`) se puede:
- gestionar apps, congelar, leer estado, ajustar opciones,
- pero **no** escribir en el sistema ni tocar el kernel.

Grabar depende del fabricante: algunos Android bloquean el audio de llamada a toda app; otros lo permiten con el permiso adecuado. Por eso la misma app funciona en un teléfono y no en otro: no es magia, es el sistema.

## 4 · Cómo saberlo en TU teléfono

1. Instálala con Shizuku activo (parte 77).
2. Haz una llamada corta (de prueba, a tu buzón).
3. Comprueba que el fichero existe y se oye.
4. Si no se oye: el teléfono bloquea el canal (no es la app).

## 5 · Las trampas

- Creer que «sin root» = «sin permisos»: Shizuku es un permiso prestado, no ausencia de permiso.
- Suponer que funciona igual en todos los fabricantes.
- Grabar sin consentimiento (la parte siguiente).
- Instalar APKs de fuera del release firmado.

## 6 · En esta casa (medido)

- Shizuku https://github.com/RikkaApps/Shizuku · ★36.870 · Apache-2.0 · push 2025-06-18 (el original quieto).
- La regla de honestidad: si falta vía, se dice en gris con el motivo; y un botón no puede decir «grabado» si no grabó.

---

# La Bandita 262 · El consentimiento: la vara que manda

*La técnica es la mitad. La otra es legal: grabar una llamada sin permiso puede ser ilegal según dónde estés. Esto no es asesoría legal: es la vara general y el aviso de medirla en tu país.*

---

## 1 · La idea, con Feynman

Grabar una llamada es guardar lo que otra persona dice. Antes de guardarlo, pregúntate: **¿me lo ha dado?**
En muchos países hace falta el consentimiento de todos los participantes (todas las voces); en otros, basta con que uno lo sepa (el que graba). Y en casi todos, grabar a otra persona y publicarlo es otro tema, más grave.

## 2 · La tabla general (orientativa, NO legal)

| Situación | General en muchos sitios |
|---|---|
| Grabar tu propia llamada para tu uso | depende: a veces permitido, a veces solo si avisas |
| Grabar sin avisar al otro | frecuentemente ilegal si es de otra persona |
| Publicar la grabación | casi siempre requiere permiso |
| Grabar a un menor | reglas más estrictas |
| Grabar una llamada de soporte | depende de la avisos de la empresa |

Se consulta la ley de tu país y la de la otra persona si está en otro. Y cuando no estés seguro: **pide permiso o no grabes.**

## 3 · La regla práctica de la casa

1. Avisa («voy a grabar esta llamada para tomar notas, ¿vale?»).
2. Si dice no: no grabes (o guarda notas escritas).
3. Si es para tu trabajo: mira las reglas de la empresa y de tu país.
4. No publiques nunca una grabación de otro sin su permiso.
5. La grabación es un dato personal: se guarda segura y se borra cuando no hace falta.

## 4 · Por qué importa más que la técnica

La app puede funcionar perfectamente y tú estar quebrantando la ley o la confianza de alguien. La técnica se arregla con un ajuste; la confianza, con años.

## 5 · Las trampas

- «Es mi teléfono, puedo grabar»: no automáticamente a la otra persona.
- «Solo la guardo yo»: aun así puede ser ilegal sin consentimiento.
- «La app lo permite, luego es legal»: falso (la app no conoce tu país).
- Grabar y olvidar el fichero: queda en la nube o en el teléfono.

## 6 · En esta casa (medido)

- Se cita la ley con la fuente y la fecha, nunca de memoria (la lección de las licencias escritas de memoria).
- Un dato legal dudoso se marca: «atribuido», «depende del país», no se afirma.

---

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-16; se mide con `wc -m` en cada parte.
- Los repos citados se re-midieron hoy por API (★, licencia, último push).
- Lo legal se da como orientación general, no como asesoría: se dice en el texto.
- Se valida con `validar_publicacion.py` en cada pasada.

## ❓ Preguntas frecuentes

**1 · ¿Necesito root para grabar llamadas?**
No necesariamente: Shizuku presta permisos de shell. Pero depende del fabricante si el audio de la llamada es accesible.

**2 · ¿Es legal grabar mis llamadas?**
Depende del país y de si avisas. En muchos sitios necesitas el consentimiento de todos. Consulta tu ley.

**3 · ¿Por qué funciona en un teléfono y en otro no?**
Porque el fabricante bloquea o permite el canal de audio de la llamada. No es la app: es el sistema.

**4 · ¿ShizuCallRecorder es segura?**
Su repo es público y GPL-3.0, pero no se ha auditado su código aquí: se dice antes de instalarla.

**5 · ¿Puedo publicar una grabación?**
Casi nunca sin permiso de las personas grabadas. Es otro nivel legal.

**6 · ¿Qué hago con las grabaciones viejas?**
Guardarlas seguras o borrarlas: son datos personales.

## ⚖️ Veredicto

- **Afirmable**: las cifras de repos medidas hoy y el estado general de la técnica (Shizuku no es root).
- **Hipótesis**: que la app grabe en tu teléfono concreto; se prueba en el tuyo.
- **No se sabe**: la legalidad exacta en tu país sin consultarla; no se afirma.

## 🕳️ Huecos declarados

- No se ha probado la grabación en un dispositivo real desde aquí.
- No se da asesoría legal: es orientación.
- La pieza crece con más partes (configuración paso a paso).

## 🔁 Actualización

Medida el 2026-12-16. Las cifras de repos se re-miden antes de re-publicar. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/kitsumed/ShizuCallRecorder
- https://github.com/RikkaApps/Shizuku

---

😄 **El meme de la casa**

—¿Y grabaste la llamada?
—Sí, pero no le avisé.
—Entonces no grabaste una llamada: grabaste un problema.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: la técnica se aprende en un día; el permiso se pide antes.

---

**Nota del corte (16-dic):** decimoquinta lista, re-hecha desde la pieza 12 del archivo, con los repos re-medidos hoy.
**Nota de verificación final (16-dic):** las cifras de estrellas y licencias son de la API de hoy; lo legal es orientación general, no asesoría.
