# La Bandita 27 · Respaldos entre apps: formatos y trampas

*Tu biblioteca, tu historial y tus marcadores son TUYOS. Un respaldo es la prueba. Esta parte enseña los formatos, cómo moverlos entre apps y las trampas que borran años de lectura.*

---

## 1 · La idea, con Feynman

Un respaldo es una fotocopia de tu biblioteca guardada fuera de la app. Si la app se rompe, se abandona o cambias de teléfono, la fotocopia te devuelve lo vivido.
La trampa: una fotocopia que nunca probaste a restaurar no es una copia: es una esperanza.

---

## 2 · Los formatos que te encontrarás

| Formato | De dónde sale | Qué lleva |
|---|---|---|
| `.tachibk` / protobuf | Mihon, ShinKu, kisari y familia Tachiyomi | biblioteca, historial, marcadores, categorías |
| `.bk.zip` / JSON | Kototoro, Usagi, Kotatsu (según versión) | similar, con estructura propia |
| `.json` de extensión | algunos lectores | fuentes y ajustes |
| `.cb` / carpeta de capítulos | descargas | el contenido descargado, no la biblioteca |
| JAR | extensiones | **no es respaldo**: es código de terceros |

La regla: **el respaldo es de la app que lo creó**. Que otra lo lea es una compatibilidad a verificar, no un derecho.

---

## 3 · Cómo se hace bien

1. **En la app vieja**: Ajustes → Datos y almacenamiento → Crear respaldo. Guárdalo fuera del teléfono (nube o PC).
2. **Comprueba el tamaño**: un respaldo de 0 KB no es un respaldo.
3. **En la app nueva**: importa y **verifica**: ¿cuántas series? ¿cuántos capítulos leídos? ¿los marcadores?
4. **Solo entonces** borra la vieja (o conserva el APK).

**El paso 3 es el que casi nadie hace, y es el único que prueba algo.**

---

## 4 · Las trampas

- **Confiar en que se puede importar en cualquier app**: el `applicationId` y los modelos cambian; una app puede rechazarlo o leerlo a medias.
- **Actualizar la app antes del respaldo**: si la actualización migra la base de datos y algo falla, el respaldo viejo es tu red.
- **Guardar el respaldo en la misma carpeta que la app**: se borra con ella. Fuera.
- **No versionar**: ten el respaldo de hoy y el de la semana pasada: el de hoy puede estar corrupto.
- **Respaldar solo al final**: un respaldo por semana vale más que uno por año.

---

## 5 · Migrar entre dos forks

- Los forks a veces comparten formato (todos los de la familia Tachiyomi sí).
- Otras veces cambian campos: la pérdida se declara antes de importar (qué se importa y qué se pierde).
- Algunos usan otro `applicationId` para convivir: se pueden tener las dos instaladas y probar.

**Orden seguro:** respaldo en la vieja → instalar la nueva al lado → importar → verificar → solo entonces desinstalar la vieja.

---

## 6 · En esta casa (medido)

- Uno de los issues propios de AniZen (#97) pide exactamente esto a nivel de código: leer el protobuf en streaming y validarlo antes de importar (preflight), porque el respaldo entero en memoria causa OOM en teléfonos de 512 MB de heap.
- El proyecto documenta que el respaldo grande puede matar la app al validarlo (`ProtobufDecoder.populateCache`): se reporta con stack trace, no con «no funciona».

---

## 7 · Ejercicio de hoy

1. Haz un respaldo de tu lector principal. Tamaño: ______ MB.
2. Instálalo en una app compatible (o en el mismo teléfono otra vez). ¿Cuántas series aparecieron? ______
3. ¿Coincide con la app original? Sí / No / Parcial.

Si coincide, duerme tranquilo. Si no, acabas de descubrir por qué se prueba antes de confiar.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
