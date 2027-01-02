# La Bandita 61 · La red en cuatro palabras: IP, DNS, puerto, protocolo

*Cuando una app «no conecta» hay cuatro sospechosos. Conocerlos convierte el «no funciona» en un diagnóstico.*

---

## 1 · La idea, con Feynman

Conectar es como mandar una carta:
- **IP** = la dirección de la casa.
- **DNS** = la guía telefónica que traduce «anizen.app» a una dirección.
- **Puerto** = el número de la puerta (443 suele ser HTTPS).
- **Protocolo** = el idioma de la carta (HTTP, WebSocket…).

Si falla algo, falla una de las cuatro.

---

## 2 · La tabla de diagnóstico

| Qué ves | Sospechoso | Cómo comprobar |
|---|---|---|
| «No hay conexión» | tu red / datos | abre otra web |
| «No se pudo resolver» | DNS | `ping 1.1.1.1` (si va, es DNS) |
| «Timeout» | servidor lento o bloqueado | otra red; su página de estado |
| «Connection refused» | puerto cerrado | el servicio no escucha ahí |
| 403/401 | credenciales | tu token/cuenta |
| 429 | demasiadas peticiones | espera |
| 500/502 | el servidor | no es tu culpa |
| Certificado inválido | HTTPS roto | fecha, MITM, VPN |

## 3 · Cómo se comprueba desde el terminal

```bash
curl -sI https://api.github.com | head -3     # código HTTP
getent hosts example.com                      # DNS
nc -z example.com 443 && echo "puerto abierto" # puerto (si nc existe)
```

Cada comando responde a uno de los cuatro.

## 4 · Las trampas

- **Culpar a la app de tu red.**
- **VPN que rompe HTTPS** (certificados).
- **DNS lento**: la app «tarda» pero funciona.
- **Bloqueo por país** (451: razones legales).
- **Un solo sitio caído no significa internet caído.**

## 5 · En esta casa (medido)

- El espejo de repos: 13 cabezas en ~20 s por la API; un repo con 404 se declara `parcial`.
- Un enlace de autor dio 404 (cuenta borrada) y otro 451 (legal): se distinguen, no se dice «todos muertos».
- El candado del sincronizador: dos procesos a la vez no; es contención local, no red.

## 6 · Ejercicio de hoy

Cuando algo no conecte:
1. ¿Otra web funciona? ______
2. Código HTTP exacto: ______
3. ¿Con VPN/sin VPN? ______

Con las tres, ya sabes si culpar a la red, al servidor o a la app.
