# La Bandita 189 · Notificaciones: por qué a veces no llegan

*«No me avisa» es de las quejas más comunes. Casi siempre es una capa encima de otra (permiso, ahorro, canal, app). Esto las separa.*

---

## 1 · La cadena de una notificación

1. La app quiere avisar.
2. Necesita permiso (`POST_NOTIFICATIONS` en Android 13+).
3. El sistema decide si la muestra (canal, prioridad, doze).
4. El fabricante puede filtrarla (ahorro agresivo).
5. La ves (o no).

Si falla cualquier eslabón, no llega. Se comprueba de abajo arriba:

## 2 · La lista de comprobación

- [ ] Permiso de notificaciones concedido (Ajustes → Apps → [app] → Notificaciones).
- [ ] El canal de la app no está silenciado (cada tipo tiene su canal).
- [ ] La app no está «restringida» por ahorro de batería.
- [ ] No está en modo «no molestar» o en un perfil de silencio.
- [ ] La app tiene trabajo en segundo plano permitido (parte 54).
- [ ] La app tiene la función activada (a veces es un ajuste dentro).

## 3 · Los canales (Android 8+)

Cada app separa sus avisos en canales (descargas, capítulos nuevos, errores). Se puede silenciar uno sin los demás: por eso «unas sí y otras no».

## 4 · En esta casa (medido)

- Los procesos de fondo no sobreviven entre turnos: la notificación de una tarea larga no garantiza el proceso.
- El workflow diario de GitHub Actions existe justo para funcionar sin que nadie esté delante.

## 5 · Ejercicio de hoy

Ajustes → Apps → tu lector → Notificaciones:
1. Permiso: ______ 2. Canales y su estado: ______ 3. Restricción de batería: ______
