# La Bandita 231 · Resumen: el mapa de las extensiones en una página

*Todo lo del taller de extensiones, condensado para releer en cinco minutos.*

---

## 1 · Lo esencial

- La app es el lector; las extensiones son las fuentes; el índice es el catálogo.
- Una extensión pide, lee y devuelve: si el sitio cambia, se rompe.
- Una API congelada permite que las viejas sigan funcionando.

## 2 · Los seis problemas y su respuesta

| Problema | Respuesta |
|---|---|
| Fuente no carga | ¿sitio vivo? ¿extensión actualizada? ¿índice correcto? |
| Extensión pide actualizar siempre | mismo repo, firma, versión |
| App congela al actualizar | actualiza pocas, pantalla abierta, reporta |
| Extensión duplicada | una fila por paquete |
| Extensión desconocida | repo, firma, permisos, código |
| Sitio caído | espera o cambia de fuente |

## 3 · Las reglas de la casa

- No se saltan captchas.
- Se respeta el sitio (ritmo, robots).
- Se reporta en el repo de la extensión.
- Se mide antes de opinar.
- Se declara lo que no se pudo.

## 4 · La tabla de seguridad

| Instalar de… | Riesgo |
|---|---|
| repo oficial | bajo |
| repo comunitario conocido | medio |
| APK suelto de Telegram | alto |
| extensión «premium gratis» | alto |

## 5 · El resumen del resumen

La extensión es código de terceros con acceso a tu red y a tus datos de lectura: instala pocas, de sitios conocidos, y revoca las que no uses.

## 6 · En esta casa (medido)

- Tres índices del ecosistema respondieron hoy (200).
- Los issues propios de extensiones siguen abiertos con propuestas medidas.

## 7 · Ejercicio de hoy

Escribe tu propio resumen en tres líneas:
1. Lo que haré distinto con mis extensiones: ______
2. Lo que revisaré esta semana: ______
3. Lo que reportaré si vuelve a pasar: ______
