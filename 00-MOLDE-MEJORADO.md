# Molde mejorado de publicaciones · La Bandita (2026-12-14)

Combina lo que exige el **Manual v3.1** con lo aprendido en esta casa (reglas 13–24, tres
invariantes, medición en vivo). Es la forma de escribir las publicaciones de ahora en adelante.

## 0 · La prueba única antes de publicar

> **¿Qué ayuda esto a decidir mejor y qué le evita perder a quien lee?**

Las dos mitades: la positiva (qué decisión mejora) y la negativa (qué pérdida evita). Si no sale
con claridad, no se publica.

## 1 · Presupuestos de longitud (medidos con `wc -m`)

| Plataforma | Tope | Rango obligatorio de la casa |
|---|---:|---|
| WhatsApp | ≤63.000 | **50.000–84.000** (máximo de la casa) |
| Facebook | ≤40.000 | se recorta con criterio, nunca se rellena |

Una lista = la publicación entera, no cada parte. Cada parte se mide al añadirse.

## 2 · El molde, sección por sección

### Cabecera
```
Publicación NN — [Título descriptivo]

La Bandita · [DD de mes de AAAA]
```
- NN siempre con dos dígitos (`01`, no `1`).
- Título descriptivo, no eslogan: dice qué contiene, no promete.
- Fecha de corte en palabras, una sola; si hay dos cortes, la otra va en nota al pie.

### Mapa de la guía
```
🗺️ Mapa de esta guía
├── ⚡ En una página
├── [secciones del tema]
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces
```
5 a 12 secciones, fiel al contenido real (prometer una sección ausente es fallo).

### En una página (3–5 párrafos)
¿Qué es esto? ¿Qué se verifica aquí? ¿Qué se aprende? ¿A quién le sirve? Con el estado del
corte declarado.

### Fichas (en este orden exacto)
**Nombre** · URL completa · ★N · versión (fecha) · push (fecha) · licencia en texto exacto ·
descripción **citada** del repo (o «sin descripción en su casa») · notas de la casa.

Una ficha sin versión, fecha, push y licencia no es una ficha: es un eslogan.

### Preguntas frecuentes
6–12, sacadas de dudas reales (issues, foros), con respuestas honestas: si no se sabe, se dice.

### Enlaces
Todos los citados en el cuerpo, y ninguno de la lista sin estar en el cuerpo. Completos
(`https://…`) y abiertos al corte o declarados.

### Cierre
1. **Meme original** de dos líneas (verdad, simpatía, proporción).
2. **Firma textual**, sin variación: *La Bandita informa a partir de fuentes fechadas.*
3. **Remate propio** de 1–3 líneas, específico de la pieza.

### Notas al pie (fechadas)
Tipos: mudanza · verificación final · del corte · corrección · pendiente. Sin fecha no existen.
Toda corrección es **visible**: se edita, se anota con fecha y se corrige la gemela el mismo día.

## 3 · Las reglas nuevas que se suman al molde

- **Tres invariantes**: nada se aprueba por silencio · nada se corrige sin dejar rastro · nada se mide una sola vez.
- **Toda cifra sale de un archivo o comando**, con fecha. Nunca de memoria.
- **Cita fechada ≠ cita viva**: un recurso citado con fecha no se juzga con el criterio de hoy.
- **Estados que no se confunden**: `NOCOMPILA`, `SIN DEPENDENCIAS`, «no cazado», VERIFICADO / PARCIAL / SIN_VERIFICAR.
- **Prohibido**: superlativos absolutos, autoridad vacía, promesas de vigilancia sin mecanismo, índices de instalación, claves, APKs de mods, Discord de terceros, datos de terceros, URLs por analogía, fechas de dos cortes, correcciones silenciosas.
- **Nada se imprime secreto**: ni en la pieza ni en el informe.
- **El hueco se declara**: «no comprobado al corte, motivo y fecha» es una respuesta válida; inventar no.

## 4 · Checklist de entrega

- [ ] Cabecera con NN, título descriptivo y corte real.
- [ ] Mapa fiel a las secciones reales.
- [ ] En una página con estado del corte.
- [ ] Fichas completas (URL, ★, versión, fecha, push, licencia, descripción citada, notas).
- [ ] FAQ 6–12 con respuestas honestas.
- [ ] Enlaces coincidiendo con el cuerpo.
- [ ] Meme original + firma textual + remate propio.
- [ ] Notas al pie fechadas (o declarada su ausencia).
- [ ] `wc -m` dentro del tope de la plataforma y en el rango de la casa.
- [ ] Cero prohibiciones; cero meta-comentarios del proceso.
- [ ] Estado declarado: **VERDE** (lista) · **VENTANA** (con pendientes declarados) · **ROJO** (bloqueada por un fallo).
- [ ] La prueba única del punto 0 respondida.

## 5 · Qué cambia respecto al estilo viejo

| Antes | Ahora |
|---|---|
| Sin presupuesto por plataforma | WA ≤63k · FB ≤40k, medido |
| Ficha sin versión/push a veces | Ficha completa o no es ficha |
| Correcciones a veces silenciosas | Corrección visible + gemela el mismo día |
| «Se auditó» como cierre | Veredicto por dimensión con bandera roja y acción |
| Promesas de vigilancia | Prohibidas sin mecanismo real declarado |
| Cifras de memoria | Cada cifra con archivo y fecha |

## 6 · Lo que el Manual v3.1 exige y no puede faltar (ampliación del molde)**Los tres daños que una pieza previene** (si no previene ninguno, no sirve):
1. *Complicación*: texto que cobra al lector un impuesto por leer → se simplifica.
2. *Dato mal verificado*: se prefiere una ficha incompleta declarada a una completa inventada.
3. *Promesa incumplida*: nada de «te avisaré» sin mecanismo real.

**La voz, cuatro atributos obligatorios:** cálida (el lector es un amigo), curiosa (descubre, no pontifica), directa (el dato antes que la opinión), humana (se lee en voz alta sin avergonzarse). Prueba del oído: si se queda sin aire, la frase es larga; si se tropieza, la sintaxis es enrevesada.

**La métrica madre:** *crecer sin que la confianza se diluya*. A veces crecer menos es crecer mejor.

**«En una página» con estructura fija:** define → alcance → delimitación (qué encontrará y qué no).

**El mapa cuenta una historia:** por dónde entra el lector, qué encuentra, cómo lo usa.

**FAQ:** preguntas reales, respuestas honestas («si no se sabe, se dice; si depende, de qué depende»), ninguna que remita a un enlace que no esté en la sección de enlaces.

**Notas al pie:** su ausencia se declara; su presencia siempre con fecha y tipo (mudanza · verificación final · del corte · corrección · pendiente).

**Entrega:** cuerpo en bloque Markdown, conteo al pie, **estado** (VERDE / VENTANA / ROJO), pendientes con fecha del próximo barrido y decisiones del dueño pendientes.

**Lo que no se entrega:** datos inventados, verificaciones fingidas, URLs sin abrir, prohibiciones violadas o corte no real. En ese caso se entrega un **borrador declarado**, con qué falta y qué se necesita para cerrarlo.

**Ritual de apertura antes de escribir:** barrido de URLs (código HTTP, título, versión visible, fecha) → registro fechado → declaración del corte. Sin barrido, la pieza no lleva la fecha del día: lleva el corte del último barrido verificado, con su nota al pie.

**Prueba de la pieza sospechosa:** la que no ha sido corregida al menos una vez probablemente nadie la miró con atención.

## 7 · Las secciones nuevas obligatorias (2026-12-15)

Además de las que ya tiene el molde, toda publicación debe incluir:

### 🧪 Lo que se probó
Qué se ejecutó de verdad para sostener la pieza: comandos, pruebas, con su resultado. Si algo no se pudo probar, se dice aquí, no se omite.

### ⚖️ Veredicto
La conclusión en tres líneas: qué se puede afirmar, qué queda como hipótesis y qué no se sabe. Un lector debe poder decidir con esto.

### 🕳️ Huecos declarados
Lo que la pieza no cubre y por qué (falta de datos, de acceso, de tiempo). Nunca se rellena; se nombra.

### 🔁 Actualización y vigencia
Cuándo se midió, cuándo caduca el dato y qué se vuelve a medir. Una pieza sin fecha de vigencia es una pieza que envejece sin aviso.
