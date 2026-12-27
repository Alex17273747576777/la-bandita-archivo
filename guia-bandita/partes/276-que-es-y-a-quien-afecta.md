# La Bandita 276 · Qué es la verificación y a quién afecta

*En claro: no es un permiso para publicar en Google Play (eso ya existía); es un paso que ata la identidad del desarrollador a cada app que distribuye, incluso fuera de Play.*

---

## 1 · La idea, con Feynman

Piensa en el carné de conducir: no te da el coche, pero acredita quién eres cuando conduces. La verificación no cambia qué apps haces: acredita quién las firma.
Y como el carné, no es obligatorio para todo: hay caminos con carné (distribución completa) y sin carné (limitada, para pruebas).

## 2 · Qué se exige (según la fuente oficial, hoy)

1. **Verificación de identidad**: nombre legal, dirección, correo, teléfono. Para organizaciones: número D-U-N-S y verificación del dominio.
2. **Registro de aplicaciones**: cada app se registra con su clave de firma (se acredita la propiedad).
3. **Cuenta**:
   - Distribución completa: 25 USD (pago único), sin límite de dispositivos.
   - Distribución limitada: gratis, sin identificación oficial, hasta **50 dispositivos** específicos (dato de la FAQ actualizada el 30-nov-2026).

## 3 · A quién afecta

- A quien distribuye APKs por web o tiendas participantes en las regiones piloto (Brasil, Indonesia, Singapur, Tailandia).
- A quien instala apps no verificadas en un dispositivo certificado en esas regiones.
- **No** a quien usa solo tiendas oficiales.
- **No** a los dispositivos sin certificación de Google (ROMs sin servicios de Google, muchos equipos en China).
- **No** a las instalaciones por ADB.

## 4 · Los tres dispositivos de la regla (medido hoy)

- Android 8 (API 26) o superior: es el mínimo donde se aplica.
- Dispositivo "certificado": con servicios de Google y Play Protect.
- Regiones: cuatro países desde el 30-sep; global en 2027.

## 5 · Las trampas de interpretación

- «Va a matar el sideloading»: no; añade fricción en el camino normal (el flujo avanzado y ADB siguen).
- «No me afecta nunca»: si distribuyes, en 2027 sí.
- «Es solo para desarrolladores»: también cambia la instalación de quien sideloadea.
- «Es gratis para todos»: la completa cuesta 25 USD; la limitada es gratis con tope de dispositivos.

## 6 · En esta casa (medido hoy)

La verificación se leyó en `developer.android.com/developer-verification` y su FAQ el 2026-12-17, con las fechas de cada dato. Lo que no está en la fuente no se afirma.
