# La 304 · Detalles técnicos: verificador, servicios de Google y dispositivos

*Cómo encaja la pieza en el sistema, sin ser ingeniero de Android.*

---

## 1 · Las piezas

- **Android Developer Verifier**: servicio que llega vía Google Play services y comprueba las instalaciones.
- **Play services**: el paquete que Google actualiza en dispositivos certificados.
- **La tienda**: la que entrega la app (Play u otras participantes).
- **El APK**: el paquete firmado del desarrollador.

## 2 · El flujo técnico (simplificado)

1. El usuario descarga un APK.
2. El paquete se comprueba: firma + registro del desarrollador.
3. Si está registrado: instala.
4. Si no: bloqueo o flujo avanzado.
5. El aviso de «no verificado» sigue visible aunque se instale.

## 3 · Qué NO se comprueba

- El contenido de la app.
- Su calidad.
- Su seguridad real.

Solo quién la firma y si el paquete está registrado. Eso no dice si es malware: dice si es de alguien identificado.

## 4 · Por qué «dispositivo certificado»

- Tiene servicios de Google (el verificador vive ahí).
- Una ROM sin GMS no lo tiene: no aplica.
- Un dispositivo certificado se puede quedar sin actualizar y seguir siendo certificado.

## 5 · El detalle del formulario

- En la fase inicial: móviles y tablets en las regiones seleccionadas.
- Otras formas (TV, reloj, coche): recomendado registrar, pero la aplicación inicial es móvil/tablet en esas regiones.

## 6 · En esta casa (medido)

Todo lo de esta parte sale de la FAQ oficial del 2026-12-17 (entradas fechadas de 2025 y 2026).
