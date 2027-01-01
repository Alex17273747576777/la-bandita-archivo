# Corrección META · tope seguro de 48.000 caracteres · 31 de diciembre de 2026

## Feynman · plantilla completa

### En palabras simples

Meta corta las entradas largas: si una publicación adaptada para Meta pasa del tope seguro, la plataforma la parte y el lector pierde el cierre, la firma y las preguntas frecuentes. Por eso cada variante META debe caber en **48.000 caracteres o menos**, con un margen deliberado bajo el límite real de menos de 49.200 por si hay pequeñas diferencias de conteo. Recortar aquí no es escribir otra guía: es quitar lo que se repite —aparatos de casos copiados uno tras otro, notas de ficha que ya están en el cuerpo, apéndices que vuelven a decir lo mismo— y dejar una sola vez, en formato breve y declarado, lo que la guía ya explicó. Lo que no se repite se conserva entero.

### Ejemplo

Es como resumir una carta larga para un sobre pequeño: no arrancas el saludo ni la firma, ni tachas las fechas; quitas las frases que dijiste tres veces y dejas una copia legible de cada idea. En la pieza 17, doce casos de evaluación y ocho lentes repetían tres párrafos idénticos tras la firma: se conserva el párrafo propio de cada caso y una sola nota común con la regla repetida. En la 21, cada ficha citaba la descripción del repositorio y una nota larga que el cuerpo ya contaba: la ficha queda con nombre, estrellas, versión con fecha, push, licencia y su advertencia principal, y el cuerpo se condensa donde repetía a las fichas o a las preguntas frecuentes.

### Lo que aún no sé / preguntas abiertas

- Esta corrección es de forma, no de fondo: no se re-verificaron en vivo repositorios, versiones ni licencias; cada afirmación que sobrevive procede del texto anterior de su propia META, contrastado con su edición pública y privada, sin añadir datos nuevos.
- Lo condensado sigue disponible íntegro en las variantes pública y privada de cada pieza, que no se han tocado; si Jarvis estima que algún párrafo concreto debe volver a la META, el hueco está declarado en la cabecera de cada fichero corregido.
- Queda en poder de Jarvis la reverificación de límites y validador y el push a GitHub y GitLab; este trabajo entrega un único commit local sin push.

### Verificado así

Punto de partida confirmado antes de tocar nada: `HEAD` local y remoto (GitHub y GitLab, `git ls-remote`) en `81b4d7bf6059fe7f3ec519afb23a3acd923444df`, rama `main`, árbol limpio. Se midieron las seis META con `wc -m` y con el validador externo de la casa (`validar_publicacion.py`, plataforma `archivo`, `--minimo 0`) en rojo solo por el tope C12. Tras cada condensación se reejecutaron `wc -m` y validador hasta dejar las seis en verde con `--maximo 48000`. Barrido de erratas sobre los seis ficheros tocados: ortografía de lo añadido, palabras consecutivas duplicadas (0), espacios finales y `git diff --check` limpio; en las seis META: 0 URLs (`https://` y `http://`), 0 símbolos de estrella `★` y exactamente 1 firma textual «La Bandita informa a partir de fuentes fechadas.», con meme antes de la firma y remate después (comprobaciones C5–C7 del validador en verde). `git status` confirma que solo cambiaron las seis META; ninguna edición pública ni PRIVADA se tocó.

### Ciclo de aprendizaje aplicado

1. **Leer:** las cuatro META fuera de tope señaladas por la auditoría de Jarvis y, tras la corrección urgente del dueño, las dos incorporadas (12 y 22); el patrón de las META hermanas que ya cumplen —en especial la 22 recién hecha y las notas de recorte de las piezas 01–15—: secciones y contenido sustantivo conservados, condensación declarada en la propia META.
2. **Anotar:** el exceso de cada fichero (21: recorte fuerte; 17: aparato repetido tras la firma; 20: apéndice duplicado tras la nota del corte; 13, 12 y 22: recortes menores o mínimos).
3. **Reinterpretar:** lo repetido no es «paja» genérica: son casos y lentes con el mismo cierre, notas de ficha que duplican el cuerpo, preguntas frecuentes que reexplican el cuerpo y notas finales que resumen lo ya resumido. Cada bloque repetido se conserva una vez, en breve y declarado.
4. **Analizar:** se separó lo que solo aparece una vez en cada pieza (fichas con versión, fecha y licencia; decisiones; huecos) de lo que aparece dos o más veces; solo lo segundo se condensó, y todo texto nuevo se limita a frases ya presentes en la propia pieza.
5. **Verificar:** `wc -m` y validador (`archivo --minimo 0 --maximo 48000`) por fichero en verde, barrido de duplicadas y erratas, y confirmación de que firma, mapa (5–12 secciones), «En una página», FAQ (6–12), meme y remate siguen presentes (molde en verde).
6. **Universalizar:** antes de recortar una variante de plataforma, mide, localiza lo repetido de verdad (no lo sustantivo), condénsalo una sola vez y decláralo dentro de la propia pieza; deja el desarrollo completo en la variante íntegra.
7. **Explicar con Feynman:** explicación simple y ejemplo de la carta resumida arriba; huecos nombrados.
8. **Archivar:** un único commit local en `main` con las seis META y este informe, sin push, a la espera de la reverificación y el push de Jarvis.

### Regla universal aprendida

Un límite de plataforma se cumple quitando repeticiones declaradas, no contenido único: si una idea ya está dicha en el cuerpo, la ficha la resume en una línea; si doce casos comparten tres párrafos, se imprime el párrafo una vez y se conserva lo propio de cada caso. La regla deja de valer cuando el recorte exige inventar un resumen con datos nuevos o borrar secciones del mapa: ahí manda la variante íntegra.

## Tabla por fichero: antes → después, qué se condensó y qué se preservó

Tope aplicado en toda la tabla: `wc -m` ≤ 48.000 y validador con `archivo --minimo 0 --maximo 48000` en verde.

| Fichero META | `wc -m` antes | `wc -m` después | Qué se condensó (declarado en la propia META) | Qué se preservó |
|---|---:|---:|---|---|
| `publicaciones/21-respaldo-bovedas-y-archivos-android-META.md` | 66.693 | 47.953 | Las 26 fichas se acortan a nombre, estrellas, versión con fecha, push, licencia y advertencia principal, sin la descripción citada ni la nota larga que repetía el cuerpo; párrafos del cuerpo y respuestas FAQ que repetían fichas o preguntas se condensan a su núcleo (analogía inicial, confusiones que duplican la FAQ, flujos y niveles ya descritos en las fichas). Declarado en la nota de cabecera de «Adaptación para Meta». | Mapa completo, cinco capas, las 26 fichas con versión/estado/licencia, plan de ocho pasos, veredicto, huecos, vigencia, 12 FAQ, firma, meme y remate. |
| `publicaciones/17-shinku-anizen-y-nox-META.md` | 61.622 | 46.379 | Tras la firma, los 12 casos de evaluación y las 8 lentes de decisión repetían tres y dos párrafos idénticos: se conserva el párrafo propio de cada caso/lente y una sola nota común de registro y de comparación. Se retira además la única estrella suelta («Las cifras ★…» → «Las cifras de estrellas…»), sin ficha con URL en Meta. Declarado en párrafo nuevo de cabecera. | Mapa, las tres fichas (ShinKu, AniZen, Project Nox) con versión, fecha y licencia, comparativa, tutorial en cuatro capas, cuaderno de diez decisiones, veredicto, huecos, vigencia, 12 FAQ, meme antes de la firma y remate después. |
| `publicaciones/20-procedencia-paquetes-android-META.md` | 49.721 | 47.780 | Las doce notas del apéndice posterior a la nota del corte se conservan en una o dos frases por título, porque repetían el cuerpo de la guía. Declarado en la nota de cabecera de «Adaptación para Meta». | Mapa del flujo, proyectos con fechas y licencias verificadas, decisión paso a paso, veredicto, huecos, vigencia, 12 FAQ, firma, meme y remate (dentro de la sección de enlaces, sin URLs). |
| `publicaciones/13-extensiones-y-fuentes-META.md` | 49.243 | 47.968 | Recorte mínimo declarado en la nota de recorte ya existente: se condensa la «Nota final de la serie» (parte 214) por repetir sus cinco mandamientos, se resumen en una frase las notas cruzadas sobre lector/extensión repetidas entre partes, las «Preguntas del susto» (parte 217) y el cierre de la parte 233. | Todas las partes 210–233 presentes en la META, omitida solo la 234 ya declarada antes de esta corrección; mapa, «En una página», FAQ, firma, meme y remate. |
| `publicaciones/12-tu-biblioteca-META.md` | 48.063 | 47.805 | Recorte mínimo declarado en su nota de recorte: se condensa la «Nota final de la serie» (parte 214) por repetir sus cinco mandamientos (mismo texto que en la 13). | Partes presentes en la META, omitidas solo las 216–217 ya declaradas antes de esta corrección; mapa, «En una página», FAQ, firma, meme y remate. |
| `publicaciones/22-genealogia-lectores-manga-comic-anime-novela-META.md` | 48.960 | 47.854 | Se condensan algunos párrafos de método, de «lo que se probó» y de preguntas frecuentes que repetían las fichas. Declarado en el párrafo de cabecera de «Adaptación para Meta». Sin URLs, como ya estaba. | Mapa, siete familias, 45 fichas con versión, fecha, estado y licencia, tabla de familias, plan de migración, veredicto, huecos, vigencia, 12 FAQ, firma, meme y remate. |

## Salidas literales del validador (`archivo --minimo 0 --maximo 48000`)

Ejecutadas en la pasada final, tras la última condensación de cada fichero:

```text
12-tu-biblioteca-META.md: 47805 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
13-extensiones-y-fuentes-META.md: 47968 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
17-shinku-anizen-y-nox-META.md: 46379 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
20-procedencia-paquetes-android-META.md: 47780 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
21-respaldo-bovedas-y-archivos-android-META.md: 47953 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
22-genealogia-lectores-manga-comic-anime-novela-META.md: 47854 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
```

## Confirmación de alcance

- Solo han cambiado las seis META de la tabla. Las ediciones públicas, las PRIVADAS, las demás META bajo el límite y los informes cerrados no se han tocado: `git status --short` antes del commit lista únicamente las seis rutas META, y el commit contiene solo esas seis más este informe.
- Ninguna afirmación nueva se ha introducido en las META: todo texto añadido (notas de condensación y notas comunes) resume material ya presente en la propia pieza o en su edición pública/privada; lo condensado y no presente en la pública no se ha añadido.
- En las seis META: 0 URLs, 0 símbolos `★`, firma exacta presente una vez, meme antes de la firma y remate después; mapa de 5–12 secciones, «En una página» y FAQ de 6–12 preguntas verificados por el validador en verde.
- Entrega: un único commit local con los seis META y este informe, **sin push**. Queda pendiente la reverificación de límites y validador por Jarvis y el push a GitHub y GitLab.

## Límites y estado de trabajo

Análisis documental sobre el texto ya verificado al corte de cada pieza (31 de diciembre de 2026 en las piezas 17, 20, 21 y 22; fechas propias de las piezas 12 y 13). Esta corrección no re-consultó repositorios ni instaló, compiló o ejecutó aplicación alguna, y no implementa mecanismo alguno de vigilancia futura.
