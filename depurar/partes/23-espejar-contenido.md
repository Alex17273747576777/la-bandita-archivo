# La Bandita 23 · Espejar contenido: copia propia sin perder el origen

*Tener una copia para consultar offline es legítimo. Lo que la hace buena (o mala) es que conserve el origen: quién lo hizo, de dónde salió y de qué fecha.*

---

## 1 · La idea, con Feynman

Espejar es como fotografiar una pintura para llevarla contigo: si tu foto dice «Rembrandt, 1642, Museo X» al pie, sirve para estudiar; si alguien recorta el pie y firma con su nombre, la copia se convierte en un plagio aunque los píxeles sean los mismos.
La copia no es el problema. El origen perdido, sí.

---

## 2 · Qué es un espejo (y qué no)

| Es | No es |
|---|---|
| Una copia **con enlace al original** | Un nuevo original |
| Con **fecha** del clon y proceso de actualización | Una foto que envejece sin decirlo |
| Con la **licencia** del original respetada | Código ajeno con tu nombre encima |
| Para **consultar offline** o analizar | Para hacerte pasar por el autor |

**La regla de oro:** el espejo siempre tiene un `README` que dice: «esto es un clon de [URL original], clonado el [fecha], se actualiza con `git pull`, licencia [la suya]».

---

## 3 · Cómo se espeja bien (paso a paso)

1. **Mira la licencia del original.** ¿Permite copiar y redistribuir? Si no hay licencia: solo consultar, no espejar.
2. **Clona con remoto**, no como foto:
   ```bash
   git clone --depth 1 https://github.com/original/proyecto.git
   cd proyecto
   git remote add upstream https://github.com/original/proyecto.git
   ```
3. **Añade tu README de espejo** (origen, fecha, licencia, proceso).
4. **Publica en tu forja** (GitHub/GitLab/Codeberg) con el mismo nombre + «-espejo» si quieres claridad.
5. **Actualiza** periódicamente: `git pull upstream main`.
6. **Nunca** aceptes cambios del espejo como si fueran del original: los del original van al original.

---

## 4 · Las trampas

- **Espejo sin remoto**: se queda viejo al día siguiente y nadie lo sabe.
- **Espejo con licencia cambiada**: viola el permiso del autor.
- **Espejo que se presenta como el original**: confunde a la comunidad y al buscador.
- **Espejar repos ajenos sin permiso**: aunque la licencia lo permita, la cortesía y la marca importan; si es para analizar, se hace local (clon de trabajo) y no se publica.
- **Guardar secretos en el espejo**: un clon puede llevar tokens en ficheros de configuración: se revisan antes de publicar.

---

## 5 · En esta casa (medido)

- El sistema de espejos de estado (`espejo.py`) guarda 13 repos como **manifiesto** (HEAD, issues, releases, historial JSONL), no como copia de código: pesa 10 KB, no 2,8 GB. El código pesa y se clona aparte, podado, cuando se va a leer.
- Cada repo del espejo lleva `leidoEn` (fecha de lectura) y un repo que falla se marca `parcial`, conservando su último estado bueno.
- Un clon incompleto (78 MB de 267) se detectó comparando con la API y se volvió a bajar entero. El origen no se da por copiado hasta que el árbol coincide.

---

## 6 · Ejercicio de hoy

Elige un proyecto que quieras leer offline:
1. Su licencia: ______
2. ¿Permite copia? ______
3. Clonado el: ______
4. Tu README de espejo dice el origen: sí / no

Con las cuatro respuestas, tu copia conserva el origen.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
