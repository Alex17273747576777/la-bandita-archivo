# La Bandita 26 · Extensiones y repositorios: la parte que casi nadie explica

*La app es el motor; las extensiones son el combustible. Sin ellas no hay manga ni anime. Esto explica qué son, cómo se configuran y por qué a veces «desaparecen» los capítulos.*

---

## 1 · La idea, con Feynman

Una extensión es un enchufe: la app tiene la toma, y la extensión conecta con un sitio concreto (una página de manga o anime).
El repositorio es la caja de enchufes: la dirección de donde la app descarga la lista de extensiones. Si la caja falla, no hay enchufes nuevos aunque el sitio esté vivo.

---

## 2 · Qué es cada cosa

- **Extensión**: un APK pequeño (o un JAR) que sabe leer un sitio. Tiene su nombre, su idioma y su versión.
- **Repositorio de extensiones**: un `index.min.json` (o `index.pb`) con la lista de extensiones y sus APKs. Es lo que se pega en la app.
- **Fuente**: ya instalada, aparece en el catálogo de fuentes.
- **Extensión maliciosa**: existe; por eso se instala solo de repositorios conocidos.

---

## 3 · Cómo se configura (sin romper nada)

1. Copia la dirección del repositorio (su `index.min.json` o la URL base).
2. En la app: Ajustes → Extensiones → Repositorios → Añadir.
3. Actualiza la lista.
4. Instala la extensión que quieras del sitio que uses.

**Si la lista no carga**: ¿la URL responde en un navegador? ¿es `https`? ¿el repo cambió de dominio? El error de la app suele ser el 404 del repo, no de la extensión.

---

## 4 · Por qué «desaparecen» los capítulos

Casi nunca es la app. Es una de estas:

1. El sitio cambió su web → la extensión dejó de leer (hay que actualizar la extensión).
2. La extensión está vieja → actualizar.
3. El repo de extensiones se cayó → cambiar la lista.
4. El sitio bloqueó tu red/país → otra fuente.
5. La serie se movió de sitio → otra extensión.

**Diagnóstico honesto:** prueba el mismo título en otra extensión; si ahí está, el problema era la extensión, no la app.

---

## 5 · Actualizar en lote sin ahogar el teléfono

- Muchas actualizaciones a la vez descargan y reinstalan: en teléfonos modestos se nota.
- Actualiza de pocas en pocas si va lento, con la pantalla abierta.
- Si la app se congela al actualizar todo, es un fallo real de ella (se hace en el hilo principal): se reporta con versión.

---

## 6 · Seguridad de extensiones (lo que sí se puede comprobar)

- ¿De un repositorio conocido? (el oficial del proyecto o uno documentado)
- ¿La firma del APK es estable entre versiones? (`apksigner verify --print-certs`)
- ¿Pide permisos raros? Una extensión solo debería necesitar internet.
- ¿Su código está en un repo público? Muchas lo están.

Una extensión es código de terceros corriendo en tu teléfono: trátala como cualquier app.

---

## 7 · En esta casa (medido)

- Los issues propios #111 y #123 de AniZen tratan exactamente esto: la misma extensión listada dos veces cuando dos repositorios llevan el mismo paquete con firmas distintas, y el catálogo con una fila por paquete como solución medida.
- ShinKu mantiene congelados los paquetes de la API de extensiones para que las extensiones viejas sigan funcionando: es una decisión de compatibilidad, no un descuido.

---

## 8 · Ejercicio de hoy

Abre la pantalla de extensiones de tu app y responde:
1. Repositorios configurados: ______
2. Extensiones instaladas: ______
3. Alguna sin actualizar: ______
4. Alguna caída (sin fuente hace días): ______

Con eso sabes si tu problema es la app, la extensión o el sitio.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
