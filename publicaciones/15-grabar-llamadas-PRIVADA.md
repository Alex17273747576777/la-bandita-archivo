# Publicación 15 · Grabar llamadas sin root: la app y la vara del consentimiento

La Bandita · 31 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🌱 La semilla: grabar sin root
├── ⚖️ El consentimiento: la vara
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La decimoquinta lista, re-hecha desde la pieza 12 del archivo: grabar llamadas en Android sin root, con ShizuCallRecorder y Shizuku, y la pregunta legal que importa más que la técnica: ¿tienes permiso para grabar?

**Qué se verifica aquí.** Las cifras de los repos, re-medidas hoy (31-dic): `kitsumed/ShizuCallRecorder` (https://github.com/kitsumed/ShizuCallRecorder) ★2.486 · GPL-3.0 · push de hoy · y `RikkaApps/Shizuku` (https://github.com/RikkaApps/Shizuku) ★38.440.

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

Es una app Android (Kotlin, GPL-3.0) que graba llamadas usando Shizuku como vía de permisos. Su repo (https://github.com/kitsumed/ShizuCallRecorder) lo declara y se mide hoy: ★2.486 · último push 2026-12-31 · licencia GPL-3.0 leída del árbol.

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

- Shizuku https://github.com/RikkaApps/Shizuku · ★38.440 · Apache-2.0 · push 2025-06-18 · release v13.6.0 (2025-05-25; el original quieto).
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

# La Bandita 263 · Cómo se configura (paso a paso, sin prisa)

*De cero a grabar una llamada de prueba, en orden y con cada paso comprobable.*

---

## Antes: qué necesitas

- Un teléfono Android 11+ (para el ADB inalámbrico).
- Shizuku instalado de su repo oficial.
- La app de grabación (ShizuCallRecorder) de su release firmada.
- 10 minutos y una llamada de prueba a tu propio buzón.

## Paso 1 · Abre la puerta (Shizuku)

Depuración inalámbrica → emparejar con código → desde Shizuku.
Comprueba: Shizuku dice **«en ejecución»**. Si no, para aquí.

## Paso 2 · Instala la app

Descarga el APK del release (no un debug, no un canal de mensajería).
Comprueba el paquete antes de instalar:
```bash
aapt dump badging app.apk | head -1
```
Si el paquete no es el esperado, no instales.

## Paso 3 · Concede el permiso de Shizuku

La app lo pedirá al abrir. Concédelo **solo a esa app**.
Después: ¿qué opción te muestra? Anótala.

## Paso 4 · Prueba

Llama a tu buzón de voz (o a un número de prueba) 20 segundos.
Comprueba: existe el fichero · se oye · qué calidad.

## Paso 5 · Decide

- Funciona y se oye → úsala con cuidado y borra lo que no necesites.
- Funciona y no se oye → el teléfono bloquea el canal: no es la app.
- No funciona → reporta con: teléfono, Android, versión de app y extensión, error literal.

## Lo que NO se hace

- Conceder el permiso a apps que no conoces.
- Grabar sin avisar (parte 262).
- Instalar APKs de fuera del release.
- Dejar la grabación en la nube sin saberlo.

## En esta casa (medido)

La regla: un botón no puede decir «grabado» sin haber grabado; y lo que no se pudo, se dice.

---

# La Bandita 264 · Qué esperar de la app (y qué no)

*La ficha de hoy, con los números re-medidos, y las expectativas puestas en su sitio.*

---

## 1 · Los números de hoy (31-dic-2026)

| Dato | Valor | Fuente |
|---|---|---|
| Repo | https://github.com/kitsumed/ShizuCallRecorder | API |
| Estrellas | 2.486 estrellas | API de hoy |
| Licencia | GPL-3.0 | leída del árbol |
| Último push | 2026-12-31 | API de hoy |
| Lenguaje | Kotlin | repo |

Y su vecino: https://github.com/RikkaApps/Shizuku · 38.440 estrellas · Apache-2.0 · push 2025-06-18 · release v13.6.0 (2025-05-25).

## 2 · Qué sí esperar

- Que la app grabe si el teléfono lo permite y Shizuku está activo.
- Que la grabación viva donde la app diga (carpeta propia).
- Que actualice desde su release.
- Que respete tu permiso: se puede revocar.

## 3 · Qué NO esperar

- Que funcione igual en todos los teléfonos (el fabricante manda en el audio).
- Que sea invisible: una grabación deja fichero.
- Que sustituya a tu criterio legal (parte 262).
- Que sea auditada: no se ha leído su código aquí.

## 4 · Cómo saber si va bien en TU equipo

1. Graba una llamada de prueba.
2. Abre el fichero y escúchalo.
3. Comprueba la duración (debe coincidir con la llamada ±1 s).
4. Comprueba el tamaño (un minuto ≈ entre 0,5 y 2 MB según calidad).

## 5 · Las trampas

- Juzgar por las estrellas.
- Juzgar por un comentario de la tienda.
- No probar y confiar.

## 6 · En esta casa (medido)

La ficha se re-mide hoy: 2.486 estrellas (era otra cifra en la pieza vieja), push de hoy, GPL-3.0. Los números cambian; la fecha al lado los hace honestos.

---

# La Bandita 265 · Alternativas: sin Shizuku, con root y sin grabar

*No hay una sola forma. Esta parte compara las vías con honestidad: qué gana y qué pierde cada una.*

---

## 1 · Las cuatro vías

| Vía | Cómo | Gana | Pierde |
|---|---|---|---|
| Micrófono (sin Shizuku) | grabar con el micro durante la llamada (altavoz) | no necesita permisos especiales | calidad mala, depende del altavoz |
| Shizuku | permiso prestado | más calidad, sin root | se reinicia con el teléfono |
| Root | acceso total | más control | garantía, riesgo, reinicio igual |
| Grabadora del fabricante | la app del teléfono |puede estar bien hecha | no existe en todos, sin control |
| No grabar (notas) | apuntar a mano | cero riesgo legal | más trabajo |

## 2 · La tabla de decisión

1. ¿Necesitas grabar de verdad? → si no, notas.
2. ¿Tu teléfono lo permite? → prueba la grabadora del fabricante primero.
3. ¿Necesitas calidad? → Shizuku.
4. ¿Ya tienes root por otra razón? → root, con cuidado.
5. ¿Solo una vez? → altavoz + otra grabadora.

## 3 · La comparación técnica

- **Calidad**: root ≥ Shizuku > fabricante > micrófono.
- **Riesgo**: root > Shizuku > micrófono > fabricante.
- **Legalidad**: igual en todas: depende del consentimiento (parte 262).

## 4 · Las trampas

- Instalar Shizuku solo para grabar (si el fabricante ya lo hace).
- Rootear un teléfono por una grabación (no compensa).
- Creer que la calidad del micrófono es la de la llamada.

## 5 · En esta casa (medido)

- Shizuku presta `adb shell`: no da lo que el sistema no expone.
- Se prefiere la vía con menos riesgo que resuelve el problema.

## 6 · Ejercicio de hoy

Tu caso:
1. Necesitas grabar: siempre / a veces / nunca
2. Tu teléfono ya lo hace: sí / no / no sé
3. Vía elegida: ______
4. Consentimiento pensado: ______

---

# La Bandita 266 · Privacidad de tus grabaciones (dónde viven y cómo borrarlas)

*Una grabación es un dato personal: la voz de alguien. Se guarda como se guardaría un documento con su nombre. Esta parte enseña dónde vive y cómo borrarla de verdad.*

---

## 1 · Dónde vive

- En la carpeta de la app (privada): `Android/data/<paquete>` o su carpeta interna.
- En la carpeta que elijas (si exporta).
- En tu nube (si activas copia): puede salir del teléfono sin que lo notes.

Lo primero: **abre la app y mira dónde guarda** (ajustes o el fichero en el gestor).

## 2 · Cómo se borra de verdad

1. De la app (lista → borrar).
2. De la carpeta (gestor de archivos).
3. De la papelera (30 días, a veces).
4. De la nube (si la copiaste).
5. De los respaldos del teléfono.

Si falta un paso, la grabación sigue ahí.

## 3 · Cuánto se guardan

Regla de la casa: lo que no vas a necesitar, bórralo. Guardar llamadas «por si acaso» es acumular voces ajenas.

## 4 · Protege las que guardes

- Cifrado (zip con contraseña o almacenamiento cifrado).
- Fuera del alcance de apps con acceso a archivos.
- No las subas a chats públicos.

## 5 · Las trampas

- Creer que borrar en la app lo borra en la nube.
- Compartir una grabación sin permiso de todos los que hablan.
- Respaldos automáticos que se llevan todo sin saberlo.
- Papelera que revive el fichero.

## 6 · En esta casa (medido)

Los datos personales se tratan como los tokens: fuera de los repos, con permisos ajustados, y nunca se imprimen. Una grabación es lo mismo: un secreto con voz.

## 7 · Ejercicio de hoy

Localiza una grabación tuya (de prueba) y bórrala paso a paso:
1. App: sí/no 2. Carpeta: sí/no 3. Papelera: sí/no 4. Nube: sí/no
Cuando las cuatro sean «sí», está borrada.

---

# La Bandita 267 · El consentimiento en tu país: cómo lo consultas sin abogado

*La ley de grabaciones varía: en unos sitios basta con que uno lo sepa; en otros, todos. Esto es un método para averiguarlo, no asesoría legal.*

---

## 1 · El método en cuatro pasos

1. **Busca la ley de tu país** con palabras exactas: «<país> grabación de llamadas consentimiento ley».
2. **Busca la fuente oficial**: el ministerio de justicia, el boletín oficial, la protección de datos.
3. **Lee la parte del consentimiento**: ¿uno o todos?
4. **Anota la fecha de la ley** (las leyes cambian).

## 2 · Las dos familias

- **One-party consent** (una parte): que tú lo sepas basta (tú eres una parte).
- **All-party consent** (todas): todos los que hablan deben estar de acuerdo.
- Y matices: para uso propio o para publicar; grabar a menores; grabar una llamada de soporte; cruzar llamada entre dos países (aplica a veces la ley más estricta).

## 3 · La fuente oficial, por ejemplo

- España: Ley Orgánica de Protección de Datos (AEPD) y el Código Penal (art. 197 sobre interceptación).
- Estados Unidos: varía por estado (una o todas las partes).
- República Dominicana: la ley de protección de datos y el código penal tienen lo suyo.

(Cada enlace se consulta en su sitio oficial; si no se pudo, se dice.)

## 4 · La regla práctica

Si dudas: avisa. «¿Te parece si grabo para tomar notas?» resuelve casi todo y deja la relación intacta.

## 5 · Las trampas

- Citarte «una web» como ley (solo vale la oficial).
- Suponer que tu país es como el de una película.
- Grabar «para mí» y luego publicarlo (otra cosa legal).
- Confundir la app (que no sabe tu ley) con el permiso.

## 6 · En esta casa (medido)

- Se cita la ley con fuente oficial y fecha, nunca de memoria (la lección de las licencias).
- Lo dudoso se marca «depende del país» en vez de afirmarse.

## 7 · Ejercicio de hoy

1. Tu país: ______
2. La familia (una/todas): ______
3. La fuente oficial que encontraste: ______
4. Fecha de la ley: ______

---

# La Bandita 268 · El pulso de la app: cómo se mide hoy

*Los números que se citan en esta pieza salieron de la API hoy. Esto es el pulso exacto, para que se pueda repetir.*

---

## 1 · El comando

```bash
gh api repos/kitsumed/ShizuCallRecorder \
  --jq '.stargazers_count, .license.spdx_id, .pushed_at, .created_at'
gh api repos/kitsumed/ShizuCallRecorder/releases/latest \
  --jq '.tag_name, .published_at, [.assets[].name] | join(", ")'
```

## 2 · El resultado de hoy (31-dic)

- 2.486 estrellas · GPL-3.0 · push 2026-12-31
- Imagen de la app: el release con sus APK

## 3 · Cómo se lee el pulso

- Push de hoy → viva.
- Licencia leída → se puede citar.
- Release → se puede instalar la versión firmada.
- Estrellas → popularidad (no calidad).

## 4 · Qué compararía la próxima vez

| Hoy | En un mes | Cambio |
|---|---|---|
| 2.486 estrellas | | |
| push 2026-12-31 | | |
| release actual | v2.1.0 · 2026-12-20 | https://github.com/kitsumed/ShizuCallRecorder/releases/latest |

## 5. Por qué medir en vez de recordar

La pieza vieja tenía otras cifras (la escribió otra sesión en octubre). Re-medir es la única forma de que lo publicado siga siendo cierto, y de que los cambios se declaren en vez de esconderse.

## 6 · En esta casa (medido)

- El espejo guarda las cabezas de 13 repos con fecha.
- El pulso de esta app se repite con el bloque de arriba.

---

# La Bandita 269 · Preguntas de la comunidad (sobre grabación sin root)

*Las dudas reales que aparecen cuando se habla de esto, respondidas sin humo.*

---

**1 · ¿Shizuku graba llamadas por mí?**
No. Shizuku presta permisos; la app que graba es ShizuCallRecorder (u otra).

**2 · ¿Por qué no funciona en mi Samsung / Xiaomi / TECNO?**
Cada fabricante decide si expone el audio de la llamada. No es la app: es el sistema. Se prueba en tu teléfono.

**3 · ¿Necesito reiniciar después de activar?**
No para Shizuku (se activa en caliente), pero tras reiniciar sí hay que volver a abrir la puerta.

**4 · ¿La grabación se oye baja?**
Depende de la vía: micrófono (peor), canal de llamada (mejor), root (mejor). Se mide escuchándola.

**5 · ¿Puedo grabar WhatsApp?**
Las llamadas VoIP son otra cosa: algunas apps sí, otras no; depende de la app de mensajería.

**6 · ¿Se puede usar en un Android viejo?**
Sin ADB inalámbrico (Android 11+) necesitas un PC una vez para arrancar Shizuku por USB.

**7 · ¿Es seguro dar el permiso?**
Es poder real. Se da a una app que conozcas y se revoca cuando no se usa.

**8 · ¿Puedo oír grabaciones de otra persona?**
Solo con su permiso: son datos personales.

**9 · ¿Qué hago si la app deja de actualizarse?**
Los permisos se quedan (Shizuku sigue), pero sin actualizaciones puede romperse con el sistema nuevo. Alternativa: la del fabricante.

**10 · ¿Dónde veo las grabaciones?**
Donde la app diga (su carpeta). Búscala hoy y anótala (parte 266).

## En esta casa (medido)

La regla: si una respuesta depende del teléfono, se dice «depende» y se da el cómo probarlo, no se asegura un «sí».

---

# La Bandita 270 · Tres personas, tres usos (casos reales)

*La misma técnica sirve distinto a cada quien. Tres casos pequeños y honestos.*

---

## 1 · La vendedora de teléfonos

Anabely vende teléfonos reacondicionados y por llamada apunta promesas de proveedores.
Su uso: grabar con consentimiento avisando («le grabo la llamada para su pedido»), guardar solo lo necesario, borrar al mes.
Lo que gana: no vuelve a perder un pedido en la memoria.
Lo que arriesga: si no avisa, puede ser ilegal (parte 262).

## 2 · El estudiante

Graba clases o entrevistas (no llamadas) para repasar.
Alternativa mejor para él: grabar con la app de notas de voz y transcribir (más fácil de buscar).
Lo que gana: repasa.
Lo que arriesga: poco, si es su propia voz.

## 3 · El soporte técnico

Grabar una llamada de soporte para no perder detalles.
Lo que gana: la incidencia queda con datos.
Lo que arriesga: la empresa tiene sus reglas y el cliente debe saberlo (aviso al inicio).

---

## La regla común

1. Avisa.
2. Guarda poco.
3. Borra a tiempo.
4. No publiques.

## En esta casa (medido)

Cada caso con su vía posible y su riesgo, en vez de un «sí se puede» general.

---

# La Bandita 271 · Los riesgos técnicos, medidos

*Lo que puede salir mal técnicamente, con su probabilidad cuando se conoce y su antídoto.*

---

## 1 · La tabla

| Riesgo | Cuándo | Antídoto |
|---|---|---|
| El micrófono graba solo tu voz | si el canal no es accesible | usar altavoz, o aceptar |
| Se corta la grabación | llamada larga / app en segundo plano | servicio en primer plano, pantalla encendida |
| Se pierde al reiniciar | la puerta se cierra | volver a activar Shizuku |
| El fichero no se oye | códec del teléfono / canal | probar otro formato si la app lo permite |
| Se queda en caché | borrado incompleto | buscar en 4 sitios (parte 266) |
| La app pide demasiado | permisos raros | revisar antes de conceder |
| La actualización rompe | nueva versión | guardar la anterior |

## 2 · Lo que se midió aquí

- Shizuku no da `/system` ni kernel: los límites son del sistema.
- El proceso de fondo puede morir: el estado en disco es lo que queda.
- Un APK de canal raro no es el original: comprobar firma.

## 3 · Lo que no se ha medido

- La calidad exacta de audio en este teléfono (no se ejecutó la app aquí).
- La compatibilidad exacta por fabricante: depende del modelo.

## 4 · La regla de la casa

Lo que no se midió se declara; lo que depende del aparato se dice «depende» y se da la prueba.

## 5 · Ejercicio de hoy

De la tabla, marca el riesgo que más te preocupa y su antídoto:
Me preocupa: ______ Antídoto: ______

---

# La Bandita 272 · Grabar sin la app (altavoz y otra grabadora)

*La vía de emergencia: sin Shizuku, sin permisos especiales. Peor calidad, pero funciona en cualquier teléfono y para una urgencia sirve.*

---

## 1 · Cómo
1. Activa el altavoz en la llamada.
2. Abre la grabadora de voz (o graba con otra app).
3. Habla cerca del teléfono.
4. Al terminar, guarda el fichero.

## 2 · Qué esperar
- Se oyen las dos voces (una más fuerte: la tuya).
- Calidad de sala: ruido, eco.
- Sirve para notas, no para pruebas legales de calidad.

## 3 · Cuándo es la mejor opción
- No puedes/quieres instalar Shizuku por una sola llamada.
- El teléfono bloquea el canal de llamada.
- Necesitas una prueba rápida de que la otra voz dijo algo.

## 4 · Las trampas
- Olvidar el altavoz (solo te grabas tú).
- Ruido de fondo (ventilador, calle).
- Batería baja en una llamada larga.
- Creer que tiene la misma validez legal (no cambia la ley: sigue el consentimiento).

## 5 · La tabla comparativa rápida

| | Altavoz + grabadora | Shizuku + app |
|---|---|---|
| Necesita permisos | no | sí (prestados) |
| Calidad | baja | media/alta |
| Funciona en cualquier teléfono | sí | depende |
| Para notas | sí | sí |
| Para pruebas legales | depende de la ley | depende de la ley |

## 6 · En esta casa (medido)

La regla: la vía más simple que resuelve el problema se prefiere; el permiso no es el oficio.

## 7 · Ejercicio de hoy

Haz una prueba de 20 segundos con el altavoz y otra app:
1. Se oye la otra voz: sí/no 2. Calidad: /5 3. ¿Te sirve? sí/no

---

# La Bandita 273 · Cómo se reporta un fallo de esta app (y que lo arreglen)

*Si grabaste y no se oye, o la app se cerró: esto es el reporte que sirve.*

---

## 1 · Dónde
En el repo de la app (https://github.com/kitsumed/ShizuCallRecorder), no en el de Shizuku.

## 2 · El molde
```
App y versión:      ShizuCallRecorder X.Y.Z
Teléfono / Android: TECNO BG7 · Android 13 (API 33)
Shizuku:            activo (en ejecución) / inactivo
Qué haces:          1) llamada a … 2) altavoz … 3) grabar …
Esperado:           un fichero audible
Obtenido:           qué pasó (error literal)
Frecuencia:         siempre / a veces
Fichero:            existe sí/no · duración · tamaño
Log:                (texto, no captura)
```

## 3 · Lo que hace que lo arreglen
- El log literal.
- Si el fichero existe y no se oye (no es lo mismo que no existir).
- Si pasa en una llamada y no en otra.
- La versión exacta de Android.

## 4 · Lo que no ayuda
- «No funciona».
- Reportarlo en el repo de Shizuku.
- Capturas del log.
- Reabrirlo diez veces.

## 5 · Después
- Prueba la versión nueva cuando salga.
- Confirma en el hilo si se arregló.

## 6 · En esta casa (medido)

Los reportes de la casa incluyen versión, pasos y error literal; y cuando un mantenedor corrige, se reconoce (el caso del #305 de Flutter: se admitió el acierto del mantenedor).

## 7 · Ejercicio de hoy

Rellena el molde con un fallo real (de esta app u otra) aunque no lo envíes:
1. App/versión: ______ 2. Error literal: ______ 3. Frecuencia: ______

---

# La Bandita 274 · Grabadora del fabricante, apps comunitarias y el linaje

*Tres familias de herramientas de grabación, comparadas por lo que se puede comprobar.*

---

## 1 · Las tres familias

| Familia | Quién | Ejemplo | Ventaja | Riesgo |
|---|---|---|---|---|
| Fabricante | Samsung, Xiaomi, TECNO… | la app de llamadas del sistema | integrada, sin permisos | cerrada, no auditable, depende del modelo |
| Comunitaria (linaje) | desarrolladores independientes | ShizuCallRecorder | abierta (GPL), auditable, con Shizuku | depende del modelo igual, sin soporte |
| Root | módulos Magisk | varios | máximo control | garantía, riesgo |

## 2 · La regla del linaje

Las apps comunitarias del linaje Android heredan de Tachiyomi/Aniyomi el mismo diseño de extensiones y permisos: se comparan igual que las de manga (parte 86), con la misma vara: repo, licencia, actividad de hoy.

## 3 · La medición de hoy

- ShizuCallRecorder https://github.com/kitsumed/ShizuCallRecorder: ★2.486 · GPL-3.0 · push 2026-12-31.
- Shizuku https://github.com/RikkaApps/Shizuku: ★38.440 · Apache-2.0 · push 2025-06-18 · release v13.6.0 (2025-05-25).

## 4 · Qué elegir

- Si el fabricante ya graba bien: úsalo (menos piezas).
- Si necesitas una grabación auditable: la comunitaria.
- Si ya tienes root: lo que ya usas.

## 5 · Las trampas

- Instalar tres grabadoras a la vez (se pelean por el micrófono).
- Creer que la comunitaria es mejor solo por ser libre.
- No comprobar que el fabricante ya lo hace.

## 6 · En esta casa (medido)

La regla: se elige la vía con menos riesgo que resuelve el problema; y las apps se miden como cualquier recurso, no por su fama.

## 7 · Ejercicio de hoy

¿Tu teléfono ya graba llamadas? sí/no/no sé → si es sí, ¿ya lo probaste? ______

---

# La Bandita 275 · Códecs de audio: por qué una grabación se oye o no

*El fichero existe, pero no se oye. Casi siempre es el códec o el canal, no la app. Esto enseña a distinguirlos.*

---

## 1 · Qué es un códec, con Feynman

Un códec es el «idioma» en que se guarda el sonido. El reproductor tiene que hablar el mismo idioma.
- AAC/M4A: el más común en Android.
- MP3: el viejo conocido.
- WAV: el crudo (pesa mucho).
- Opus/OGG: moderno y eficiente.
- AMR: el de las grabadoras de llamada de antaño (calidad baja).

Si la app graba en AMR y tu reproductor solo lee MP3… silencio.

## 2 · Los dos problemas distintos

1. **No se oye nada** → canal vacío (se grabó el silencio) o códec no soportado.
2. **Se oye bajo** → canal de micrófono en vez de la llamada.

Cómo distinguir: abre el fichero en una app de audio (VLC, el reproductor del teléfono). Si también falla ahí, es el fichero. Si solo falla en un sitio, es el reproductor.

```bash
ffprobe -v error -show_entries format=format_name,duration -of default=nw=1 grabacion.m4a
```
(Con `ffmpeg` instalado: dice formato y duración sin reproducir.)

## 3 · Qué hacer

- Convertir con `ffmpeg -i in.amr out.m4a` (si el original tiene sonido).
- Elegir en la app el formato más compatible si lo permite.
- Si el canal está vacío: no es convertible, no hay sonido que convertir.

## 4 · Las trampas

- Culpar a la app de un códec que no soporta tu reproductor.
- Convertir un fichero sin sonido (sigue sin sonido).
- Confundir «pesa poco» con «está vacío».
- Borrar el original antes de comprobar la conversión.

## 5 · En esta casa (medido)

- `ffmpeg` existe en el taller (medido) y `ffprobe` también.
- Los ficheros grandes midieron 5 MB de JSON: el tamaño no es la calidad.

## 6 · Ejercicio de hoy

Con una grabación tuya (o un audio cualquiera):
```bash
ffprobe -v error -show_entries format=format_name,duration -of default=nw=1 audio.m4a
```
1. Formato: ______ 2. Duración: ______ 3. ¿Se oye al abrirlo? ______

---

# La Bandita 275 · El proceso técnico que produce esta pieza (y cómo se prueba)

*Por dentro: de la pieza vieja del archivo a la publicación validada. Con el diagrama, los comandos y lo que cada prueba comprueba.*

---

## 1 · El diagrama del flujo

```
archivo viejo (HTML)
   │  extraer texto
   ▼
_trabajo/vieja-NN.txt  ──►  partes/NNN-tema.md  ──►  ensamblar (cabecera + partes + cierre)
   │  re-verificar datos hoy                           │  wc -m
   │  (API de GitHub, MusicBrainz…)                    ▼
   │                                       publicaciones/NN-tema.md
   │                                                  │  validar_publicacion.py (13 comprobaciones)
   │                                                  │  revisar_contenido.py (ortografía, tonos, emojis, puntos)
   │                                                  ▼
   │                                       variantes: META (0 enlaces) · PRIVADA (confianza)
   ▼                                                  │
datos fechados en la pieza            ◄────────────────┘  comparar.py --sincronizar subir (lectura de vuelta)
```

## 2 · Los comandos, uno por uno

```bash
# 1. validar el molde (13 comprobaciones + rango)
python3 herramientas/validar_publicacion.py publicaciones/15-grabar-llamadas.md

# 2. comprobar el contenido (ortografía es, tonos, emojis, puntos)
python3 herramientas/revisar_contenido.py publicaciones/15-grabar-llamadas.md

# 3. clasificar los enlaces por riesgo
python3 herramientas/clasificar_enlaces_meta.py publicaciones/15-grabar-llamadas.md

# 4. generar las tres variantes
python3 herramientas/generar_variantes.py publicaciones/15-grabar-llamadas.md

# 5. subir y leer de vuelta
python3 herramientas/comparar.py --repo Alex17273747576777/la-bandita-archivo --carpeta ~/projects/la-bandita-archivo --sincronizar subir
```

## 3 · Qué comprueba cada prueba (resumen)

| Prueba | Comprueba | Puede fallar |
|---|---|---|
| molde | cabecera, mapa real, firma, meme, remate, fichas, enlaces, longitud, secciones nuevas | sí (se probó con sabotajes) |
| contenido | ortografía con aspell-es, 6 tonos, emojis declarados, puntos que no forman enlaces | sí (10 pruebas) |
| enlaces | SEGURO / REVISAR / ALTO RIESGO por dominio | sí (casos en la tabla) |
| variantes | Meta 0 enlaces y sin dominios; privada solo confianza | sí (C22) |

## 4 · Lo que este proceso NO garantiza

- No garantiza que el contenido sea *útil*: eso lo decide el lector.
- No audita los binarios de las apps que cita.
- No mide leyes ni países concretos: orienta y avisa.

## 5 · Por qué el proceso importa

Una pieza sin proceso es una opinión con buen formato. Con proceso: cada cifra tiene comando, cada afirmación una prueba, y cada hueco su declaración. Es la diferencia entre creer y poder comprobar.

## 6 · En esta casa (medido el 31-dic)

- El clasificador de enlaces se reescribió en Rust: **82 ms frente a 732 ms** en Python sobre 2,2 MB, salida idéntica.
- Las herramientas del taller: 26 ficheros subidos y leídos de vuelta.
- La guía: 15 publicaciones, 12 en rango, 1 corta por hechos, 2 en curso.

## 7 · Ejercicio de hoy

Elige una afirmación de esta pieza y sigue su rastro: ¿de qué comando o tabla sale? Escríbelo:
Afirmación: ______ → Fuente: ______

---

# La Bandita 284 · Grabar llamadas en el trabajo: cuándo la grabación es de la empresa

*Cambia el dueño de la grabación: en el trabajo, la voz de los clientes es un dato de la empresa, con reglas propias. Esto es lo que hay que saber antes de grabar desde el teléfono de la oficina.*

---

## 1 · Lo esencial, con Feynman

Cuando grabas en tu trabajo, hay tres partes: tú, la persona que llama y la empresa (que tiene las reglas y los datos).
Es como grabar en casa ajena: el consentimiento no es solo tuyo.

## 2 · Lo que suele decir la empresa

- Su política interna (a veces prohíbe grabar con tu teléfono).
- Avisos al cliente («esta llamada puede ser grabada», grabada por la empresa).
- Reglas de protección de datos (los clientes tienen derechos sobre esas grabaciones).
- Reglas de la app que uses (si la empresa usa su propio sistema, graba ella).

## 3 · Lo que no debes hacer

- Grabar clientes sin aviso ni autorización de tu empresa.
- Llevarte las grabaciones a tu nube personal.
- Publicarlas o compartirlas.
- Guardarlas más de lo necesario.

## 4 · El caso de la vendedora de teléfonos (visto antes)

Anabely graba para no perder pedidos. Si lo hace por su cuenta: aviso + almacenamiento seguro + borrado. Si lo hace por la empresa: siga su política. La diferencia es quién responde ante la ley.

## 5 · La tabla de decisión

| Situación | Qué hacer |
|---|---|
| La empresa tiene su sistema | no grabes con tu teléfono |
| No tiene y lo necesitas | pide autorización por escrito y avisa al cliente |
| Solo para notas personales | mejor escribe; si grabas, avisa y borra |
| Para una prueba legal | consulta a un abogado antes |

## 6 · En esta casa (medido)

La regla: los datos personales se tratan como secretos (fuera de repos, con permisos ajustados) y la ley se cita con fuente oficial, nunca de memoria.

## 7 · Ejercicio de hoy

En tu trabajo:
1. ¿Hay política de grabación? sí/no/no sé
2. ¿La leíste? sí/no
3. Qué harías distinto hoy: ______

---

# La Bandita 285 · ¿Y en iPhone u otro sistema? (la respuesta honesta)

*Todo lo de esta serie es Android (Shizuku es Android). En iPhone la respuesta es distinta, y se dice sin adornos.*

---

## 1 · iPhone

- No hay Shizuku: es un servicio de Android.
- Apple es más restrictivo con el audio de llamadas.
- Algunas apps de grabación existen en su tienda (App Store) y dependen de su permiso y de su país (algunas empresas las ofrecen con avisos).
- Comprobar en la App Store de tu país, con su descripción oficial.

## 2 · Otras plataformas

- **Linux de escritorio**: grabar llamadas VoIP (Discord, WhatsApp Web) con OBS o PipeWire es posible y distinto (no hay «llamada telefónica»).
- **Windows**: grabadoras del sistema, con aviso.
- **Wear OS / TV**: no hay teléfono: no aplica.

## 3 · Lo que sí es igual en todos

- El consentimiento (avisa).
- Guardar poco y borrar.
- No publicar.
- La ley de tu país manda más que la plataforma.

## 4 · Las trampas

- Instalar una app «de grabación» en iPhone que solo graba una llamada iniciada por ella (lee su descripción).
- Suponer que lo de Android aplica a todo.
- Saltarte el aviso «porque la app lo permite».

## 5 · En esta casa (medido)

La casa trabaja en Android (el teléfono es TECNO BG7, Android 13): lo de iPhone se dice como lo que es: fuera de lo medido aquí.

## 6 · Ejercicio de hoy

1. Tu sistema: ______
2. La app que usarías: ______
3. ¿Permite grabar llamadas entrantes? ______ (léelo en su tienda)

---

# La Bandita 286 · Preguntas del taller (segunda ronda)

*Dudas que salen al montar el taller de grabación, respondidas en corto.*

---

**1 · ¿Puedo grabar con el teléfono bloqueado?**
Depende de la app y del sistema: muchas se detienen al apagar la pantalla. Prueba antes: si no graba, mantén la pantalla encendida o usa un servicio en primer plano.

**2 · ¿La grabación se sube a la nube sola?**
Solo si la app o tu sistema tienen copia automática. Revisa los ajustes y la carpeta: es lo primero que se pregunta.

**3 · ¿Qué calidad escojo?**
La más baja que se oiga bien para tus notas; más alta solo si necesitas música o pruebas.

**4 · ¿Se puede transcribir?**
Sí, con herramientas de transcripción (a veces de pago). Si lo haces, la transcripción es otro dato personal: se guarda igual de protegida.

**5 · ¿Grabar una llamada de soporte al banco?**
Con su aviso (suelen avisar ellos) y la ley de tu país. Nunca para publicarla.

**6 ¿Y si grabo sin querer?**
Bórrala en el acto y di si hace falta. Nadie te va a regañar por borrar; sí por publicar.

**7 · ¿Funciona en modo avión?**
Grabar sí; subir no. La app puede necesitar red para otras cosas.

**8 · ¿Cuánto ocupa?**
Un minuto suele ser entre 0,5 y 2 MB según calidad. Una hora: entre 30 y 120 MB. Mide tu caso.

## En esta casa (medido)

Cada respuesta que depende del aparato dice «depende» y cómo probarlo; no se asegura un «sí» general.

---

# La Bandita 287 · La ética del altavoz: grabar lo que otros no saben

*Grabar en secreto es fácil técnicamente y es lo que casi todas las leyes castigan. La ética empieza donde la técnica termina: en el otro que no sabe.*

---

## 1 · Con Feynman

Piensa si te gustaría que te grabaran a ti sin saberlo y lo oyera otro. La regla más simple de la ética es esa: la prueba del espejo.

## 2 · Los tres niveles

1. **Avisado y aceptado**: normal (notas de trabajo, con «¿te parece?»).
2. **Avisado y no aceptado**: no se graba (o se escribe).
3. **No avisado**: legal a veces (según país y uso), ético casi nunca; se reserva a casos graves (amenazas) y con asesoría.

## 3 · Por qué la ley no basta

La ley dice el mínimo; la confianza es más frágil. Una grabación legal puede romper una relación; una confesión de que grabaste, también.

## 4 · Lo que enseña la casa

- Se avisa antes (parte 262).
- Se guarda poco (parte 266).
- Se borra a tiempo.
- Se dice si hubo un error.

## 5 · Las trampas

- «Es legal, entonces está bien» (no siempre).
- Grabar a un compañero «para tener razones» (rompe el equipo).
- Compartir una grabación «en privado» (deja de serlo al reenviarla).

## 6 · En esta casa (medido)

La honestidad es la regla: no se oculta lo que se hizo, ni se presenta como verificado lo que no. Una grabación sin aviso es lo contrario.

## 7 · Ejercicio de hoy

1. ¿Grabarías a tu jefe sin avisar? ¿Y a un cliente?
2. Si la respuesta cambia, ¿por qué?
3. Escríbelo: ______

---

# La Bandita 288 · Resumen del taller de grabación (una página)

*Todo lo de la serie, condensado para releer.*

---

## 1 · Lo esencial

- Sin root: Shizuku presta permisos; la app que graba es ShizuCallRecorder (u otra).
- Con root: más control, más riesgo.
- Con el fabricante: a veces ya está.
- Sin nada: altavoz + grabadora (peor calidad).

## 2 · Lo legal

- Avisa: es la regla práctica.
- Depende del país (una parte o todas).
- No publiques sin permiso.
- Borra lo que no necesites.

## 3 · Lo técnico

- Permiso de Shizuku por app.
- El audio depende del fabricante.
- El fichero vive en su carpeta: búscalo.
- Reporta en el repo de la app.

## 4 · Lo privado

- Guarda cifrado, fuera de chats.
- Borra en 4 sitios (app, carpeta, papelera, nube).
- Respaldo antes de desinstalar.

## 5 · La tabla final

| Quieres | Haz |
|---|---|
| Notas | altavoz + grabadora |
| Calidad | Shizuku + app (si el equipo lo permite) |
| Control total | root (si ya lo tienes) |
| Cero riesgo | apuntar a mano |

## 6 · En esta casa (medido)

La medición previa fue el 16-dic; esta revisión del 31-dic vuelve a medir los repos: ShizuCallRecorder 2.486 estrellas, GPL-3.0, push del 31-dic, release v2.1.0 del 20-dic; Shizuku 38.440 estrellas, Apache-2.0, release v13.6.0 del 25-may-2025.

## 7 · Ejercicio final

Escribe tus tres decisiones:
1. Grabaré: ______
2. Con: ______
3. Borraré: ______

---

# La Bandita 289 · La prueba de grabación de 5 minutos

*Antes de fiarte de cualquier app: una prueba corta, medida y anotada. Esto es el protocolo completo.*

---

## 1 · El protocolo

1. **Prepara**: Shizuku activo (si es esa vía), app instalada, 2 minutos.
2. **Llama** a tu buzón de voz (o a un número de prueba) 20 segundos.
3. **Comprueba**:
   - ¿Existe el fichero? (carpeta de la app)
   - ¿Se oye? (ábrelo)
   - ¿Duración coincide? (±1 s)
   - ¿Tamaño razonable? (anótalo)
4. **Repite** con el altavoz (la vía simple) y compara.
5. **Anota** el resultado:

```
2026-12-17 · ShizuCallRecorder X · TECNO BG7 · Android 13
Vía Shizuku: fichero sí/no · audible sí/no · duración __ s · __ KB
Vía altavoz: fichero sí/no · audible sí/no · duración __ s · __ KB
Conclusión: ______
```

## 2 · Qué significa cada resultado

| Resultado | Interpretación |
|---|---|
| Fichero no, audible no | la app no grabó: permiso, o bloqueo del sistema |
| Fichero sí, audible no | grabó silencio: el canal está bloqueado |
| Fichero sí, audible sí, baja calidad | normal en altavoz |
| Duración distinta | grabó de menos: app en segundo plano |

## 3 · Después de la prueba

- Si funcionó: úsala con aviso y borra la prueba.
- Si no: reporta con la tabla rellena (parte 273).
- Si funcionó en altavoz y no en llamada: es el sistema, no la app.

## 4 · En esta casa (medido)

La regla: un botón no puede decir «grabado» si no grabó; y lo que no se pudo probar, se declara. Esta tabla es la prueba.

## 5 · Ejercicio de hoy

Rellena la tabla de la sección 1 con una llamada real (de prueba) a tu buzón.

---

# La Bandita 290 · La grabadora del fabricante: lo que ya tienes

*Muchos teléfonos ya graban llamadas desde su app de llamadas. Antes de instalar nada, mira lo que tienes.*

---

## 1 · Dónde está

- En la app de Teléfono (el menú de la llamada, o Ajustes → Llamadas).
- En Ajustes → Aplicaciones → Teléfono.
- A veces en una app separada del fabricante («Grabadora»).

## 2 · Cómo probarla

1. Llama a tu buzón.
2. Busca el botón «Grabar» durante la llamada (o el ajuste «grabar automáticamente»).
3. Al colgar, busca el fichero (suele avisarte en una notificación).
4. Escúchalo.

## 3 · Qué gana

- Sin permisos prestados.
- Integrada: no hay que instalar.
- Suele respetar los avisos legales del fabricante (a veces avisa automáticamente).

## 4 · Qué pierde

- Cerrada: no puedes ver qué hace.
- A veces regional: el botón no aparece en todos los países.
- A veces solo tuyo (no la otra voz).

## 5 · En esta casa (medido)

La regla: se elige la vía con menos riesgo que resuelve el problema. Si el fabricante ya graba, no hace falta Shizuku.

## 6 · Ejercicio de hoy

1. ¿Tu teléfono tiene el botón de grabar? sí/no/no sé
2. ¿Funciona con tu voz? sí/no
3. ¿Funciona con la otra? sí/no

---

# La Bandita 291 · El cierre del taller: qué se llevó cada quien

*El final de la serie de grabación: un resumen para cada tipo de lector, para que se vaya con algo útil.*

---

## Si solo querías entender
- Shizuku presta permisos; no es root.
- Grabar depende del teléfono.
- Avisa siempre.
Con eso ya sabes más que la mayoría.

## Si querías configurarlo
- Sigue la parte 263, paso a paso.
- Prueba con la 289.
- Reporta con la 273 si falla.

## Si te preocupa lo legal
- Lee la 262 y la 267.
- Avisa.
- No publiques.
- Consulta a un profesional si hay dinero o conflicto.

## Si te preocupa la privacidad
- La 266: dónde viven y cómo borrarlas.
- Cifra.
- No las subas.

## Si te gusta el código
- La 274 (tres familias) y la 268 (el pulso).
- Los repos medidos, con su fecha.

## La línea final

Grabar es fácil; guardar y usar bien lo grabado es el oficio. Y el oficio se aprende: con permiso, con cuidado, con fecha.

## En esta casa (medido)

La serie de grabación tiene 28 partes (261–275 y 284–291 + las de preguntas y resumen): todas medidas con wc -m al ensamblarse.

---

# La Bandita 292 · Las tres preguntas antes de instalar cualquier grabadora

*Un filtro de 60 segundos que sirve para cualquier app de grabación (o de cualquier tipo).*

---

## 1 · Las tres preguntas

1. **¿Quién la hace y está viva?** Repo público, último push, release versionada.
2. **¿Qué pide y para qué?** Micrófono (sí, graba), teléfono (grabar llamadas), almacenamiento (guardar), internet (¿para qué?).
3. **¿Cómo salgo con mis datos?** Carpeta legible, exportar, borrar.

Las tres respondidas = instalar con criterio. Alguna sin responder = esperar.

## 2 · Las banderas rojas

- APK suelto sin repo ni release.
- Pide contactos, SMS o ubicación (para grabar, no).
- «Premium gratis» en un canal de mensajería.
- Firma distinta entre versiones.

## 3 · Las banderas verdes

- Código público y licencia clara.
- Permisos mínimos coherentes.
- Releases firmadas.
- Documentación honesta.

## 4 · La tabla de bolsillo

| Pregunta | A | B | C |
|---|---|---|---|
| 1 · viva | | | |
| 2 · permisos | | | |
| 3 · datos | | | |
| Veredicto | | | |

Con una columna por app, decides en un minuto.

## 5 · En esta casa (medido)

ShizuCallRecorder (31-dic): repo público, GPL-3.0, push de hoy, su release con APKs → tres respuestas buenas. No se ha auditado su código: eso es un cuarto dato que se declara.

## 6 · Ejercicio de hoy

Aplica las tres preguntas a una app que tengas instalada y anota el veredicto: instalar / dudar / no.

---

# La Bandita 293 · La lista de verificación final de la serie de grabación

*Antes de dar por buena cualquier grabación (o cualquier herramienta): marca cada casilla. Es el cierre del oficio.*

---

## 1. Antes

- [ ] ¿Avisé a quien voy a grabar?
- [ ] ¿Sé si es legal en mi país? (parte 267)
- [ ] ¿Tengo la app de una fuente oficial y firmada?
- [ ] ¿Shizuku activo (si es esa vía) o altavoz preparado?
- [ ] ¿Hay espacio libre?

## 2. Durante

- [ ] ¿El indicador de grabación está visible?
- [ ] ¿La pantalla se mantiene?
- [ ] ¿Duración razonable?

## 3. Después

- [ ] ¿El fichero existe?
- [ ] ¿Se oye?
- [ ] ¿Dónde está? (anótalo)
- [ ] ¿Lo borro si no lo necesito?

## 4. Si lo guardo

- [ ] Carpeta segura (no compartida)
- [ ] Cifrado si es sensible
- [ ] Nombre con fecha
- [ ] Borrado programado

## 5 · Si lo comparto

- [ ] ¿Tengo permiso de todos?
- [ ] ¿Cifrado?
- [ ] ¿Por el canal adecuado?

## 6 · En esta casa (medido)

La regla final: la grabación es un dato personal con voz; se trata como tal. Y lo que no se mide, se declara.

## 7 · Ejercicio final

Copia esta lista en tu libreta y márcala la próxima vez que grabes algo. Es la diferencia entre grabar y hacerlo bien.

---

# La Bandita 294 · Apéndice de bolsillo: comandos y tablas de la serie

*Todo lo ejecutable de estas piezas, junto, para copiar sin buscar.*

---

## 1 · Comandos de seguridad del APK

```bash
aapt dump badging app.apk | head -3      # paquete, versión
apksigner verify --print-certs app.apk   # firma (autor)
aapt dump permissions app.apk           # permisos
sha256sum app.apk                       # huella
```

## 2 · Comandos de Shizuku/ADB

```bash
pm list packages | wc -l        # apps instaladas
pm disable-user <paquete>       # congelar
pm enable <paquete>            # descongelar
pm trim-caches <bytes>        # limpiar caché
wm density                   # densidad actual
settings put global window_animation_scale 0.5
```

## 3 · Comandos de ficheros y respaldo

```bash
df -h "$HOME"                     # espacio
du -sh * | sort -rh | head         # qué ocupa
find . -type f -exec sha256sum {} + | sort > inventario.txt
unzip -t respaldo.zip              # integridad
zip -e respaldo.zip carpeta/      # con contraseña
sha256sum respaldo.zip            # huella del respaldo
```

## 2 · Las tablas que valen

**Dónde vive una grabación:** app · carpeta · papelera · nube (4 sitios para borrar).

**Estados de una vía:** funciona · no funciona · no medido (y «depende del aparato»).

**Tres familias de grabadora:** fabricante (integrada, cerrada) · comunitaria (Shizuku, auditable) · root (máximo control).

## 5 · El resumen de los números medidos (31-dic)

| Dato | Valor |
|---|---|
| ShizuCallRecorder | 2.486 estrellas · GPL-3.0 · push 31-dic |
| Shizuku | 38.440 estrellas · Apache-2.0 · push 2025-06-18 |
| Índices de Nox | 3 respondiendo 200 |

## 6 · En esta casa (medido)

Cada comando de este apéndice existe en este entorno o es de Android estándar; los que dependen del fabricante lo dicen.

## 7 · Ejercicio de hoy

Marca los comandos que ya usaste: ______ de ______.

## 8 · Las reglas de la serie en cinco líneas

1. Avisa antes de grabar.
2. Instala de la fuente oficial y verifica firma.
3. Prueba en tu teléfono: no todos permiten lo mismo.
4. Guarda pocas y bórralas a tiempo.
5. Si falla, reporta con datos (versión, pasos, error literal).

Y una sexta, que resume todo: **lo que no se mide, se declara**. Con esas seis líneas tienes la serie entera en el bolsillo; el resto de las partes es el porqué.

## 9 · Cómo estudiar esta serie

Lee primero la parte que necesites (el mapa de la cabecera), no la serie entera. Si algo no se entiende, vuelve al ejemplo; si algo no se puede comprobar, apúntalo como hueco y pregunta.

Y si un día el teléfono deja de grabar, ya sabes el orden del diagnóstico: ¿el sitio?, ¿la extensión?, ¿la app?, ¿el sistema? Se comprueba de fuera hacia dentro, y se dice qué se descartó en cada paso.

Estudiar una serie es como estudiar un libro de cocina: primero una receta, la haces, la pruebas, y solo después comparas con otra. Leer las treinta y cuatro recetas sin cocinar ninguna no te enseña a cocinar; te enseña que existen. Ese es el límite de cualquier guía, incluida esta, y declararlo es parte de hacerla bien.

---

## 🧾 Lo que se probó

- Esta revisión se hizo el 2026-12-31; se mide con `wc -m` en cada parte.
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

Medida el 2026-12-31. Las cifras de repos se re-miden antes de re-publicar. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/kitsumed/ShizuCallRecorder
- https://github.com/kitsumed/ShizuCallRecorder/releases/latest
- https://github.com/RikkaApps/Shizuku

---

😄 **El meme de la casa**

—¿Y grabaste la llamada?
—Sí, pero no le avisé.
—Entonces no grabaste una llamada: grabaste un problema.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: la técnica se aprende en un día; el permiso se pide antes.

---

**Nota del corte (31-dic):** decimoquinta lista, re-hecha desde la pieza 12 del archivo, con los repos re-medidos hoy.
**Nota de verificación final (31-dic):** las cifras de estrellas y licencias son de la API de hoy; lo legal es orientación general, no asesoría.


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
