# La Bandita 53 · Qué es un servidor (y por qué a veces se cae)

*«El servidor está caído» se dice mucho y se entiende poco. Un servidor es un ordenador que atiende peticiones; caerse puede significar diez cosas distintas.*

---

## 1 · La idea, con Feynman

Un servidor es el cocinero de un restaurante enorme: recibe pedidos de muchos clientes a la vez, los prepara, y devuelve platos. Si se llena de pedidos, la cola crece; si se cae la nevera, no cocina.
Tu teléfono es el cliente: pide. El servidor responde.

---

## 2 · Qué hace un servidor

- Escucha en una dirección (y un puerto).
- Recibe peticiones (las APIs de la parte 51).
- Procesa (consulta una base de datos, genera una imagen…).
- Responde (datos o un código de error).

## 3 · Por qué «se cae» (las causas reales)

| Causa | Qué se ve | Qué significa |
|---|---|---|
| Se acabó la memoria | 500 / 502 / timeouts | demasiados pedidos a la vez |
| Disco lleno | errores al escribir | logs o caché sin límite |
| Base de datos lenta | respuestas lentas | muchas consultas pesadas |
| Despliegue roto | 502 justo tras una versión | el código nuevo falló |
| Red / DNS | no conecta | el nombre no resuelve |
| Proveedor caído | todo falla a la vez | no es tu culpa |
| Rate limit | 429 | pediste demasiado |
| Ataque (DDoS) | lentitud global | tráfico malicioso |

«Se cayó» sin más no es diagnóstico: cada fila se comprueba distinto.

## 4 · Qué puedes hacer tú (cliente)

1. Comprobar si es tu red (otra web, otra conexión).
2. Mirar su página de estado o su repo (issues de caída).
3. Reintentar con calma (no en bucle).
4. Si usas API: respetar el límite, guardar la respuesta.
5. Reportar con: hora, código, mensaje literal, y qué hacías.

## 5 · Las trampas

- **Culpar a la app de lo que es la red del servidor.**
- **Reintentar 100 veces**: empeora la caída.
- **Suponer que una caída es permanente**: casi siempre vuelve.
- **Confundir «mi cuenta» con «el servidor»**: un error 403 no es caída.
- **No guardar tus datos**: si todo vive en el servidor, una caída te deja fuera.

## 6 · En esta casa (medido)

- el espejo guarda el código HTTP de cada repo: un 404 se marca `parcial` y conserva el último estado bueno (el servidor falló, no nuestros datos).
- la descarga de la-bandita se truncó (un servidor cortando a medio camino) y se detectó comparando tamaños: no se dio por buena.
- el contenedor local es también un «servidor» de mentira: si el daemon de Gradle no arranca, es un servidor caído por memoria.

## 7 · Ejercicio de hoy

La próxima vez que algo «no cargue»:
1. Código o mensaje literal: ______
2. ¿Tu red u otra? ______
3. ¿Falla una cosa o todas? ______

Con esas tres líneas ya puedes distinguir red, servidor y app.
