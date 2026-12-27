# La Bandita 77 · El tutorial: el taller paso a paso

*Lo que necesitas: un teléfono con Android 11 o superior (ahí llegó el ADB inalámbrico con emparejamiento por código), la app de Shizuku de su repositorio, opcionalmente una computadora o segundo teléfono para el primer arranque, diez minutos y paciencia. No necesitas root.*

---

## Paso 1 · Entiende qué estás dando

Shizuku no te da superpoderes: te da un **permiso delegado**. Lo que la app que lo reciba pueda hacer, lo hará **como si fuera el sistema**.

Léelo otra vez antes de seguir. Un permiso delegado es poder real: congelar apps, cambiar ajustes y, según la app, leer cosas. Quien lo tiene, puede.

## Paso 2 · Instala Shizuku desde su casa

Del repositorio oficial (`RikkaApps/Shizuku`), no de un espejo. La regla de la casa: si el proyecto nombra su dominio canónico, ese enlace manda.

## Paso 3 · Arranca la puerta

Dos caminos, y solo dos honestos:

- **Con root**: arranca sola al encender.
- **Sin root**: Ajustes → Opciones de desarrollador → Depuración inalámbrica → *Emparejar dispositivo con código*, y desde Shizuku haces el emparejamiento (código + puerto que muestra el sistema).

Al reiniciar el teléfono, la puerta se cierra: hay que volver a abrirla. Eso no es un defecto, es el precio de no tener root.

## Paso 4 · Comprueba que está viva

En Shizuku debe decir «en ejecución». Si dice que no, no sigas: sin puerta abierta, nada de lo demás funciona, y forzarlo solo gasta batería.

## Paso 5 · Instala la utilidad

OmniShizuku publica sus APK en sus releases (`latest` del 2026-12-10, con universal, arm64-v8a, armeabi-v7a…). Descarga el **release**, no el debug, salvo que vayas a depurar algo. Elige la arquitectura de tu teléfono (casi siempre `arm64-v8a`).

## Paso 6 · Dale solo el permiso que necesita

La primera vez te pedirá autorización de Shizuku. Concédela, úsala y, cuando termines, **revócala si no la vas a usar en semanas**. Un permiso que no se usa es una puerta abierta sin nadie dentro.

## Paso 7 · Prueba en algo pequeño

Antes de tocar apps del sistema, prueba en una app tuya: congelar, descongelar, ver permisos. Si algo sale raro, ya sabes que el problema no era el teléfono.

## Paso 8 · Deja rastro

Anota qué activaste y qué día. Lo que no tiene fecha, no se puede auditar después.

---

## Las tres advertencias que no se negocian

1. **Shizuku no es root** y no salta la verificación de Google. Ninguna app seria promete eso.
2. **El permiso delegado es poder**: quien lo tiene puede congelar apps, cambiar ajustes y, según la app, leer cosas que no debería.
3. **Wear OS y Android TV no son teléfonos**: que una utilidad diga que los soporta no significa que todas sus funciones tengan sentido en un reloj o un televisor.

---

## Después del taller

- Revoca el permiso cuando no uses la app.
- Desinstala las utilidades que no uses (el meme lo dice: el permiso no es el oficio).
- Si actualizas Shizuku, vuelve a comprobar el estado.
