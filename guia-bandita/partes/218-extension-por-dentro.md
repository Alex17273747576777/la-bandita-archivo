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

Ejemplo mental: pedir `sitio.com/serie/naruto`, leer el `<h1>` (título), la lista de capítulos y las imágenes de cada uno, y devolverlos.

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
