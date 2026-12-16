# Publicación 13 · Extensiones y fuentes: el motor del contenido

La Bandita · 16 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── ⚙️ Una extensión por dentro
├── 🛠️ Tu primera extensión mínima
├── ❓ Preguntas frecuentes
└── 📤 Compartir sin enlaces

## ⚡ En una página

**Qué es.** La decimotercera guía: cómo una app de manga/anime obtiene de verdad el contenido, a través de extensiones y fuentes, explicado desde cero.

**Qué se verifica aquí.** Las afirmaciones sobre la API de extensiones salen del árbol real de los proyectos (los paquetes congelados `eu.kanade.tachiyomi.source.*`) y de la documentación de sus repos, con fecha.

**Qué se aprende.** Qué hace una extensión por dentro (pedir, parsear, devolver imágenes), cómo se instala y se depura una, y qué significa «compatible» entre apps.

**A quién le sirve.** A quien quiere entender por qué una fuente deja de funcionar, y a quien se plantea escribir su primera extensión.

**Qué NO encontrarás.** Código de extensiones ajenas copiado, ni la promesa de que cualquier extensión funciona en cualquier app: la compatibilidad se mide.

---

# La Bandita 218 · Una extensión por dentro (sin ser el autor)

*Qué hace exactamente el paquete que le da contenido a tu app: pedir, leer y devolver. En claro.*

---

## 1 · La idea, con Feynman

Una extensión es un traductor con tres encargos:
1. **Pedir** la página al sitio (como un navegador).
2. **Leer** lo que le interesa (título, capítulos, imágenes).
3. **Devolver** esos datos en el formato que la app entiende.

Si el sitio cambia su página, el traductor se queda con el diccionario viejo: eso es «fuente caída».

## 2 · Las tres partes, con nombres

- **Conexión (HTTP)**: pide URLs, con cabeceras (User-Agent, cookies si hacen falta).
- **Parseo (HTML/JSON)**: busca en la respuesta los datos (un selector o una clave).
- **Modelo**: convierte lo encontrado a los objetos de la app (serie, capítulo, página).

Ejemplo mental: pedir `Sitio/serie/naruto`, leer el `<h1>` (título), la lista de capítulos y las imágenes de cada uno, y devolverlos.

## 3 · Las partes que la app congela

La app declara una API de extensión estable: ciertos paquetes y clases no cambian, para que las extensiones viejas sigan funcionando. Eso es la «zona congelada» que verás en las guías de contribución de los proyectos.

Si cambias de sitio en la API, rompes todas las extensiones a la vez: por eso se congela.

## 4 · Por qué una extensión se rompe

- El sitio cambió el HTML (el selector ya no encuentra nada).
- El sitio pide iniciar sesión o tiene captcha.
- El sitio bloquea por región o por User-Agent.
- La extensión vieja usa una función que la app nueva cambió (raro, si congela bien).

## 5 · Qué puedes hacer tú (usuario)

1. Actualizar la extensión (a veces el autor ya la arregló).
2. Actualizar la lista del repositorio (a veces cambió de sitio).
3. Probar otra fuente del mismo título.
4. Reportar en el repo de la extensión: sitio, pasos, error exacto.

## 6 · En esta casa (medido)

- ShinKu mantiene congelados `source-api` y `network` en `eu.kanade.tachiyomi` por compatibilidad binaria (su AGENTS lo exige).
- Los issues propios de extensiones (#111/#123 de AniZen) tratan catálogos con dos filas para el mismo paquete: el contrato, visto desde dentro.
- El repositorio de extensiones de Nox responde hoy (200) en sus tres índices (manga, anime, novela).

## 7 · Ejercicio de hoy

Abre el catálogo de extensiones de tu app y responde:
1. Una extensión instalada: ______
2. Una fuente caída: ______
3. ¿Cuándo la actualizaste: hoy o nunca? ______

---

# La Bandita 219 · Tu primera extensión mínima (con cabeza)

*No es para todos, pero es más fácil de lo que parece: una extensión es una clase que sabe pedir y devolver. Este es el esqueleto y las reglas.*

---

## 1 · Antes de empezar

- Necesitas: Kotlin, un editor, y el árbol de la API de extensión (el del linaje).
- Necesitas entender el sitio: qué URLs tiene, qué HTML devuelve.
- Necesitas respetar sus términos y la ley.

## 2 · El esqueleto (conceptual)

```kotlin
class MiFuente : HttpSource() {
    override val name = "Mi fuente"
    override val baseUrl = "sitio.example"

    override fun popularMangaRequest(page: Int) = GET("$baseUrl/popular?page=$page", headers)
    override fun popularMangaParse(response: Response) = ...
    override fun mangaDetailsParse(response: Response) = ...
    override fun chapterListParse(response: Response) = ...
    override fun pageListParse(response: Response) = ...
}
```

Cinco métodos: petición y parseo para cada cosa. El resto lo pone la clase base.

## 3 · El ciclo de trabajo

1. Abrir el sitio en un navegador y ver el HTML.
2. Escribir el parseo.
3. Ejecutarlo con la app de desarrollo.
4. Comparar con el sitio: ¿coinciden los capítulos?
5. Arreglar cuando el sitio cambie.

## 4 · Las reglas que no se negocian

- No saltarse captchas ni logins.
- No sobrecargar el sitio (pide con calma).
- No distribuir contenido con derechos.
- Declarar la licencia y el autor.
- Probar con casos raros: serie sin capítulos, imagen rota.

## 5 · Las trampas

- Selectores frágiles (se rompen con cualquier cambio).
- Suponer que todos los capítulos tienen el mismo formato.
- No manejar errores (una página rota no debe tumbar todo).
- Copiar de otra extensión sin su licencia.

## 6 · En esta casa (medido)

- La API de extensiones del linaje está documentada en los repos de los proyectos, con ejemplos.
- La regla de la casa: se cita el fichero y la línea reales; nunca una estructura de memoria.

## 7 · Ejercicio de hoy

Antes de escribir código: elige un sitio y anota:
1. URL de la lista: ______
2. URL de detalle: ______
3. Dónde están los capítulos en el HTML: ______
4. Dónde las imágenes: ______
Con esas cuatro respuestas, la extensión ya está a medio hacer.

---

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

## 📤 Compartir sin enlaces

Esta versión no lleva ningún enlace: es la que se publica en Meta (Facebook / Instagram), donde los enlaces externos pueden retirarse.

- Los recursos de esta pieza se citan por su nombre: GitHub/aniyomiorg/aniyomi, GitHub/komikku-app/anikku, sitio.example. Escríbelo en tu buscador y llegarás a su página oficial.
- Si un nombre no aparece, es que la pieza no lo citaba.
- Para la lista completa con enlaces, pídela en el grupo: se comparte en las versiones privadas.
---

—¿Y por qué se rompió mi fuente?
—Porque la web cambió; la extensión es el traductor, y hoy el original habla otro idioma.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: entender la extensión es dejar de culpar a la app.

---

**Nota del corte (16-dic):** decimotercera publicación, abierta; crece por partes hasta el rango de la casa.
