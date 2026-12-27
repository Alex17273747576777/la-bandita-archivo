# La Bandita 234 · Glosario de las extensiones

*Cada término, en una o dos líneas, para volver cuando se olvide. Es el índice del taller.*

---

- **Fuente (source)**: el sitio del que salen las series. Cada fuente es una extensión instalada.
- **Extensión**: el pequeño APK/JAR que sabe leer un sitio y devolver series, capítulos e imágenes a la app.
- **Índice (index.min.json / index.pb)**: el catálogo de extensiones de un repositorio; la app lo descarga para saber qué hay.
- **Repositorio de extensiones**: la dirección del índice (no es lo mismo que la extensión).
- **Paquete (pkgName)**: el nombre único de una extensión (como `eu.kanade.tachiyomi.extension.es.sitio`).
- **versionCode / versionName**: el número interno y el visible de la versión.
- **libVersion**: la versión de la API de la extensión con la que se compiló.
- **Firma**: el sello del APK que dice quién lo hizo; si cambia, Android no actualiza.
- **API de extensión**: el contrato congelado (paquetes y clases) al que se agarran las extensiones para funcionar en varias apps.
- **Zona congelada**: los paquetes de la API que no se pueden mover ni renombrar sin romper extensiones.
- **Selector**: la regla que encuentra un elemento en el HTML (clase, id, etiqueta).
- **Parseo**: convertir la respuesta del sitio (HTML/JSON) en datos de la app.
- **Protobuf**: formato binario compacto (el `index.pb`, los respaldos `.tachibk`).
- **Extractor**: en anime, la parte que saca el enlace del vídeo de un servidor.
- **Repositorio de apps**: el índice donde se publican apps (no extensiones): en Miyomi hay 183 apps y 66 extensiones.
- **Rate limit**: el límite de peticiones que un servidor acepta; si lo pasas: 429.
- **User-Agent**: la "carnet" que el cliente dice ser al pedir.
- **Cookie**: la sesión que el servidor recuerda (a veces necesaria con tu login).
- **WebView**: el navegador dentro de la app (usado a veces para resolver desafíos; no se usa para saltarlos).
- **Captcha**: la prueba anti-bot. **No se salta.**
- **APK**: el paquete instalable Android (extensión, app).
- **JAR**: paquete Java (a veces extensión) que se carga dentro de la app: código de terceros.
- **Debug / release**: la versión de prueba (con logs) y la publicada.
- **Commit**: un cambio guardado con hash; el que cierra un issue es su prueba.

---

## Cómo se usa este glosario

1. Busca la palabra en la parte donde te la encontraste.
2. Si no está, es un hueco: añádela con su definición medida.
3. Las definiciones se mantienen con las 13 comprobaciones del molde (sin dominios inventados).

## En esta casa (medido)

El taller tiene 13 publicaciones en la serie, con estos términos citados en todas sus partes; y el catálogo de referencia mide 183 apps + 66 extensiones el 16-dic.

## Las tres palabras que más se confunden

- **Fuente ≠ repositorio**: la fuente es el sitio del que salen las series; el repositorio es el catálogo que distribuye las extensiones que lo leen.
- **Extensión ≠ app**: la extensión es el traductor que se carga dentro; la app es el lector que la ejecuta.
- **Firma ≠ hash**: la firma dice *quién* lo hizo; el hash dice *qué* contenido es. Se necesitan las dos.

Con esas tres distinciones se resuelven casi todas las dudas del taller: si algo no carga, primero se pregunta cuál de las tres cosas es la que falla (el sitio, la extensión o la app), y después se mide.

Y si un término nuevo aparece en una parte futura, este glosario se amplía con su definición medida, no con una suposición: el glosario también lleva su fecha.

Última regla del glosario: un término sin definición medida no entra; y uno que cambie de significado se corrige con su fecha, como todo en esta casa.
