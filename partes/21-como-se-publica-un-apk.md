# La Bandita 21 · Cómo se publica un APK: releases, firmas y hashes

*Cuando un proyecto publica una app, publica algo más que un archivo: una versión, una firma y, si lo hace bien, una huella. Esto enseña a leerlo.*

---

## 1 · La idea, con Feynman

Un APK es una caja: dentro va el programa; fuera lleva una etiqueta (la versión) y un sello (la firma).
La firma dice quién la cerró. Si el sello cambia entre dos cajas del mismo autor, algo pasó.
Y el hash es la huella de la caja entera: si cambia un tornillo, la huella cambia.

---

## 2 · Qué hay en una release

En la página de releases de un repo verás:

- **Etiqueta (tag)**: `v2.8.9`.
- **Notas**: qué cambió (changelog).
- **Archivos (assets)**: el APK, y a veces varios (por arquitectura: `arm64-v8a`, `universal`…), más ficheros de sumas (`SHA256SUMS.txt`) y firmas.
- **Fecha**: cuándo se publicó.

**Leer bien**: el APK `arm64-v8a` es el que va en la mayoría de teléfonos modernos; `universal` pesa más pero va en todos; `x86_64` es para emuladores.

---

## 3 · La firma: quién cerró la caja

```bash
apksigner verify --print-certs app.apk
```

Sale la huella del certificado (SHA-256 del firmante). Regla:

- Misma app, misma firma entre versiones.
- Si la firma cambia, NO es una actualización: es otra app con el mismo nombre. Android no deja actualizar así (te pedirá desinstalar).

**Por qué**: si alguien publica un APK con el nombre de tu app favorita pero otra firma, no es tu app favorita.

---

## 4 · El hash: la huella de la caja

```bash
sha256sum app.apk
```

El autor publica el suyo (a veces en `SHA256SUMS.txt` o en las notas). Si coinciden: tu APK es exactamente el que se publicó, sin alterar en la descarga.
Si no coinciden: o descargaste otra versión, o la descarga se corrompió, o alguien cambió el archivo. En los tres casos: no lo instales, vuelve a bajar del sitio oficial.

**Lo que el hash NO dice:** no dice si el programa es bueno o seguro. Solo dice que es el mismo que el autor publicó. Un malware también tiene hash.

---

## 5 · Las tres cosas que se verifican antes de instalar

1. **El paquete y la versión** (`aapt dump badging app.apk`): ¿coincide con la release?
2. **La firma** (`apksigner verify`): ¿es la misma del autor que antes?
3. **El hash** (`sha256sum`): ¿es el publicado?

Con las tres, se instala con tranquilidad. Sin ellas, es fe.

---

## 6 · Las trampas

- **Un APK de un canal de Telegram** que dice ser la release: sin firma ni hash comparables, no es la release.
- **Firmas de depuración** (`debug`): los APK de prueba de un desarrollador no sirven para uso diario.
- **Hash en el README viejo**: la release nueva tiene otro; se compara con el de su release, no con el del README de hace un año.
- **Versiones «mod»**: suelen estar firmadas por otro. Es otro programa, con otro autor.

---

## 7 · En esta casa

Cuando se publicó la unidad de cierre de la-bandita-archivo, no se dijo «subido»: se leyó de vuelta cada fichero desde el remoto y se comparó byte a byte (9/9 idénticos). Lo mismo se hizo con las copias del kit (8/8 OK tras el manifiesto). Eso es la huella aplicada al trabajo, no solo al APK.

---

## 8 · Ejercicio de hoy

- `aapt dump badging $(which codex 2>/dev/null || echo /dev/null)` no sirve (codex no es APK): usa una app que tengas.
- Descarga un APK de una app open source de su release oficial y comprueba sus tres cosas: paquete, firma y hash. Escribe los tres resultados con su fecha.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
