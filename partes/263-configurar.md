# La Bandita 263 · Cómo se configura (paso a paso, sin prisa)

*De cero a grabar una llamada de prueba, en orden y con cada paso comprobable.*

---

## Antes: qué necesitas

- Un teléfono Android 11+ (para el ADB inalámbrico).
- Shizuku instalado de su repo oficial.
- La app de grabación (ShizuCallRecorder) de su release firmada.
- 10 minutos y una llamada de prueba a tu propio buzón.

## Paso 1 · Abre la puerta (Shizuku)

Depuración inalámbrica → emparejar con código → desde Shizuku.
Comprueba: Shizuku dice **«en ejecución»**. Si no, para aquí.

## Paso 2 · Instala la app

Descarga el APK del release (no un debug, no un canal de mensajería).
Comprueba el paquete antes de instalar:
```bash
aapt dump badging app.apk | head -1
```
Si el paquete no es el esperado, no instales.

## Paso 3 · Concede el permiso de Shizuku

La app lo pedirá al abrir. Concédelo **solo a esa app**.
Después: ¿qué opción te muestra? Anótala.

## Paso 4 · Prueba

Llama a tu buzón de voz (o a un número de prueba) 20 segundos.
Comprueba: existe el fichero · se oye · qué calidad.

## Paso 5 · Decide

- Funciona y se oye → úsala con cuidado y borra lo que no necesites.
- Funciona y no se oye → el teléfono bloquea el canal: no es la app.
- No funciona → reporta con: teléfono, Android, versión de app y extensión, error literal.

## Lo que NO se hace

- Conceder el permiso a apps que no conoces.
- Grabar sin avisar (parte 262).
- Instalar APKs de fuera del release.
- Dejar la grabación en la nube sin saberlo.

## En esta casa (medido)

La regla: un botón no puede decir «grabado» sin haber grabado; y lo que no se pudo, se dice.
