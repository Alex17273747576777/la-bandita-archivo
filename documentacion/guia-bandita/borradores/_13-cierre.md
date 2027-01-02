## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-16; se mide con `wc -m` en cada parte.
- Las referencias a la API de extensiones salen del árbol de los proyectos clonados y de su documentación.
- Se valida con `validar_publicacion.py` en cada pasada.

## ❓ Preguntas frecuentes

**1 · ¿Qué es una extensión?**
Un pequeño paquete que sabe leer un sitio concreto y devolver series, capítulos e imágenes a la app.

**2 · ¿Por qué una extensión deja de funcionar?**
Porque el sitio cambió su web (o su API): la extensión dejó de leerlo. Se arregla en la extensión, no en la app.

**3 · ¿Puedo escribir la mía?**
Sí: hay plantillas y APIs documentadas. Necesitas Kotlin (o el lenguaje de la plantilla) y el sitio que quieras leer.

**4 · ¿Es legal?**
Depende de lo que leas y de cómo: la misma discusión que cualquier cliente de un sitio. Se aplica la ley de tu país y los términos del sitio.

**5 · ¿Compatible significa que funciona en mi app?**
Significa que usa la misma API de extensión. La app puede tener una versión distinta; se comprueba instalándola.

**6 · ¿Dónde se reporta una extensión rota?**
En el repositorio de la extensión (no en el de la app), con el sitio y el error exacto.

## ⚖️ Veredicto

- **Afirmable**: la API de extensiones es un contrato con paquetes y clases fijos, por eso se congelan.
- **Hipótesis**: que el lector pueda escribir su primera extensión con las plantillas.
- **No se sabe**: cuántas fuentes seguirán vivas; cada una se mide por separado.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan las partes de escritura de una extensión y de depuración.
- No se ha probado ninguna extensión en un dispositivo real desde aquí.

## 🔁 Actualización

Medida el 2026-12-16. Se amplía parte a parte; cada añadido con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/aniyomiorg/aniyomi (la API de extensiones del linaje)
- https://github.com/komikku-app/anikku (otra referencia del linaje)

---

—¿Y por qué se rompió mi fuente?
—Porque la web cambió; la extensión es el traductor, y hoy el original habla otro idioma.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: entender la extensión es dejar de culpar a la app.

---

**Nota del corte (16-dic):** decimotercera publicación, abierta; crece por partes hasta el rango de la casa.
