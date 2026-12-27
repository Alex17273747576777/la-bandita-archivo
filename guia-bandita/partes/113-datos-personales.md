# La Bandita 113 · Datos personales: qué sale de tu teléfono y qué exige la ley

*Tu teléfono genera datos que salen hacia apps y servicios. Algunos son necesarios; otros, moneda. Esta parte explica qué sale, qué exige la ley y qué puedes hacer.*

---

## 1 · La idea, con Feynman

Dar un dato es como dejar una llave: una app de linterna no necesita la de tu casa. La pregunta no es «¿me importa?» sino «¿qué abre esta llave y quién la guarda?».

## 2 · Qué sale de un teléfono (habitualmente)

- Identificador de la app o del dispositivo (advertising ID).
- Tipo de teléfono, versión del sistema.
- Errores y uso (analytics).
- Datos que tú escribes (cuenta, comentarios, búsqueda).
- Ubicación (solo con permiso, y casi nunca hace falta).

## 3 · Lo que la ley exige (en general)

- **Consentimiento**: que aceptes o rechaces (RGPD en Europa, leyes locales en otros sitios).
- **Minimización**: que la app pida solo lo necesario.
- **Transparencia**: una política de privacidad legible.
- **Borrado**: que puedas pedir que se borren tus datos.
- **Seguridad**: que se guarden cifrados.

Cada país tiene su ley; la idea es la misma: tú decides.

## 4 · Qué mirar en una app

1. ¿Qué permisos pide? (Ajustes → Permisos)
2. ¿Tiene rastreadores? (en open source, `grep` del código)
3. ¿Funciona sin cuenta? (mejor)
4. ¿Puedes exportar y borrar tus datos?

## 5 · Las trampas

- «Iniciar sesión con Google» en una app que no lo necesita: otra cuenta más que te rastrea.
- Aceptar todo sin leer: el banner de cookies también es un aviso.
- Creer que «modo incógnito» de una app oculta de la red.
- Publicar capturas con tus datos.

## 6 · En esta casa (medido)

- AniZen: 18 permisos en su manifest (medido hoy), 0 secretos hardcodeados.
- Los tokens de la casa viven con permisos 600 y carpetas 700; nunca se imprimen.
- La política de Meta leída ayer: los datos de terceros no se reproducen en las piezas.

## 7 · Ejercicio de hoy

Revisa una app en 5 minutos:
1. Permisos: ______
2. Cuenta: sí/no
3. Exportar tus datos: sí/no
4. Borrar tu cuenta: sí/no
Con eso tienes el mapa de tus llaves.
