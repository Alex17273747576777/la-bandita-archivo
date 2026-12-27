# La Bandita 220 · Depurar una extensión: 403, captcha, cookies y Cloudflare

*La extensión pide, el sitio responde «no». Esto enseña a distinguir los «no» y qué se puede hacer honestamente.*

---

## 1 · Los códigos que verás

| Código | Significa | Qué se puede hacer |
|---|---|---|
| 403 | prohibido | User-Agent realista, cookies si el usuario las aporta |
| 404 | no existe | la URL cambió: mirar el sitio |
| 429 | demasiadas peticiones | bajar el ritmo (rate limit) |
| 503 | servicio no disponible | reintentar con espera |
| 200 pero vacío | el HTML cambió | revisar selectores |
| desafío intermedio | Cloudflare/captcha | **no saltarlo**: está prohibido |

## 2 · La regla de la casa

No se salta un captcha ni un desafío anti-bot. Si un sitio no quiere ser leído por una app, se respeta: se busca otra fuente o se lee en el navegador. Las extensiones legítimas usan las APIs o el contenido que el sitio ofrece.

## 3 · Qué sí se puede

- Respetar `robots.txt` y los términos.
- Poner un User-Agent que identifique (algunos proyectos lo hacen).
- Reutilizar las cookies que el propio usuario haya iniciado sesión (con su interfaz, no robadas).
- Caché local para no pedir dos veces lo mismo.
- Reintentos con espera creciente ante 429/503.

## 4 · Depurar con datos

```bash
curl -sI -A "Mozilla/5.0" "https://sitio.example/serie/1" | head -3
curl -s "https://sitio.example/serie/1" | grep -o "<h1[^>]*>[^<]*" | head -2
```

Compara con lo que ve el navegador (misma página, mismo HTML). Si difieren: el sitio detecta el User-Agent, o pide cookies, o sirve otro HTML.

## 5 · Las trampas

- Culpar a la app de un 403 del sitio.
- Meter un captcha «resuelto» a mano en el código.
- Reintentar 100 veces un 429 (empeora).
- Suponer que el HTML del navegador es el mismo que el de curl.

## 6 · En esta casa (medido)

- Un enlace de autor dio 404 y otro 451 (legal): se distinguieron, no se dijo «todos muertos».
- Un repo con 404 en el espejo se marcó `parcial` conservando el último estado bueno.
- El «http suelto» se corrigió en el validador: un falso positivo también se arregla.

## 7 · Ejercicio de hoy

Elige un sitio y comprueba con curl:
1. Código: ______ 2. ¿HTML igual al navegador? ______ 3. Qué difiere: ______
