# Publicación 03 · El ecosistema open source

La Bandita · 14 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🪞 Espejos y copias
├── ⚖️ Ética de copiar
├── 🏪 Tiendas de apps
├── 🧩 Extensiones y repositorios
├── 💾 Respaldos entre apps
├── 🔗 Rastreadores
├── 🔒 Privacidad
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La tercera guía de La Bandita: el ecosistema donde viven las apps que usas. De dónde salen, cómo se copian sin perder el origen, qué es legítimo y qué no, cómo se respaldan tus datos y qué dice tu app de ti.

**Qué se verifica aquí.** Cada afirmación sobre el ecosistema (tiendas, extensiones, formatos de respaldo, rastreadores) sale de la documentación de los propios proyectos o de una medición hecha hoy, con su fecha.

**Qué se aprende.** A distinguir un espejo de un original, a copiar con ética (estructura sí, marca no), a usar tiendas con criterio, a configurar extensiones, a mover tu biblioteca entre apps sin perderla y a decidir qué compartes con un rastreador.

**A quién le sirve.** A quien ya usa apps de manga/anime y quiere dejar de depender de una sola, y a quien quiere entender el ecosistema sin tecnicismos.

**Qué NO encontrarás.** Promesas de que una app «nunca fallará», ni listas de enlaces sin fecha, ni instrucciones para saltarse la ley. Si algo no se pudo comprobar, lo dirá.

---

# La Bandita 23 · Espejar contenido: copia propia sin perder el origen

*Tener una copia para consultar offline es legítimo. Lo que la hace buena (o mala) es que conserve el origen: quién lo hizo, de dónde salió y de qué fecha.*

---

## 1 · La idea, con Feynman

Espejar es como fotografiar una pintura para llevarla contigo: si tu foto dice «Rembrandt, 1642, Museo X» al pie, sirve para estudiar; si alguien recorta el pie y firma con su nombre, la copia se convierte en un plagio aunque los píxeles sean los mismos.
La copia no es el problema. El origen perdido, sí.

---

## 2 · Qué es un espejo (y qué no)

| Es | No es |
|---|---|
| Una copia **con enlace al original** | Un nuevo original |
| Con **fecha** del clon y proceso de actualización | Una foto que envejece sin decirlo |
| Con la **licencia** del original respetada | Código ajeno con tu nombre encima |
| Para **consultar offline** o analizar | Para hacerte pasar por el autor |

**La regla de oro:** el espejo siempre tiene un `README` que dice: «esto es un clon de [URL original], clonado el [fecha], se actualiza con `git pull`, licencia [la suya]».

---

## 3 · Cómo se espeja bien (paso a paso)

1. **Mira la licencia del original.** ¿Permite copiar y redistribuir? Si no hay licencia: solo consultar, no espejar.
2. **Clona con remoto**, no como foto:
   ```bash
   git clone --depth 1 https://github.com/original/proyecto.git
   cd proyecto
   git remote add upstream https://github.com/original/proyecto.git
   ```
3. **Añade tu README de espejo** (origen, fecha, licencia, proceso).
4. **Publica en tu forja** (GitHub/GitLab/Codeberg) con el mismo nombre + «-espejo» si quieres claridad.
5. **Actualiza** periódicamente: `git pull upstream main`.
6. **Nunca** aceptes cambios del espejo como si fueran del original: los del original van al original.

---

## 4 · Las trampas

- **Espejo sin remoto**: se queda viejo al día siguiente y nadie lo sabe.
- **Espejo con licencia cambiada**: viola el permiso del autor.
- **Espejo que se presenta como el original**: confunde a la comunidad y al buscador.
- **Espejar repos ajenos sin permiso**: aunque la licencia lo permita, la cortesía y la marca importan; si es para analizar, se hace local (clon de trabajo) y no se publica.
- **Guardar secretos en el espejo**: un clon puede llevar tokens en ficheros de configuración: se revisan antes de publicar.

---

## 5 · En esta casa (medido)

- El sistema de espejos de estado (`espejo.py`) guarda 13 repos como **manifiesto** (HEAD, issues, releases, historial JSONL), no como copia de código: pesa 10 KB, no 2,8 GB. El código pesa y se clona aparte, podado, cuando se va a leer.
- Cada repo del espejo lleva `leidoEn` (fecha de lectura) y un repo que falla se marca `parcial`, conservando su último estado bueno.
- Un clon incompleto (78 MB de 267) se detectó comparando con la API y se volvió a bajar entero. El origen no se da por copiado hasta que el árbol coincide.

---

## 6 · Ejercicio de hoy

Elige un proyecto que quieras leer offline:
1. Su licencia: ______
2. ¿Permite copia? ______
3. Clonado el: ______
4. Tu README de espejo dice el origen: sí / no

Con las cuatro respuestas, tu copia conserva el origen.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 24 · Ética de copiar: estructura sí, marca no

*La línea entre aprender de algo bueno y apropiarse de ello no es gris: está escrita en dos palabras: estructura y marca. Se copia la primera; la segunda, jamás.*

---

## 1 · La idea, con Feynman

Si ves una silla bien diseñada, puedes hacer tu propia silla con la misma idea (cuatro patas, respaldo, asiento a cierta altura): eso es copiar estructura, y es cómo avanza la humanidad.
Lo que no puedes es pegarle el logotipo del fabricante y venderla como suya: eso es copiar marca, y es engaño.
La estructura es el «cómo funciona»; la marca es el «quién lo hizo».

---

## 2 · La tabla de la línea

| Se puede tomar | No se puede tomar |
|---|---|
| La arquitectura (cómo ordena la información) | El nombre del producto |
| El patrón de interacción que resuelve un problema | El logotipo y el icono |
| La idea de una función | Las fuentes con licencia |
| Las convenciones del ecosistema (Material, HIG) | Las ilustraciones y los recursos visuales |
| La lección técnica de un informe | Su texto, palabra por palabra |
| Las tablas de datos públicos | Los datos privados de alguien |

**Regla de la casa, escrita en las normas:** «Se copia estructura, jamás marca, logotipos, iconos, fuentes con licencia ni recursos de otro producto. La referencia se cita».

---

## 3 · Los casos prácticos

### Aprender de una app
- Leer su código (si tiene licencia) → aprender el patrón → aplicarlo en tu proyecto con tu propio estilo.
- Citar de dónde aprendiste en tu README.

### Hacer un fork
- Mantener el nombre y la marca del original **no**: cambia nombre e icono (el original lo pide en su CONTRIBUTING, casi siempre).
- Mantener licencia y créditos: sí.

### Escribir tu propia versión
- La idea de una función no es propiedad de nadie (copyright no cubre ideas); el código concreto sí.
- Escribe tu implementación con tu propio código, no copies el suyo línea a línea.

### Publicar una guía
- Puedes contar la misma lección con tus palabras y tus ejemplos.
- No puedes copiar el texto de otra guía sin su permiso (aunque sea open source, la licencia manda: CC BY pide atribución; CC BY-SA, compartir igual).

---

## 4 · Las trampas del copiar

- **Cambiar solo colores y nombre**: sigue siendo la marca ajena con disfraz.
- **Copiar un README entero**: es texto de otro autor.
- **Copiar una tabla de datos privada**: no es público.
- **«Es open source, puedo hacer lo que quiera»**: la licencia pone condiciones (atribución, copyleft).
- **Usar iconos de un pack sin leer su licencia**: muchos son gratis para uso personal, no comercial.

---

## 5 · Qué hacer si quieres citar

1. Cita corta, entre comillas, con autor y enlace.
2. Si es largo, resume con tus palabras y enlaza.
3. Si es código, respeta su licencia (y si es GPL, tu obra derivada también).

---

## 6 · En esta casa

- Las publicaciones citan sus fuentes y los forks mantienen su licencia.
- El kit de diseño copia patrones (jerarquía, rejilla, muelle) de Material Expressive y cita las referencias; no copia sus componentes.
- Cuando se detectó un README heredado en un fork, se anotó como hallazgo: la marca no se cambia sin decir que se cambió.

---

## 7 · Ejercicio de hoy

Piensa en algo que hiciste inspirándote en otra cosa (un dibujo, una app, un texto):
1. Qué tomé: ______ (estructura / marca)
2. Lo cité: sí / no
3. Si no lo cité, ¿qué debería hacer?

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

## ❓ Preguntas frecuentes

**1 · ¿Puedo copiar un proyecto open source?**
Depende de su licencia: MIT/Apache casi siempre sí con aviso; GPL/AGPL exigen que tu versión también sea libre. Sin licencia: solo consultar.

**2 · ¿Es legal espejar un repo?**
Si su licencia lo permite y conservas atribución y condiciones, sí. Para analizar, mejor un clon local sin publicar.

**3 · ¿Por qué no puedo copiar el icono?**
Porque el icono es marca y suele tener derechos distintos al código. Se copia el patrón, no la marca.

**4 · ¿Un fork debe cambiar el nombre?**
Sí, casi siempre: el proyecto original lo pide en su guía de contribución, y evita confusión.

**5 · ¿Mi respaldo de una app sirve en otra?**
A veces: depende del formato y del paquete. Se prueba en la app nueva antes de borrar la vieja.

**6 · ¿Qué hago si un enlace de la guía muere?**
Se anota, se busca la fuente alternativa (como el enlace de DarshanComputing, sustituido por su sitio oficial) y se actualiza con fecha.

## 🔗 Enlaces

- https://github.com/fmhy/FMHYedit (el wiki de referencia de recursos, clonado para consulta)
- https://f-droid.org (tienda de apps open source)

---

—¿Y puedo copiar lo que quiera?
—Puedes aprender lo que quieras; copiar tiene permiso, no memoria.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el que conserva el origen de lo que copia no se pierde a sí mismo.

---

**Nota del corte (14-dic):** tercera publicación, abierta con las partes 23 y 24; crece con las próximas partes hasta el rango de la casa.
