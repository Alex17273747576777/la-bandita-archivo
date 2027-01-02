# La Bandita 68 · Metadatos: cómo una app organiza tu biblioteca

*Título, autor, portada, estado, categoría, fecha… todo eso son metadatos: datos sobre tus obras. Entenderlos explica por qué una serie aparece dos veces o por qué no encuentra lo que buscas.*

---

## 1 · La idea, con Feynman

Un manga es el libro; sus metadatos son la ficha de la biblioteca: quién lo escribió, cuántos tomos, en qué estante, si lo leíste.
La app decide con la ficha: si dos fichas son iguales, junta; si difieren, separa.

---

## 2 · Los metadatos que usa una app

- Identidad: título, autor, artista, fuente y su identificador de serie.
- Estado: siguiendo, leído, pendiente, abandonado.
- Capítulos: número, fecha, páginas, marcador.
- Categorías y etiquetas propias.
- Portada y descripción (de la fuente).
- Fechas: añadido, actualizado, último leído.

## 3 · Por qué aparecen duplicados

1. La misma serie en dos fuentes (dos extensiones) → dos fichas.
2. La fuente cambió el título → nueva ficha.
3. Tú la añadiste dos veces.
4. La migración de una app a otra creó una nueva.

Por eso la fusión de duplicados existe: junta fichas que son la misma obra. Y por eso una detección por «el título contiene al otro» falla: *Naruto* y *Naruto: Boruto* son distintas.

## 4 · Cómo buscar bien

- Busca por el título original (no el traducido) y por autor.
- Si no aparece: prueba en el catálogo de otra fuente.
- Si aparece dos veces: mira la fuente de cada ficha antes de fusionar.

## 5 · Las trampas

- **Fusionar a ciegas**: pierdes capítulos de una obra distinta.
- **Cambiar de fuente sin respaldo**: la biblioteca se pierde.
- **Etiquetas enormes**: una categoría con 5.000 entradas va lenta sin índice.
- **Títulos repetidos**: *Naruto* hay varios (manga, anime, novelas): el autor desempata.

## 6 · En esta casa (medido)

- El issue #74 de ShinKu: la detección por subcadena daba 5 falsos positivos y 1 falso negativo en 8 pares reales.
- AniZen #111 y #123: la misma extensión listada dos veces si dos repos firmas distintas.
- El respaldo y migración: se preservan los `@SerialName` heredados para no perder campos al importar.

## 7 · Ejercicio de hoy

Abre tu biblioteca:
1. Una serie que aparezca dos veces: ______
2. ¿Por qué crees que se duplicó? ______
3. ¿Fusionarías sin mirar la fuente? ______

---

## 8 · Cómo se exporta la biblioteca con sus metadatos

Un respaldo no es solo la lista de títulos: lleva estado, capítulos, marcadores, categorías.

Antes de exportar:
- cuenta tus series (Ajustes o la pantalla de biblioteca),
- anota categorías y series en curso,
- elige el formato que la app destino pueda leer.

Después de importar, verifica con la misma cuenta:
- series: antes ______ / después ______
- categorías: antes ______ / después ______
- una serie al azar: ¿el capítulo leído coincide?

Si los números no cuadran, no borres la app vieja: vuelve a exportar e importar. Un respaldo sin verificar es una esperanza, y la verificación son estos tres números.

Y una nota de método: cuando compares, hazlo en el mismo momento. Si verificas a mano en dos sesiones distintas, el «después» puede haber cambiado por una sincronización del rastreador y culparás al respaldo de algo que no hizo. Un número con su hora vale más que dos números sin fecha.

La regla de la casa lo resume: se mide, se fecha y se declara; lo que no se midió, no se escribe.

Y si dudas de un número, vuelve a medirlo: repetir la medición es más barato que discutir sobre ella, y siempre deja una fecha nueva que citar.

