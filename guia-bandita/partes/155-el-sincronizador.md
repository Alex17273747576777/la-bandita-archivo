# La Bandita 155 · El sincronizador por API: traer el original sin clonarlo

*Decimosexta herramienta. Cuando `git` no puede (sin https en este entorno), la API de GitHub es la vía: leer el árbol, comparar y bajar solo lo que cambió.*

---

## 1 · Cómo funciona (medido)

- Lee la cabeza de la rama por API (1 llamada).
- Compara con el estado guardado (0 llamadas si no cambió).
- Si cambió: descarga el tarball y extrae a un directorio nuevo.
- Solo entonces cambia el espejo (nunca a medias).
- Guarda: cabeza, fecha, nº de ficheros.

## 2 · La prueba

- `--verificar` sin estado: sale 1 (hay cambios pendientes).
- Sincronizar: 47 ficheros en normas-de-diseno.
- `--verificar` de nuevo: sale 0 (sin cambios).
- Candado: dos a la vez no (el segundo se niega).

## 3 · Por qué es robusto

- Idempotente: repetir no rompe.
- Reanudable: si se corta, relanzar.
- Con candado: dos procesos no se pisan.
- Con lectura de la cabeza: no se baja lo que no cambió.

## 4 · Las trampas

- Confundir este sincronizador (descarga) con empujar (sube): son sentidos opuestos.
- Sin candado, dos descargas corrompen.
- Sin verificación de la cabeza, descargas de más.

## 5 · En esta casa (medido)

`herramientas/sincronizar.sh`: RAIZ=padre, candado `.sync/.lock`, estado por repo en `.sync/<repo>.json`.

## 6 · Ejercicio de hoy

Sincroniza un repo con el espejo y anota:
1. Cabeza antes: ______ 2. Cabeza después: ______ 3. Ficheros: ______
