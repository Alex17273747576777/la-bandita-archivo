# La Bandita 170 · Redes: DNS, Wi-Fi y VPN (el triángulo que explica casi todo)

*«No me carga» casi siempre es uno de tres: no hay red, el nombre no resuelve, o el servidor no responde. El triángulo lo separa.*

---

## 1 · La idea, con Feynman

- **Wi-Fi/datos**: la carretera.
- **DNS**: la guía de direcciones (nombre → IP).
- **VPN/proxy**: un desvío por otra carretera.

Si la carretera está cortada: nada. Si la guía está mal: «no se encuentra». Si el desvío está mal: lento o sin salida.

## 2 · El diagnóstico en 4 comandos

```bash
ping -c 1 1.1.1.1          # ¿hay carretera? (IP directa)
getent hosts example.com   # ¿funciona la guía? (DNS)
curl -sI https://example.com | head -1  # ¿responde el servidor?
curl -s -o /dev/null -w '%{time_total}\n' https://example.com  # ¿cuánto tarda?
```

| Falla… | Entonces… |
|---|---|
| ping 1.1.1.1 | tu conexión |
| getent | el DNS |
| curl | el sitio o el puerto |
| todo responde y lento | la red/servidor, no la app |

## 3 · VPN y proxy

- VPN: cambia la ruta de todo (a veces más lento; a veces lo único que abre un sitio).
- Proxy: solo para lo que lo configura.
- Se prueban con y sin: la comparación es la medida.

## 4 · Las trampas

- Culpar a la app del DNS roto.
- Activar VPN «para arreglar» sin medir.
- Captive portals (el Wi-Fi del hotel que exige login).
- Datos agotados (¡la carretera cortada!).

## 5 · En esta casa (medido)

- El espejo mide si un repo responde 404 (no existe) o no se pudo medir (red).
- Un 451 no es 404: la distinción se declara.
- Y las URLs con backtick pegado daban falsos 404: medir la URL limpia.

## 6 · Ejercicio de hoy

Cuando algo no cargue:
1. `ping 1.1.1.1`: ______
2. `getent hosts <sitio>`: ______
3. `curl -sI <sitio>`: ______
4. Conclusión: ______
