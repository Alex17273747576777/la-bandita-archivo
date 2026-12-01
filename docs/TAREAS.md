# TABLERO DE TAREAS

*Generado por `tools/tareas.py` el día que se corre. No se edita a mano: se vuelve a correr.*

**TL;DR —** 3 tareas abiertas en 15 piezas vivas, numeradas dentro de cada pieza, de 001 a 003. Numeración sin huecos ni repetidos dentro de cada pieza. El tablero se regenera con `make tareas` y la integración continua comprueba que no haya huecos.

## De dónde salen

Cada tarea vive en la pieza que la engendra, como una línea `#task NNN · texto`. Esa es la regla de la casa: **una tarea no se guarda en una lista aparte, se escribe dentro del documento que la justifica**, para que quien lea la pieza vea qué quedó pendiente y por qué. Este tablero no es la fuente: es la vista.

## Las tareas abiertas

| # | Tarea | Origen | Corte |
|---|---|---|---|
| 001 | remedir el 3 de diciembre de 2026 los repositorios de esta pieza que publican huella propia y decir cuántos siguen publicándola, con el mismo medidor y la hora del corte al lado. | es-dominicano · 03 | 2026-11-29 |
| 002 | comprobar el 7 de diciembre de 2026 si alguno de los repositorios de esta pieza cambió de licencia, dejó de tener entrega etiquetada o pasó a archivado, y publicar la lista de los que se movieron. | es-dominicano · 03 | 2026-11-29 |
| 003 | repetir con `coteja.py --pieza --medicion` el cotejo de las cifras de esta pieza contra su medición el día que la pieza se toque otra vez, y anotar en el acta cuántas cifras quedaron fuera. | es-dominicano · 03 | 2026-11-29 |

## Numeración: la regla y lo declarado

> Ninguna pieza fuera de la regla de numeración.

La numeración es **por pieza**, no global: cada pieza numera sus tareas desde 001 porque la compuerta de novedad (M28) las cuenta dentro de la pieza. Por eso la misma cifra puede aparecer en dos piezas distintas y no es un error: la tarea se identifica por su número **y** su pieza.

## Cómo se cierra una tarea

No se borra de aquí. Se cumple, y la pieza siguiente lo cuenta con su medición al lado. Cuando una tarea se cumple, su número deja de aparecer en las piezas nuevas y el tablero se encoge solo en la próxima corrida. Una tarea que llevas tres meses sin hacer no es una tarea: es una decisión que hay que tomar y decir en voz alta.

## Las comprobaciones que hace este programa

Las cuatro están en el código; ninguna se anuncia aquí sin estar escrita abajo.

1. **Sin huecos**: dentro de cada pieza la numeración sube de uno en uno; un salto se declara aquí y no se disimula.
2. **Sin textos contradictorios**: dentro de una misma pieza, un número no puede decir dos cosas distintas. Entre piezas distintas el mismo número sí puede repetirse con otro texto —la numeración es por pieza— y por eso la columna *Origen* de esta tabla, que sólo trae las dos primeras letras del fichero, no basta para distinguirlas: hace falta abrir la pieza.
3. **Tablero íntegro**: la tabla tiene cuatro columnas, ids de tres dígitos, ningún texto vacío y el TL;DR dice el mismo número de tareas que filas hay.
4. **Tablero al día**: con las piezas delante, las filas publicadas y las tareas cosechadas son las mismas, una por una.

*Y la que no se puede hacer aquí, dicha en voz alta: las piezas del ciclo vivo no están
versionadas en este repositorio, así que en un clon limpio —y en la integración continua—
las comprobaciones 1, 2 y 4 no tienen materia prima. Ahí corre la 3, y el informe de
`--revisar` declara lo que faltó en vez de dar un verde que no es.*

*La Bandita informa a partir de fuentes fechadas.*
