# La Bandita 279 · Cómo opera en tu teléfono (y en qué dispositivos no)

*El mecanismo, en claro: qué servicio interviene, en qué dispositivos corre y qué pasa al instalar.*

---

## 1 · El servicio

El **Android Developer Verifier** es un componente del sistema que llega por Google Play services en dispositivos **certificados** con Android 8 (API 26) o superior. Comprueba si la app proviene de un desarrollador verificado y registrado.

- Si está registrada: instala como siempre.
- Si no: la instalación normal se bloquea (en las regiones piloto y tiendas participantes).

## 2 · Dónde NO corre (medido en la fuente)

- Dispositivos sin certificación de Google (ROMs sin GMS, muchos equipos en China).
- Países donde no se aplica todavía (2027 global).
- Instalaciones por ADB (no se aplica la espera).
- Apps de tiendas no participantes (durante esta fase inicial).

## 3 · La analogía

Es un portero de un edificio en cuatro ciudades: revisa el carné de quien reparte paquetes a los apartamentos. En otras ciudades aún no está; en los pisos que no son suyos, no revisa.

## 4 · Los detalles que importan

- El borrador decía que se desplegaría en «Android 8+»: la fuente lo confirma.
- Solo móviles y tablets en la fase inicial (form factors).
- La versión de la app y su firma son lo que se comprueba, no su contenido.

## 5 · Las trampas

- Suponer que bloquea toda instalación (solo en su ámbito).
- Confundir «no verificado» con «malicioso» (no lo dice la fuente).
- Creer que ADB está afectado (no).

## 6 · En esta casa (medido)

La distinción entre «no existe» / «no se pudo medir» / «no aplica» se usa aquí igual que en el taller: la fuente se cita con su fecha.
