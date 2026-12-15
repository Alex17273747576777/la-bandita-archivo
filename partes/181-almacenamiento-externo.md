# La Bandita 181 · Almacenamiento externo: SD y USB OTG

*Cómo guardar fuera del teléfono sin perder nada, con las trampas de cada tipo.*

---

## 1 · Tipos

- **microSD**: interna-externa, fija (algunos teléfonos).
- **USB OTG**: un pendrive conectado por cable.
- **Almacenamiento adoptable**: la SD pasa a ser parte del sistema (se cifra y no se saca fácil).

## 2 · Qué usar para qué

| Uso | Mejor |
|---|---|
| Copia de seguridad | USB OTG o nube |
| Fotos y media | microSD |
| Apps instaladas | interna (no SD) |
| Archivos gigantes (clones) | SD/OTG |

Regla: las apps y sus bases de datos, en la interna; los archivos, donde quieras.

## 3 · Cómo se monta (Android moderno)

- OTG: conecta → aparece en Ajustes → Almacenamiento → USB (a veces hay que activar OTG en los ajustes).
- SD: aparece como almacenamiento portátil; las apps acceden con el selector SAF (parte 73).

## 4 · Las trampas

- Sacar la SD sin expulsar: corrupción.
- Instalar apps en SD: lentitud y fallos.
- Almacenamiento adoptable: si la SD muere, mueren los datos.
- Copia en la misma SD que el teléfono: si se pierde el teléfono, se pierde la copia (regla 3-2-1, parte 11).

## 5 · En esta casa (medido)

- El respaldo del archivo (92 MB, 19.289 entradas) está en `$HOME/respaldos`, verificado; una segunda copia en otro soporte sería lo ideal (regla pendiente, declarada).
- Los clones grandes van a `/var/tmp` y se borran: lo permanente es el catálogo.

## 6 · Ejercicio de hoy

1. ¿Tienes SD? Capacidad: ______
2. ¿Qué guardas ahí? ______
3. ¿Tus respaldos están en dos soportes distintos? ______
Si la 3 es «no», ya sabes la tarea de hoy.
