# La Bandita 82 · El cajón ordenado: clasificar tus apps de Shizuku por pisos

*Cuando tienes más de tres apps que piden Shizuku, el problema deja de ser instalarlas y pasa a ser saber cuál hace qué. Esto propone un cajón por pisos, de lo inofensivo a lo delicado.*

---

## 1 · La idea, con Feynman

El permiso de Shizuku es una sola llave, pero cada app la usa para una cosa distinta: unas ordenan, otras congelan, otras desinstalan. Si todas están en el mismo cajón, un día coges la del piso peligroso creyendo que era la del piso seguro.

La regla del taller: **un piso, una clase de tarea; lo delicado, arriba y con etiqueta**.

---

## 2 · Los pisos (de menos a más delicado)

### Piso 1 · Leer (inofensivo)
Apps que solo **miran**: listan paquetes, permisos, versiones, estado del sistema.
Comandos típicos que pueden usar: `pm list packages`, `dumpsys`, `getprop`.
Riesgo: casi ninguno (leer no rompe).

### Piso 2 · Ordenar (reversible)
Apps que **cambian cosas que se deshacen solas** o con un toque: congelar/descongelar una app, limpiar caché, ajustar densidad, activar un permiso puntual.
Comandos: `pm disable-user`, `pm enable`, `pm trim-caches`, `settings put`.
Riesgo: bajo si sabes deshacerlo. Apunta lo que cambias.

### Piso 3 · Cambiar el sistema (con cuidado)
Apps que tocan **ajustes del sistema o de identidad**: propiedades `ro.*` de identidad, escalas de animación, DNS privado.
Comandos: `setprop`, `settings put global`.
Riesgo: medio. Las propiedades de identidad se restauran al reiniciar casi siempre; los ajustes persisten.

### Piso 4 · Desinstalar / modificar apps (delicado)
Apps que **quitan o modifican** otras apps: desinstalar para el usuario, deshabilitar de raíz.
Comandos: `pm uninstall -k --user 0`, `pm disable`.
Riesgo: alto para el teléfono si quitas algo del sistema. Antes: respaldo y saber reinstalar (`cmd package install-existing`).

### Piso 5 · Permisos y seguridad (máximo)
Apps que gestionan **otros permisos o el dispositivo entero**: Device Owner (Dhizuku), gestores de permisos, firewalls.
Riesgo: máximo. Aquí se lee quién lo hizo antes de instalar.

---

## 3 · La tabla de decisión

| Pregunta | Si sí | Piso |
|---|---|---|
| ¿Solo lee? | | 1 |
| ¿Se deshace fácil? | | 2 |
| ¿Cambia un ajuste del sistema? | | 3 |
| ¿Quita o modifica apps? | | 4 |
| ¿Otorga permisos o gobierna el dispositivo? | | 5 |

## 4 · Las trampas

- Una app puede hacer varias cosas: si es del piso 4, va al piso 4 aunque también liste (el más alto manda).
- «Solo mirar» puede escribir si el botón está ahí: prueba primero con una app tuya.
- Actualizar una app puede subirle los permisos: revisa después de cada actualización.
- Tener dos apps que hacen lo mismo en pisos distintos: elige una.

## 5 · En esta casa (medido)

- Shizuku presta `adb shell`: lo que puede el shell (leer, `pm disable-user`, `settings`) y lo que no (`/system`, kernel) está tabulado con evidencia en el taller.
- La regla: sin vía = rojo; un botón que dice «aplicado» sin aplicar es el peor fallo posible.
- Dhizuku (Device Owner) es una llave distinta: su piso es el 5 aunque no sea Shizuku.

## 6 · Ejercicio de hoy

Haz tu índice: escribe tus apps que usan Shizuku y ponle piso a cada una:
1. ______ → piso ___
2. ______ → piso ___
3. ______ → piso ___
Si alguna está en el piso 4 o 5 y no sabes qué hace exactamente: desinstálala hoy.
