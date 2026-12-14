# Guía de La Bandita · Cómo funciona tu app de manga/anime por dentro

*Sin tecnicismos: lo que de verdad pasa cuando entras, lees, actualizas o cambias de app.*

---

## 1 · Las piezas de una app de lectura

- **La app**: la pantalla que usas (biblioteca, lector, ajustes).
- **Las fuentes o extensiones**: los «canales» de donde salen los mangas o animes. Cada sitio
  (o grupo de sitios) es una extensión. Sin extensiones no hay contenido: la app está vacía.
- **El repositorio de extensiones**: la dirección de donde la app descarga la lista de
  extensiones, como un catálogo. Si ese catálogo está caído, la app dice «error de extensión».
- **Tu biblioteca**: lo que sigues. Vive en **tu teléfono**, no en el servidor.
- **El rastreador** (opcional): AniList, MAL, Shikimori… el sitio donde llevas tu progreso.

**Con Feynman:** la app es el televisor; las extensiones, los canales; el repositorio, la guía
de canales; tu biblioteca, los favoritos apuntados en un cuaderno que es tuyo.

---

## 2 · Por qué a veces falla una extensión

Casi siempre una de estas cuatro, en este orden de frecuencia:

1. **El sitio de origen cambió** su página → la extensión deja de leer. Se arregla en la
   extensión, no en la app.
2. **El repositorio está caído o cambió de dirección** → actualiza la lista y reintenta.
3. **La extensión está vieja** → actualízala desde la app.
4. **Tu app es muy nueva o muy vieja** para esa extensión → revisa compatibilidad.

**Qué haces tú (la bandita):** actualizar extensiones, actualizar la lista del repositorio y
reabrir. **Qué se reporta (nosotros):** con captura, versión de la app y extensión, el sitio y
lo que dijiste ver. Sin eso, el mantenedor no puede reproducirlo.

---

## 3 · Tu biblioteca es tuya: respaldo antes de cambiar de app

Tu biblioteca, historial y marcadores viven en el teléfono. Si desinstalas sin copia, se van.

- **Antes de cambiar de app** (o de un fork a otro): busca Ajustes → Datos y almacenamiento →
  **Crear respaldo** y guárdalo en un sitio que puedas encontrar después.
- **El respaldo de una app no siempre sirve en otra**: si el paquete (`applicationId`) cambia,
  puede que la otra app no lo lea. Se prueban antes en la app destino.
- **Los dos formatos más comunes**: `.tachibk`/protobuf (Mihon y familia) y `.json`/zip de
  Kototoro/Usagi. Muchas apps leen los dos; otras solo el suyo.

**Regla de oro:** no borres la app vieja hasta que la nueva te muestre la biblioteca restaurada.

---

## 4 · «Ocultar en biblioteca» y los duplicados

- **Ocultar en biblioteca**: no borra nada; solo esconde entradas del catálogo que ya tienes.
  A veces se aplica en una pantalla y no en otra: es un fallo conocido y se reporta.
- **Duplicados**: la misma obra puede aparecer dos veces si tu fuente lista dos entradas
  (misma serie con nombre distinto, o dos extensiones con el mismo nombre).
- **Fusionar duplicados**: junta las dos entradas en una sola, sin perder capítulos ni
  marcadores. Hazlo con calma y mira antes qué se va a fusionar: una fusión equivocada
  junta dos obras distintas.
- **La detección automática a veces se equivoca**: por ejemplo, si compara por «el título
  contiene al otro», confunde *Naruto* con *Naruto: Boruto*. Es mejor que la app te pregunte
  antes de fusionar.

---

## 5 · Actualizar sin que el teléfono se ahogue

- Actualiza pocas extensiones a la vez si tu teléfono es modesto: cada actualización descarga, verifica y
  reinstala.
- Si la pantalla se congela al actualizar todo, es un fallo real de la app (se hace en el hilo
  principal): se reporta con la versión.
- Los teléfonos con poca memoria cierran la app en segundo plano: hazlo con la pantalla abierta.

---

## 6 · Cuando cambias de una app a un fork

Un *fork* es una copia mejorada de una app por otros desarrolladores.

- Puede tener otro nombre y otro icono (para no confundir).
- Puede usar **otro `applicationId`** para poder instalarse al lado de la original.
- Tus datos **no se comparten automáticamente**: cada app tiene su carpeta.
- El fork puede quedarse atrás: mira si tiene commits recientes antes de mudarte.

**Cómo lo compruebas:** en Ajustes → Acerca de, mira el número de versión y el nombre del paquete.

---

## 7 · Qué significa «inestable» (y por qué no es lo mismo que «mala»)

Una app puede ser inestable por una causa concreta que se mide, no por gusto:

- **Minificación agresiva** (R8/proguard) que rompe la carga de extensiones o la parte nativa.
- **Poca memoria** del teléfono cuando la app pide más de lo que hay.
- **Extensiones viejas**.
- **Una función nueva a medio hacer**.

**Ejemplo medido:** un fork documentó que en su versión Alpha todo funcionaba, y en Beta/Estable se rompía la carga de extensiones por R8. No era «mala app»: era una causa con nombre. Se reporta con esa causa, no con «no funciona».

---

## 8 · Las tres cosas que siempre puedes hacer tú

1. **Respaldo antes de tocar nada.**
2. **Una cosa a la vez** (una actualización, un cambio, y probar).
3. **Reportar con datos**: versión, pasos, error literal, captura.

Con esas tres, ayudarás más que mil comentarios de «no me funciona».

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
