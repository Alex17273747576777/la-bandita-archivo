# La 305 · Caso práctico: instalar un lector open source en un teléfono certificado

*El ejemplo completo, con decisiones: ShinKu (open source) en un teléfono con servicios de Google, en una región sin la política activa (o con ella).*

---

## 1 · El caso

Quiero instalar ShinKu desde su GitHub en mi teléfono certificado.
- Región con la política: depende del registro.
- Región sin la política (hasta 2027): instala normal.
- Con ADB: instala normal.

## 2 · Los pasos

1. Descarga el APK del release oficial (`arm64-v8a` suele ser el tuyo).
2. Verifica (parte 101): paquete, firma, hash.
3. Toca instalar.
4. Si aparece el aviso de no verificado: decide.
   - Flujo avanzado (una vez, 24 h): «instalar de todas formas».
   - ADB: `adb install`.
5. Abre la app y comprueba la versión.

## 3 · Las decisiones

| Situación | Decisión |
|---|---|
| Solo leo en el teléfono | flujo avanzado una vez |
| Tengo PC | ADB |
| Mi región no tiene la política aún | nada (por ahora) |
| No quiero el aviso | no existe: siempre avisa |

## 4 · Las trampas

- Bajar el APK de un canal raro.
- Instalar el x86_64 en un ARM (`Exec format error`).
- Saltarse la verificación de firma.
- Desactivar el flujo después y que las actualizaciones fallen.

## 5 · En esta casa (medido)

ShinKu es open source (Apache-2.0 en su repo oficial), su release se publica con APKs por arquitectura, y su memoria pide verificar builds antes de declararlos. La parte de verificación aplica como a cualquier app.

## 6 · Ejercicio de hoy

Haz el caso con una app tuya:
1. APK: ______ 2. Firma: ______ 3. Resultado: ______
