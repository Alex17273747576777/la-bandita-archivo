# La Bandita 63 · Formularios y datos: qué hace una app con lo que escribes

*Cuando rellenas un formulario (un issue, una búsqueda, un ajuste), algo guarda lo que escribes. Esta parte explica el viaje de un dato: de tu tecla a la base de datos, y a veces a internet.*

---

## 1 · La idea, con Feynman

Escribir en un formulario es como mandar una carta: la escribes (entrada), la metes en un sobre (validación), la envías (petición) y alguien la archiva (base de datos).
Si la carta va sin remitente (sin validar), el archivista no sabe qué hacer con ella. Si el buzón está lleno (sin espacio), se pierde.

---

## 2 · El viaje de un dato, paso a paso

1. **Escribes**: cada tecla llega a un campo en memoria.
2. **Se valida**: ¿número donde va número? ¿texto obligatorio? Aquí se evita el error antes de mandarlo.
3. **Se guarda o se envía**: a la base local (ajustes) o a un servidor (issue, comentario).
4. **Se confirma**: la app te dice si salió bien (o el código 200/400).
5. **Se puede borrar**: si el dato se queda para siempre, debes saberlo.

Ejemplo de un issue: escribes el título y el cuerpo → se valida (no vacío) → se manda a la API → responde con el número #75 → se guarda en GitHub.

## 3 · Validar no es molestar

Un formulario que valida te protege de:
- mandar algo incompleto (issue sin versión),
- un error tonto (fecha imposible),
- perder lo escrito (antes de enviar, avisa).

Un formulario que **no** valida produce issues que nadie puede reproducir (la casa lo vio: se cierra lo que no sigue la guía).

## 4 · Qué pasa con tus datos

- En el teléfono: la app los guarda en su carpeta (privada) o en preferencias.
- En el servidor: si los envías, quedan allá (público si es un issue).
- En caché: partes pueden quedarse (borrar caché los quita; borrar datos borra todo).

La regla de oro que ya conoces: nunca pongas tokens, contraseñas ni datos personales en un formulario público.

## 5 · Las trampas

- **Formularios que pierden lo escrito** al girar la pantalla (se tiene que guardar el estado).
- **Validación que se salta** con campos raros (emoji, espacios, texto pegado).
- **Doble envío**: pulsar dos veces y crear dos issues (se bloquea el botón).
- **Campos ocultos** que mandan datos sin que lo sepas.
- **«Guardado» que no guardó**: el clásico botón que dice hecho sin escribir nada (la casa prefiere un error rojo y honesto).

## 6 · En esta casa (medido)

- La API de GitHub devolvió el issue #75 creado y leído de vuelta: el formulario (título+cuerpo) viajó y se archivó (número, estado, autor, 3.374 caracteres).
- El acta de la casa se recontó (62 entradas): un documento que se valida a sí mismo.
- Un formulario sin validar produjo una vez un título de prueba en un issue público: no se puede borrar, se corrigió en el cuerpo (lección anotada).

## 7 · Ejercicio de hoy

Piensa en el último formulario que rellenaste (un issue, una búsqueda, un ajuste):
1. ¿Validaba mientras escribías? ______
2. ¿Guardó lo escrito al salir? ______
3. ¿Dónde quedó el dato? ______

La 3 es la que más importa: si no sabes dónde quedó, no sabes si puedes borrarlo.
