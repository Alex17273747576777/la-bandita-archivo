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
    override val baseUrl = "https://sitio.example"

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
