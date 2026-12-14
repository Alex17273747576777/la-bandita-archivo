# La Bandita 29 · Privacidad en apps de lectura: qué datos salen de tu teléfono

*Una app de manga no necesita saber dónde vives. Esta parte enseña qué sale de tu teléfono, cómo verlo y qué hacer con cada permiso.*

---

## 1 · La idea, con Feynman

Tu teléfono es tu casa; cada permiso es una llave que entregas. Hay llaves razonables (la linterna necesita la luz) y llaves absurdas (la linterna pide tus contactos).
La pregunta útil nunca es «¿es segura esta app?» en abstracto, sino: **¿qué le estoy dejando ver y por qué?**

---

## 2 · Los datos que suelen salir (y por qué)

| Dato | Quién lo pide | ¿Tiene sentido? |
|---|---|---|
| Internet | casi todas | sí: carátulas, capítulos |
| Almacenamiento / medios | lectores | sí: tu biblioteca local |
| Notificaciones | apps de seguimiento | sí, opcional |
| Ubicación | casi ninguna en lectura | **no**: desconfía |
| Contactos / SMS / llamadas | ninguna de lectura | **no**: es bandera roja |
| Cuenta (Google/rastreador) | si conectas sincronización | opcional: decides tú |
| Analítica / anuncios | muchas | no es necesario para leer |

---

## 3 · Cómo lo compruebas tú

**En el teléfono:** Ajustes → Apps → [la app] → Permisos. Ahí ves lo que tiene, y puedes quitárselo.

**En el APK antes de instalar:**
```bash
aapt dump permissions app.apk
```

**En el código (si es open source):**
```bash
grep -rn "INTERNET\|ACCESS_FINE_LOCATION\|READ_CONTACTS" app/src/main/AndroidManifest.xml
```

---

## 4 · Qué hacer con cada permiso

- **Internet**: casi obligatorio para leer online. Si la app funciona offline y pide internet, ¿para qué? (puede ser para anuncios).
- **Ubicación**: niégala en apps de lectura. Si deja de funcionar sin ella, es un mal diseño que merece reporte.
- **Notificaciones**: opcional, útil para saber capítulos nuevos.
- **Contactos/SMS**: nunca.
- **Almacenamiento**: en Android moderno, se da acceso a una carpeta, no a todo.

---

## 5 · Lo que no se ve en el permiso

- **Analítica**: un SDK dentro de la app que manda eventos sin pedir permiso (con internet le basta).
- **Anuncios**: idem.
- **Cuenta de rastreo**: si conectas AniList, la app habla con AniList: es un tercero sabido, pero tercero al fin.

Por eso en apps open source se buscó en el código: `grep -rn "firebase\|analytics\|ads"`.

---

## 6 · Las trampas

- **«Tiene muchos permisos, pero es famosa»**: la fama no justifica permisos.
- **Dar todos los permisos «para que funcione»**: una app bien hecha funciona sin los que no necesita.
- **Modo incógnito de una app**: solo oculta de la app, no de la red (si la red ve la petición, la app no puede ocultarla).
- **VPN = privacidad mágica**: cambia quién ve la IP, no lo que mandas.

---

## 7 · En esta casa (medido)

- AniZen: 18 permisos en su manifest, 0 secretos hardcodeados (medido hoy en su clon). 18 es un número alto que merece revisión, no condena: se lee uno a uno.
- Los tokens de esta casa viven en ficheros `600` y carpetas `700`, y nunca se imprimen: la privacidad empieza por no filtrar lo propio.

---

## 8 · Ejercicio de hoy

Elige tu lector principal:
1. Permisos que tiene: ______
2. Permisos que no necesita: ______
3. Se los quitaste: sí / no
4. ¿Sigue funcionando? sí / no

Ese último dato es el más valioso: prueba si el permiso era necesario de verdad.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
