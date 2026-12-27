# La Bandita 32 · Actualizar sin perder la biblioteca

*Actualizar debería ser aburrido. Cuando deja de serlo (desaparecen series, se cierra la app, cambia tu historial) casi siempre hay una causa concreta y una forma de protegerse.*

---

## 1 · La idea, con Feynman

Actualizar una app es cambiar el motor del coche con el coche en marcha: normalmente va bien, pero si algo falla, quieres tener el coche viejo listo para volver.
El respaldo es el coche viejo. Sin él, no hay vuelta atrás.

---

## 2 · La regla de oro

> **Respaldo → actualizar → verificar → (si falla) restaurar.**

En ese orden, siempre. El paso que se salta casi todo el mundo es «verificar»: abrir la biblioteca y contar.

---

## 3 · Qué puede salir mal (y por qué)

| Síntoma | Causa típica |
|---|---|
| La app se cierra al abrir | bug de la versión nueva o migración de base de datos fallida |
| Desaparecen series | cambio en el formato de la biblioteca o fusión de duplicados |
| Historía perdida | migración de campos |
| Descargas corruptas | se borraron al desinstalar |
| «Firma distinta» | instalaste de otra tienda/fork |

Ninguna de estas es «mala suerte»: tienen nombre.

---

## 4 · Cómo se actualiza bien

1. Respaldo completo (ver parte 27) y copia del APK actual.
2. Actualiza desde la **misma** tienda/firma.
3. Abre la app y **cuenta**: series en biblioteca, capítulos leídos en una serie al azar.
4. Usa el respaldo si algo no cuadra: desinstalar e instalar el APK viejo + restaurar.
5. Reporta el fallo con versión vieja → nueva y lo que desapareció.

---

## 5 · Las trampas

- **Actualizar «en automático»** sin respaldo: cómodo hasta que falla.
- **Actualizar con 0% de batería**: en migraciones largas, riesgo de base a medias.
- **Mezclar tiendas**: Play + APK de otro sitio = firma distinta.
- **Borrar el APK viejo**: sin él no puedes volver a la versión que funcionaba.
- **Actualizar una app en beta sin leer qué cambia**: las notas existen por algo.

---

## 6 · En esta casa (medido)

- los issues propios de AniZen, ShinKu y kisara sobre actualizaciones de extensiones existen porque el problema es real: actualizar cientos a la vez congela la app si no hay límite de concurrencia (#122), y una extensión recién actualizada sigue diciendo «actualizar» (#116).
- La regla de la casa para reportar: versión, pasos, error literal, captura, y lo que sí y no se pudo verificar.

---

## 7 · Ejercicio de hoy

Antes de tu próxima actualización:
1. Respaldo hecho: sí / no
2. APK viejo guardado: sí / no
3. Series en biblioteca ahora: ______
4. Tras actualizar, series: ______

Si 3 y 4 coinciden, todo bien. Si no, ya tienes respaldo y número para reportar.
