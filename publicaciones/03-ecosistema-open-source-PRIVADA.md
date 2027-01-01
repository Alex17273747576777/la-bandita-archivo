# Publicación 03 · El ecosistema open source

⏱️ Tiempo estimado de lectura atenta: 43–46 minutos

La Bandita · 14 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🪞 Espejar contenido
├── ⚖️ Ética de copiar
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La tercera guía de La Bandita: el ecosistema donde viven las apps que usas. De dónde salen, cómo se copian sin perder el origen, qué es legítimo y qué no, cómo se respaldan tus datos y qué dice tu app de ti.

**Qué se verifica aquí.** Cada afirmación sobre el ecosistema (tiendas, extensiones, formatos de respaldo, rastreadores) sale de la documentación de los propios proyectos o de una medición hecha hoy, con su fecha.

**Qué se aprende.** A distinguir un espejo de un original, a copiar con ética (estructura sí, marca no), a usar tiendas con criterio, a configurar extensiones, a mover tu biblioteca entre apps sin perderla y a decidir qué compartes con un rastreador.

**A quién le sirve.** A quien ya usa apps de manga/anime y quiere dejar de depender de una sola, y a quien quiere entender el ecosistema sin tecnicismos.

**Qué NO encontrarás.** Promesas de que una app «nunca fallará», ni listas de enlaces sin fecha, ni instrucciones para saltarse la ley. Si algo no se pudo comprobar, lo dirá.

---

# La Bandita 23 · Espejar contenido: copia propia sin perder el origen

*Tener una copia para consultar offline es legítimo. Lo que la hace buena (o mala) es que conserve el origen: quién lo hizo, de dónde salió y de qué fecha.*

---

## 1 · La idea, con Feynman

Espejar es como fotografiar una pintura para llevarla contigo: si tu foto dice «Rembrandt, 1642, Museo X» al pie, sirve para estudiar; si alguien recorta el pie y firma con su nombre, la copia se convierte en un plagio aunque los píxeles sean los mismos.
La copia no es el problema. El origen perdido, sí.

---

## 2 · Qué es un espejo (y qué no)

| Es | No es |
|---|---|
| Una copia **con enlace al original** | Un nuevo original |
| Con **fecha** del clon y proceso de actualización | Una foto que envejece sin decirlo |
| Con la **licencia** del original respetada | Código ajeno con tu nombre encima |
| Para **consultar offline** o analizar | Para hacerte pasar por el autor |

**La regla de oro:** el espejo siempre tiene un `README` que dice: «esto es un clon de [URL original], clonado el [fecha], se actualiza con `git pull`, licencia [la suya]».

---

## 3 · Cómo se espeja bien (paso a paso)

1. **Mira la licencia del original.** ¿Permite copiar y redistribuir? Si no hay licencia: solo consultar, no espejar.
2. **Clona con remoto**, no como foto:
   ```bash
   git clone --depth 1 https://github.com/<dueno>/<repo>.git
   cd proyecto
   git remote add upstream https://github.com/OWNER/REPO.git
   ```
3. **Añade tu README de espejo** (origen, fecha, licencia, proceso).
4. **Publica en tu forja** (GitHub/GitLab/Codeberg) con el mismo nombre + «-espejo» si quieres claridad.
5. **Actualiza** periódicamente: `git pull upstream main`.
6. **Nunca** aceptes cambios del espejo como si fueran del original: los del original van al original.

---

## 4 · Las trampas

- **Espejo sin remoto**: se queda viejo al día siguiente y nadie lo sabe.
- **Espejo con licencia cambiada**: viola el permiso del autor.
- **Espejo que se presenta como el original**: confunde a la comunidad y al buscador.
- **Espejar repos ajenos sin permiso**: aunque la licencia lo permita, la cortesía y la marca importan; si es para analizar, se hace local (clon de trabajo) y no se publica.
- **Guardar secretos en el espejo**: un clon puede llevar tokens en ficheros de configuración: se revisan antes de publicar.

---

## 5 · En esta casa (medido)

- El sistema de espejos de estado (`espejo.py`) guarda 13 repos como **manifiesto** (HEAD, issues, releases, historial JSONL), no como copia de código: pesa 10 KB, no 2,8 GB. El código pesa y se clona aparte, podado, cuando se va a leer.
- Cada repo del espejo lleva `leidoEn` (fecha de lectura) y un repo que falla se marca `parcial`, conservando su último estado bueno.
- Un clon incompleto (78 MB de 267) se detectó comparando con la API y se volvió a bajar entero. El origen no se da por copiado hasta que el árbol coincide.

---

## 6 · Ejercicio de hoy

Elige un proyecto que quieras leer offline:
1. Su licencia: ______
2. ¿Permite copia? ______
3. Clonado el: ______
4. Tu README de espejo dice el origen: sí / no

Con las cuatro respuestas, tu copia conserva el origen.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 24 · Ética de copiar: estructura sí, marca no

*La línea entre aprender de algo bueno y apropiarse de ello no es gris: está escrita en dos palabras: estructura y marca. Se copia la primera; la segunda, jamás.*

---

## 1 · La idea, con Feynman

Si ves una silla bien diseñada, puedes hacer tu propia silla con la misma idea (cuatro patas, respaldo, asiento a cierta altura): eso es copiar estructura, y es cómo avanza la humanidad.
Lo que no puedes es pegarle el logotipo del fabricante y venderla como suya: eso es copiar marca, y es engaño.
La estructura es el «cómo funciona»; la marca es el «quién lo hizo».

---

## 2 · La tabla de la línea

| Se puede tomar | No se puede tomar |
|---|---|
| La arquitectura (cómo ordena la información) | El nombre del producto |
| El patrón de interacción que resuelve un problema | El logotipo y el icono |
| La idea de una función | Las fuentes con licencia |
| Las convenciones del ecosistema (Material, HIG) | Las ilustraciones y los recursos visuales |
| La lección técnica de un informe | Su texto, palabra por palabra |
| Las tablas de datos públicos | Los datos privados de alguien |

**Regla de la casa, escrita en las normas:** «Se copia estructura, jamás marca, logotipos, iconos, fuentes con licencia ni recursos de otro producto. La referencia se cita».

---

## 3 · Los casos prácticos

### Aprender de una app
- Leer su código (si tiene licencia) → aprender el patrón → aplicarlo en tu proyecto con tu propio estilo.
- Citar de dónde aprendiste en tu README.

### Hacer un fork
- Mantener el nombre y la marca del original **no**: cambia nombre e icono (el original lo pide en su CONTRIBUTING, casi siempre).
- Mantener licencia y créditos: sí.

### Escribir tu propia versión
- La idea de una función no es propiedad de nadie (copyright no cubre ideas); el código concreto sí.
- Escribe tu implementación con tu propio código, no copies el suyo línea a línea.

### Publicar una guía
- Puedes contar la misma lección con tus palabras y tus ejemplos.
- No puedes copiar el texto de otra guía sin su permiso (aunque sea open source, la licencia manda: CC BY pide atribución; CC BY-SA, compartir igual).

---

## 4 · Las trampas del copiar

- **Cambiar solo colores y nombre**: sigue siendo la marca ajena con disfraz.
- **Copiar un README entero**: es texto de otro autor.
- **Copiar una tabla de datos privada**: no es público.
- **«Es open source, puedo hacer lo que quiera»**: la licencia pone condiciones (atribución, copyleft).
- **Usar iconos de un pack sin leer su licencia**: muchos son gratis para uso personal, no comercial.

---

## 5 · Qué hacer si quieres citar

1. Cita corta, entre comillas, con autor y enlace.
2. Si es largo, resume con tus palabras y enlaza.
3. Si es código, respeta su licencia (y si es GPL, tu obra derivada también).

---

## 6 · En esta casa

- Las publicaciones citan sus fuentes y los forks mantienen su licencia.
- El kit de diseño copia patrones (jerarquía, rejilla, muelle) de Material Expressive y cita las referencias; no copia sus componentes.
- Cuando se detectó un README heredado en un fork, se anotó como hallazgo: la marca no se cambia sin decir que se cambió.

---

## 7 · Ejercicio de hoy

Piensa en algo que hiciste inspirándote en otra cosa (un dibujo, una app, un texto):
1. Qué tomé: ______ (estructura / marca)
2. Lo cité: sí / no
3. Si no lo cité, ¿qué debería hacer?

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 25 · Tiendas de apps: Play, F-Droid, Appteka y qué riesgo tiene cada una

*Todas instalan apps. No todas son iguales: cambian quién revisa, quién cobra y qué te piden a cambio.*

---

## 1 · La idea, con Feynman

Una tienda es un mercado: hay mercados con inspector de sanidad y mercados de pulgas. En el de pulgas puedes encontrar una joya, pero inspeccionas tú.
La tienda no es buena o mala por sí: lo es el control que hace y lo que te pide.

---

## 2 · Las tiendas, comparadas

| Tienda | Quién revisa | Ventajas | Riesgos / lo que pide |
|---|---|---|---|
| **Google Play** | Google, automático + manual | apps actualizadas, facturación, fama | cuenta Google, anuncios, rastreadores en muchas apps, puede retirar apps |
| **F-Droid** | Comunidad, por construcción desde el código | solo open source, reproducible, sin cuenta | catálogo menor, apps a veces viejas |
| **Appteka** | Curaduría propia (catálogo de apps y juegos) | encuentras lo que no está en Play | verifica cada APK: firma, permisos, versión |
| **GitHub Releases** | Nadie: el autor directo | la fuente original, sin intermediario | tú eres el inspector: hash, firma, permisos |
| **APKPure/APKMirror** | Variable | versiones antiguas | pueden estar modificadas: se comparan hashes con el original |
| **Tiendas de mods** | Nadie | apps «gratis» | riesgo alto: código ajeno, anuncios, cuentas |

---

## 3 · Cómo se elige

- ¿La app está en su repo original? → descárgala de ahí (con hash).
- ¿Es open source y está en F-Droid? → F-Droid (reproducible).
- ¿Solo en Play? → Play, y revisa permisos.
- ¿Solo en una tienda alternativa? → verifica firma y hash antes de instalar.

**La regla que nunca falla:** la fuente original manda; las demás se auditan.

---

## 4 · Las trampas

- **«Gratis» en una tienda de mods**: casi siempre hay algo a cambio (anuncios, datos, cuenta).
- **Actualizaciones de otra tienda**: si instalaste de una tienda, actualiza de la misma; mezclar firmas da error o dos apps.
- **APK de Telegram**: sin hash publicado no es una release.
- **Tiendas con «instalador automático»**: revisa los permisos que piden ellas mismas.

---

## 5 · En esta casa (medido)

El catálogo de Appteka se censa con un procedimiento propio (`01-censar-catalogo-appteka.py`), que distingue categoría vacía de red caída (no dar un cero silencioso). Y el adb/válido del teléfono es el de Termux, porque los binarios oficiales de Google son x86-64 (medido).

---

## 6 · Ejercicio de hoy

Para una app que uses, responde:
- Tienda de la que la instalaste: ______
- ¿Su repo original está vivo? ______
- ¿Firma coincide con la de la tienda? ______ (si instalaste el APK, `apksigner verify`)

Si las tres respuestas son coherentes, tu instalación es sólida.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 26 · Extensiones y repositorios: la parte que casi nadie explica

*La app es el motor; las extensiones son el combustible. Sin ellas no hay manga ni anime. Esto explica qué son, cómo se configuran y por qué a veces «desaparecen» los capítulos.*

---

## 1 · La idea, con Feynman

Una extensión es un enchufe: la app tiene la toma, y la extensión conecta con un sitio concreto (una página de manga o anime).
El repositorio es la caja de enchufes: la dirección de donde la app descarga la lista de extensiones. Si la caja falla, no hay enchufes nuevos aunque el sitio esté vivo.

---

## 2 · Qué es cada cosa

- **Extensión**: un APK pequeño (o un JAR) que sabe leer un sitio. Tiene su nombre, su idioma y su versión.
- **Repositorio de extensiones**: un `index.min.json` (o `index.pb`) con la lista de extensiones y sus APKs. Es lo que se pega en la app.
- **Fuente**: ya instalada, aparece en el catálogo de fuentes.
- **Extensión maliciosa**: existe; por eso se instala solo de repositorios conocidos.

---

## 3 · Cómo se configura (sin romper nada)

1. Copia la dirección del repositorio (su `index.min.json` o la URL base).
2. En la app: Ajustes → Extensiones → Repositorios → Añadir.
3. Actualiza la lista.
4. Instala la extensión que quieras del sitio que uses.

**Si la lista no carga**: ¿la URL responde en un navegador? ¿es `https`? ¿el repo cambió de dominio? El error de la app suele ser el 404 del repo, no de la extensión.

---

## 4 · Por qué «desaparecen» los capítulos

Casi nunca es la app. Es una de estas:

1. El sitio cambió su web → la extensión dejó de leer (hay que actualizar la extensión).
2. La extensión está vieja → actualizar.
3. El repo de extensiones se cayó → cambiar la lista.
4. El sitio bloqueó tu red/país → otra fuente.
5. La serie se movió de sitio → otra extensión.

**Diagnóstico honesto:** prueba el mismo título en otra extensión; si ahí está, el problema era la extensión, no la app.

---

## 5 · Actualizar en lote sin ahogar el teléfono

- Muchas actualizaciones a la vez descargan y reinstalan: en teléfonos modestos se nota.
- Actualiza de pocas en pocas si va lento, con la pantalla abierta.
- Si la app se congela al actualizar todo, es un fallo real de ella (se hace en el hilo principal): se reporta con versión.

---

## 6 · Seguridad de extensiones (lo que sí se puede comprobar)

- ¿De un repositorio conocido? (el oficial del proyecto o uno documentado)
- ¿La firma del APK es estable entre versiones? (`apksigner verify --print-certs`)
- ¿Pide permisos raros? Una extensión solo debería necesitar internet.
- ¿Su código está en un repo público? Muchas lo están.

Una extensión es código de terceros corriendo en tu teléfono: trátala como cualquier app.

---

## 7 · En esta casa (medido)

- Los issues propios #111 y #123 de AniZen tratan exactamente esto: la misma extensión listada dos veces cuando dos repositorios llevan el mismo paquete con firmas distintas, y el catálogo con una fila por paquete como solución medida.
- ShinKu mantiene congelados los paquetes de la API de extensiones para que las extensiones viejas sigan funcionando: es una decisión de compatibilidad, no un descuido.

---

## 8 · Ejercicio de hoy

Abre la pantalla de extensiones de tu app y responde:
1. Repositorios configurados: ______
2. Extensiones instaladas: ______
3. Alguna sin actualizar: ______
4. Alguna caída (sin fuente hace días): ______

Con eso sabes si tu problema es la app, la extensión o el sitio.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 27 · Respaldos entre apps: formatos y trampas

*Tu biblioteca, tu historial y tus marcadores son TUYOS. Un respaldo es la prueba. Esta parte enseña los formatos, cómo moverlos entre apps y las trampas que borran años de lectura.*

---

## 1 · La idea, con Feynman

Un respaldo es una fotocopia de tu biblioteca guardada fuera de la app. Si la app se rompe, se abandona o cambias de teléfono, la fotocopia te devuelve lo vivido.
La trampa: una fotocopia que nunca probaste a restaurar no es una copia: es una esperanza.

---

## 2 · Los formatos que te encontrarás

| Formato | De dónde sale | Qué lleva |
|---|---|---|
| `.tachibk` / protobuf | Mihon, ShinKu, kisari y familia Tachiyomi | biblioteca, historial, marcadores, categorías |
| `.bk.zip` / JSON | Kototoro, Usagi, Kotatsu (según versión) | similar, con estructura propia |
| `.json` de extensión | algunos lectores | fuentes y ajustes |
| `.cb` / carpeta de capítulos | descargas | el contenido descargado, no la biblioteca |
| JAR | extensiones | **no es respaldo**: es código de terceros |

La regla: **el respaldo es de la app que lo creó**. Que otra lo lea es una compatibilidad a verificar, no un derecho.

---

## 3 · Cómo se hace bien

1. **En la app vieja**: Ajustes → Datos y almacenamiento → Crear respaldo. Guárdalo fuera del teléfono (nube o PC).
2. **Comprueba el tamaño**: un respaldo de 0 KB no es un respaldo.
3. **En la app nueva**: importa y **verifica**: ¿cuántas series? ¿cuántos capítulos leídos? ¿los marcadores?
4. **Solo entonces** borra la vieja (o conserva el APK).

**El paso 3 es el que casi nadie hace, y es el único que prueba algo.**

---

## 4 · Las trampas

- **Confiar en que se puede importar en cualquier app**: el `applicationId` y los modelos cambian; una app puede rechazarlo o leerlo a medias.
- **Actualizar la app antes del respaldo**: si la actualización migra la base de datos y algo falla, el respaldo viejo es tu red.
- **Guardar el respaldo en la misma carpeta que la app**: se borra con ella. Fuera.
- **No versionar**: ten el respaldo de hoy y el de la semana pasada: el de hoy puede estar corrupto.
- **Respaldar solo al final**: un respaldo por semana vale más que uno por año.

---

## 5 · Migrar entre dos forks

- Los forks a veces comparten formato (todos los de la familia Tachiyomi sí).
- Otras veces cambian campos: la pérdida se declara antes de importar (qué se importa y qué se pierde).
- Algunos usan otro `applicationId` para convivir: se pueden tener las dos instaladas y probar.

**Orden seguro:** respaldo en la vieja → instalar la nueva al lado → importar → verificar → solo entonces desinstalar la vieja.

---

## 6 · En esta casa (medido)

- Uno de los issues propios de AniZen (#97) pide exactamente esto a nivel de código: leer el protobuf en streaming y validarlo antes de importar (preflight), porque el respaldo entero en memoria causa OOM en teléfonos de 512 MB de heap.
- El proyecto documenta que el respaldo grande puede matar la app al validarlo (`ProtobufDecoder.populateCache`): se reporta con stack trace, no con «no funciona».

---

## 7 · Ejercicio de hoy

1. Haz un respaldo de tu lector principal. Tamaño: ______ MB.
2. Instálalo en una app compatible (o en el mismo teléfono otra vez). ¿Cuántas series aparecieron? ______
3. ¿Coincide con la app original? Sí / No / Parcial.

Si coincide, duerme tranquilo. Si no, acabas de descubrir por qué se prueba antes de confiar.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 28 · Rastreadores (AniList, MAL, Shikimori): qué comparten y qué no

*Los rastreadores sincronizan tu progreso entre apps y dispositivos. Son útiles… y son empresas con sus reglas. Esto enseña qué guardan, qué comparten y qué decides tú.*

---

## 1 · La idea, con Feynman

Un rastreador es un cuaderno compartido: tú apuntas «capítulo 12 de Naruto leído» y el cuaderno se lo cuenta a todas tus apps.
Hay dos cosas que decide el cuaderno, no tú: qué campos guarda y quién puede leerlos. Por eso conviene saber qué le das antes de conectar tu cuenta.

---

## 2 · Los que más se usan

| Rastreador | Fuerte en | Ojo con |
|---|---|---|
| **AniList** | anime y manga, comunidad grande | su API cambia; los tokens caducan |
| **MyAnimeList (MAL)** | el más antiguo, muchos datos | límites de API estrictos |
| **Shikimori** | comunidad rusa, manga y anime | menos documentación en inglés |
| **Kitsu** | interfaz amable | menos usuarios |
| **Trakt** | series y películas | no es de manga |
| **Simkl, Bangumi, TMDB, Jellyfin** | otros usos | dependiendo de la app |

**Nota**: la app que uses define cuáles soporta: mira su lista real, no la que recuerdas.

---

## 3 · Qué se sincroniza (normalmente)

- Estado de la serie (viendo, completado, en pausa…).
- Progreso por capítulo/episodio.
- Puntuación y notas.
- Fechas de inicio/fin.

Lo que **no** suele sincronizarse: tu biblioteca local, las descargas, tus fuentes o tus marcadores internos. Eso vive en la app (y en su respaldo).

---

## 4 · Lo que decides tú

- **Qué cuenta conectas**: puedes usar la app sin ningún rastreador.
- **Qué datos públicos**: la mayoría permite hacer tu lista privada.
- **Revocar el acceso** desde el rastreador o desde la app cuando ya no lo quieras.
- **Qué apps reciben el token**: cada conexión es un permiso.

---

## 5 · Las trampas

- **Perder la contraseña** del rastreador es perder el progreso de años: 2FA y respaldo del correo, siempre.
- **Token caducado**: la sincronización falla sin avisar. Si no se actualiza la lista, revisa la conexión.
- **Dos cuentas**: el progreso se divide. Elige una.
- **Rastreador caído**: la app debe seguir leyendo local (y lo hace: el rastreador es un extra, no el motor).
- **Privacidad**: tu lista pública dice lo que te gusta. Si no quieres, ponla privada.

---

## 6 · Sincronizar al cambiar de app

1. Conecta el mismo rastreador en las dos apps.
2. En la nueva: importa desde el rastreador (no solo desde el respaldo).
3. Verifica 2–3 series al azar: ¿capítulo correcto?
4. Las fechas y notas pueden no coincidir: se declara.

El rastreador no sustituye al respaldo: uno guarda tu lista pública, el otro tu biblioteca privada. **Los dos.**

---

## 7 · En esta casa (medido)

- Los issues propios de AniZen y ShinKu sobre rastreadores (por ejemplo `SyncChapterProgressWithTrack` en los cambios de ShinKu 2.8.8) demuestran que incluso en proyectos vivos hay fallos reales de sincronización: se reportan con versión, serie y pasos.
- La regla de la casa: no se finge un arreglo; se mide con el rastreador real.

---

## 8 · Ejercicio de hoy

- Rastreador que usas: ______
- ¿Tu lista es pública o privada? ______
- ¿Tienes 2FA en su cuenta? ______
- Última sincronización comprobada: ______

Con eso sabes cuánto de tu historial depende de una cuenta y si la cuidas.

---

# La Bandita 29 · Privacidad en apps de lectura: qué datos salen de tu teléfono

*Una app de manga no necesita saber dónde vives. Esta parte enseña qué sale de tu teléfono, cómo verlo y qué hacer con cada permiso.*

---

## 1 · La idea, con Feynman

Tu teléfono es tu casa; cada permiso es una llave que entregas. Hay llaves razonables (la linterna necesita la luz) y llaves absurdas (la linterna pide tus contactos).
La pregunta útil nunca es «¿es segura esta app?» en abstracto, sino: **¿qué le estoy dejando ver y por qué?**

---

## 2 · Los datos que suelen salir (y por qué)

| Dato | Quién lo pide | ¿Tiene sentido? |
|---|---|---|
| Internet | casi todas | sí: carátulas, capítulos |
| Almacenamiento / medios | lectores | sí: tu biblioteca local |
| Notificaciones | apps de seguimiento | sí, opcional |
| Ubicación | casi ninguna en lectura | **no**: desconfía |
| Contactos / SMS / llamadas | ninguna de lectura | **no**: es bandera roja |
| Cuenta (Google/rastreador) | si conectas sincronización | opcional: decides tú |
| Analítica / anuncios | muchas | no es necesario para leer |

---

## 3 · Cómo lo compruebas tú

**En el teléfono:** Ajustes → Apps → [la app] → Permisos. Ahí ves lo que tiene, y puedes quitárselo.

**En el APK antes de instalar:**
```bash
aapt dump permissions app.apk
```

**En el código (si es open source):**
```bash
grep -rn "INTERNET\|ACCESS_FINE_LOCATION\|READ_CONTACTS" app/src/main/AndroidManifest.xml
```

---

## 4 · Qué hacer con cada permiso

- **Internet**: casi obligatorio para leer online. Si la app funciona offline y pide internet, ¿para qué? (puede ser para anuncios).
- **Ubicación**: niégala en apps de lectura. Si deja de funcionar sin ella, es un mal diseño que merece reporte.
- **Notificaciones**: opcional, útil para saber capítulos nuevos.
- **Contactos/SMS**: nunca.
- **Almacenamiento**: en Android moderno, se da acceso a una carpeta, no a todo.

---

## 5 · Lo que no se ve en el permiso

- **Analítica**: un SDK dentro de la app que manda eventos sin pedir permiso (con internet le basta).
- **Anuncios**: idem.
- **Cuenta de rastreo**: si conectas AniList, la app habla con AniList: es un tercero sabido, pero tercero al fin.

Por eso en apps open source se buscó en el código: `grep -rn "firebase\|analytics\|ads"`.

---

## 6 · Las trampas

- **«Tiene muchos permisos, pero es famosa»**: la fama no justifica permisos.
- **Dar todos los permisos «para que funcione»**: una app bien hecha funciona sin los que no necesita.
- **Modo incógnito de una app**: solo oculta de la app, no de la red (si la red ve la petición, la app no puede ocultarla).
- **VPN = privacidad mágica**: cambia quién ve la IP, no lo que mandas.

---

## 7 · En esta casa (medido)

- AniZen: 18 permisos en su manifest, 0 secretos hardcodeados (medido hoy en su clon). 18 es un número alto que merece revisión, no condena: se lee uno a uno.
- Los tokens de esta casa viven en ficheros `600` y carpetas `700`, y nunca se imprimen: la privacidad empieza por no filtrar lo propio.

---

## 8 · Ejercicio de hoy

Elige tu lector principal:
1. Permisos que tiene: ______
2. Permisos que no necesita: ______
3. Se los quitaste: sí / no
4. ¿Sigue funcionando? sí / no

Ese último dato es el más valioso: prueba si el permiso era necesario de verdad.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 30 · Instalar al lado: applicationId y por qué dos apps no chocan

*Por qué puedes tener dos versiones de la misma app instaladas, cuándo no puedes, y qué pasa con tus datos cuando las tienes.*

---

## 1 · La idea, con Feynman

Cada app lleva un carné único: el `applicationId` (por ejemplo `com.shinku.reader`). Android no deja dos apps con el mismo carné en el mismo teléfono, igual que no hay dos personas con el mismo documento en la misma casa.
Los forks que quieren convivir cambian el carné (`.dev`, `.fork`, `.beta`): entonces son dos apps distintas, con dos carpetas de datos distintas, y se instalan al lado.

---

## 2 · Los tres casos

| Caso | Carné | Qué pasa |
|---|---|---|
| Misma app, actualización | igual | se actualiza encima; conserva datos; exige la **misma firma** |
| Fork con carné cambiado | distinto | convive al lado; **datos separados** |
| Fork sin cambiar carné | igual | choca: «app no instalada» o «firma distinta» |

Ese tercer caso es el clásico: alguien repackageó la app sin cambiar el carné → Android te pide desinstalar la original → pierdes datos si no hay respaldo.

---

## 3 · Cómo lo compruebas

```bash
aapt dump badging app.apk | head -1     # package: name='...'
apksigner verify --print-certs app.apk  # quién la firmó
```

- Mismo nombre + misma firma = actualización.
- Mismo nombre + distinta firma = conflicto (desinstala la otra o no instala).
- Distinto nombre = conviven.

---

## 4 · Consecuencias de tener las dos

- **Datos separados**: lo que lees en una no aparece en la otra. Se migra con respaldo.
- **Doble espacio**: dos copias, dos cachés.
- **Confusión de notificaciones**: dos apps avisando de lo mismo.
- **Actualizaciones separadas**: cada una por su lado.

Para probar un fork sin perder nada, tener las dos un tiempo es lo más seguro; luego se decide.

---

## 5 · Las trampas

- **Desinstalar la original para instalar el fork sin respaldo** → se pierden biblioteca e historial. Respaldo primero.
- **Confundir «versionCode igual» con «misma app»**: el carné manda.
- **Instalar un APK repackageado de un mod**: puede tener el mismo carné y otra firma: conflicto y riesgo.
- **Ajustes del sistema mezclados**: algunas apps comparten cuentas del sistema; no pasa nada, es normal.

---

## 6 · En esta casa (medido)

- kisara usa `com.raen.kisara` (+ `.dev` en dev): puede convivir con Komikku.
- AniZen usa `app.anizen`: convive con Anikku oficial.
- AntiGem usa `ai.antigem` y su versión de desarrollo `ai.antidev`.

Y cuando se cambió un paquete en el kit de diseño, se subió como commit y se leyó de vuelta: los cambios de identidad se documentan.

---

## 7 · Ejercicio de hoy

- App principal: carné ______ firma (primeros 8) ______
- Fork que quieras probar: carné ______
- ¿Conviven? ______
- Respaldo hecho: sí / no

Si el respaldo está hecho, puedes probar sin miedo.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 31 · Apps de pago y «gratis»: la diferencia

*«Gratis» no es un precio: es un modelo de negocio. Esta parte enseña a ver quién paga de verdad y con qué.*

---

## 1 · La idea, con Feynman

Cuando algo «es gratis», pregunta: ¿quién paga el servidor, el desarrollo y la comida del desarrollador?
Hay cuatro respuestas honestas:

1. **Alguien compra**: pago único o suscripción (tú pagas).
2. **Alguien dona**: donaciones o patreon (la comunidad paga).
3. **Alguien mira anuncios**: publicidad (tu atención paga).
4. **Alguien vende datos o servicios**: analítica, cuentas, servicios de pago dentro (tu actividad paga).

Ninguna es «mala» automáticamente: la cuestión es **saber cuál es** y elegir.

---

## 2 · La tabla que lo aclara

| Modelo | Ejemplo típico | Qué das tú | Qué recibes |
|---|---|---|---|
| Pago único | app de escritorio | dinero una vez | app completa |
| Suscripción | nube, streaming | dinero al mes | servicio continuo |
| Gratis con anuncios | apps de tienda | atención | app gratis |
| Gratis con analítica | muchas apps | datos de uso | gratis |
| Freemium | app «pro» | dinero si quieres más | básico gratis |
| Donaciones | proyectos open source | dinero voluntario | software libre |
| Open core | empresa con versión libre | a veces soporte | lo básico abierto |
| Mods «gratis» | canales de APK | riesgo | app ajena modificada |

---

## 3 · Las trampas

- **«Gratis» en una tienda de mods**: hay una razón para que alguien pague el servidor (anuncios, malware, cuentas).
- **Suscripción que no se cancela**: revisa renovaciones.
- **«Para siempre» y luego suscripción**: guarda la versión que pagaste.
- **Anuncios en el lector**: existen; algunos son opcionales con pago único, otros no.
- **Datos como pago oculto**: si no cuesta dinero, mira los permisos.

---

## 4 · Qué mirar antes de pagar

1. ¿Hay versión gratuita que pruebe? (prueba el flujo que usarás)
2. ¿Pago único o suscripción? (lee la letra)
3. ¿Exporta tus datos? (si no, estás atado)
4. ¿Open source? (si sí, puedes continuar incluso si el proyecto muere)
5. ¿Los desarrolladores responden? (issues, actualizaciones)

Pagar por algo que exporta tus datos y está vivo es distinto de pagar por algo que te los secuestra.

---

## 5 · En esta casa (medido)

- La-bandita-archivo se guarda en GitHub público (decidido por el dueño): su licencia es MIT y su contenido CC BY-SA.
- Las herramientas del taller se publican en un repo propio, con licencia declarada.
- Cuando algo no tiene licencia, se anota «solo consulta»: no se usa sin permiso, ni gratis ni pagando.

---

## 6 · Ejercicio de hoy

Elige una app que tengas:
- ¿Pagaste, ves anuncios o diste datos? ______
- ¿Sabías cuál de las tres? ______
- ¿Sus datos se exportan? ______

Si no sabías la primera respuesta, ya has ganado algo con este ejercicio.

---

# La Bandita 32 · Actualizar sin perder la biblioteca

*Actualizar debería ser aburrido. Cuando deja de serlo (desaparecen series, se cierra la app, cambia tu historial) casi siempre hay una causa concreta y una forma de protegerse.*

---

## 1 · La idea, con Feynman

Actualizar una app es cambiar el motor del coche con el coche en marcha: normalmente va bien, pero si algo falla, quieres tener el coche viejo listo para volver.
El respaldo es el coche viejo. Sin él, no hay vuelta atrás.

---

## 2 · La regla de oro

> **Respaldo → actualizar → verificar → (si falla) restaurar.**

En ese orden, siempre. El paso que se salta casi todo el mundo es «verificar»: abrir la biblioteca y contar.

---

## 3 · Qué puede salir mal (y por qué)

| Síntoma | Causa típica |
|---|---|
| La app se cierra al abrir | bug de la versión nueva o migración de base de datos fallida |
| Desaparecen series | cambio en el formato de la biblioteca o fusión de duplicados |
| Historía perdida | migración de campos |
| Descargas corruptas | se borraron al desinstalar |
| «Firma distinta» | instalaste de otra tienda/fork |

Ninguna de estas es «mala suerte»: tienen nombre.

---

## 4 · Cómo se actualiza bien

1. Respaldo completo (ver parte 27) y copia del APK actual.
2. Actualiza desde la **misma** tienda/firma.
3. Abre la app y **cuenta**: series en biblioteca, capítulos leídos en una serie al azar.
4. Usa el respaldo si algo no cuadra: desinstalar e instalar el APK viejo + restaurar.
5. Reporta el fallo con versión vieja → nueva y lo que desapareció.

---

## 5 · Las trampas

- **Actualizar «en automático»** sin respaldo: cómodo hasta que falla.
- **Actualizar con 0% de batería**: en migraciones largas, riesgo de base a medias.
- **Mezclar tiendas**: Play + APK de otro sitio = firma distinta.
- **Borrar el APK viejo**: sin él no puedes volver a la versión que funcionaba.
- **Actualizar una app en beta sin leer qué cambia**: las notas existen por algo.

---

## 6 · En esta casa (medido)

- los issues propios de AniZen, ShinKu y kisara sobre actualizaciones de extensiones existen porque el problema es real: actualizar cientos a la vez congela la app si no hay límite de concurrencia (#122), y una extensión recién actualizada sigue diciendo «actualizar» (#116).
- La regla de la casa para reportar: versión, pasos, error literal, captura, y lo que sí y no se pudo verificar.

---

## 7 · Ejercicio de hoy

Antes de tu próxima actualización:
1. Respaldo hecho: sí / no
2. APK viejo guardado: sí / no
3. Series en biblioteca ahora: ______
4. Tras actualizar, series: ______

Si 3 y 4 coinciden, todo bien. Si no, ya tienes respaldo y número para reportar.

---

# La Bandita 33 · Sistema de comentarios modular: cómo debería ser

*Los comentarios de una app deberían conectarse a muchas comunidades, no a una sola. Esta parte explica qué es un sistema modular y qué pedirle a una app que lo tenga.*

---

## 1 · La idea, con Feynman

Un conector es un adaptador de enchufe: si la app tiene un solo adaptador, solo funciona con un enchufe (por ejemplo, AniList); si es modular, cambias el adaptador y funciona con otros (Shikimori, MAL, Discord...).
Modular no significa «muchos conectores ya», sino «poder añadirlos sin rehacer la app».

---

## 2 · Qué debe tener un sistema modular

- **Una interfaz común**: todos los conectores hablan el mismo idioma (login, leer, publicar).
- **Conectores separados**: cada comunidad en su pieza; si una cae, las demás siguen.
- **Configuración por conector**: elegir cuál usar, activar/desactivar.
- **Errores propios**: «Shikimori no responde» ≠ «no hay internet».
- **Privacidad**: saber a qué servicio se manda qué.
- **Pruebas por conector**: un banco que falle si un conector se rompe.

---

## 3 · La tabla de conectores a desear

| Comunidad | Tiene comentarios por serie | API pública | Estado |
|---|---|---|---|
| AniList | no (foros aparte) | sí | el único que muchas apps conocen |
| Shikimori | sí, tema por serie | sí, y publica | primer candidato real |
| MyAnimeList | foro | API limitada | difícil |
| MangaUpdates | foro | sin endpoint | no |
| MangaBaka | no | su API no expone comentarios | no |
| Discord | canales | bot/API | el más fácil de montar |
| Mastodon / Nostr | federado | sí | ejemplos de comunidad abierta |

Kototoro ya hace algo así con **Nostr**: relés públicos + índices estáticos, sin servidor propio. Es el modelo a imitar.

---

## 4 · Qué pedirle a una app

1. Que el sistema sea de conectores (no un conector suelto).
2. Que se pueda añadir uno nuevo sin tocar los demás.
3. Que los comentarios sean opcionales y privados por defecto.
4. Que cada conector tenga su prueba.

Eso es exactamente lo que piden los issues propios #129 de AniZen («federar comentarios entre conectores en vez de solo AniList») y #72 de ShinKu («primer conector: Shikimori»).

---

## 5 · Las trampas

- **«Modular» de palabra**: si añadir un conector exige tocar 20 ficheros, no es modular.
- **Un conector que lo hace todo**: un solo punto de fallo.
- **Comentarios sin moderación**: cada comunidad tiene sus reglas.
- **Mandar tu identidad a todos**: cada conector, su cuenta y su permiso.

---

## 6 · En esta casa (medido)

- Kototoro: comunidad descentralizada con Nostr e índices estáticos en GitHub Pages, opt-in, con la privacidad en el dispositivo (leído en su `docs/community.md`).
- ShinKu #72: cerrado el 31-dic-2026; el PR #73 del conector se cerró el 15-dic-2026. La propuesta ya tiene una resolución, no sigue abierta.
- AniZen #129: federar comentarios entre conectores (abierto al 31-dic-2026; consultado en la API de GitHub).

---

## 7 · Ejercicio de hoy

Piensa en tu lector:
- ¿A qué comunidad comentas hoy? ______
- ¿Podría conectarse a otra sin rehacerlo? ______
- ¿Qué conector pedirías primero? ______

Con eso tienes una respuesta concreta para su repo de sugerencias.

---

# La Bandita 34 · Una app no arranca: qué hacer en 5 minutos

*La app se abre y se cierra, o se queda en blanco. Antes de desinstalar (y perder todo), esto.*

---

## 1 · El orden que funciona

1. **Fuerza la detención** (Ajustes → Apps → Forzar detención) y vuelve a abrir. Muchos cuelgues son de una sola sesión.
2. **Reinicia el teléfono**. Suena tonto; resuelve más de lo que parece (memoria llena, servicios colgados).
3. **Comprueba el espacio**: sin almacenamiento, la app no puede escribir su base de datos.
4. **Mira la versión**: ¿actualizaste justo antes de romperse? (ver parte 32).
5. **Prueba con otra red**: si solo falla online, es red, no app.
6. **Respaldo ANTES de nada más**: si la biblioteca vive dentro y aún abre a veces, exporta ya.

---

## 2 · Si sigue sin arrancar

- **Restaurar el APK anterior** (si lo guardaste) y el respaldo.
- **Instalar al lado** un fork con otro carné para leer tu respaldo (parte 30).
- **Reportar** con: versión, teléfono, Android, pasos, error literal (o captura), y si la base de datos es grande.

---

## 3 · El error literal importa

- «Se ha detenido» → crash: necesita logcat.
- Pantalla en blanco → a veces es una carga infinita (red/base).
- «No se pudo restaurar» → el respaldo o la versión.
- «Firma no coincide» → otra tienda/fork (parte 30).

Cada mensaje apunta a una causa distinta: no son el mismo problema.

---

## 4 · Las trampas

- **Desinstalar y reinstalar sin respaldo** → biblioteca perdida para siempre.
- **Probar cinco cosas a la vez** → no sabes qué lo arregló.
- **Instalar el APK de otra tienda encima** → firma distinta, conflicto.
- **Dar todos los permisos «por si acaso»** → no arregla un crash y empeora la privacidad.

---

## 5 · En esta casa (medido)

El código 137 (proceso matado por memoria) es el crash más común en teléfonos modestos al restaurar respaldos grandes: la app entera del respaldo se carga en memoria. Se reconoce por el log y se mitiga con respaldos más pequeños o en streaming cuando la app lo soporte.

---

# La Bandita 66 · El sistema de comentarios explicado a quien solo quiere leer

*Los comentarios de las apps de manga conectan lectores con comunidades. Esta parte explica qué pasa cuando comentas, qué se comparte y qué no, sin tecnicismos.*

---

## 1 · La idea, con Feynman

Comentar es como pegar una nota en el tablón de la biblioteca: la escribes, cualquiera la puede leer, y queda ahí. La diferencia con un chat privado: el tablón es público.
Antes de pegar la nota, pregúntate: ¿esto lo puede leer todo el mundo? ¿quiero?

---

## 2 · Qué pasa cuando comentas

1. Escribes el comentario en la app.
2. La app lo manda a la comunidad (AniList, Shikimori, Nostr… según a qué esté conectada).
3. El servicio lo guarda con tu identidad.
4. Otros lectores lo ven en la misma serie.
5. Puede responderse: un hilo.

Cada paso deja rastro en el servicio: no en tu teléfono.

## 3 · Qué comparte y qué no

Normalmente comparte:
- El texto del comentario.
- Tu nombre de usuario en ese servicio.
- La serie y el capítulo.

Normalmente NO comparte:
- Tu historial de lectura (aunque algunos servicios lo infieren si conectas la cuenta).
- Tus descargas.
- Tu biblioteca local (salvo que la subas al rastreador).

Regla: lee qué pide la app cuando conectas la cuenta. Ese permiso es tu firma.

## 4 · Las comunidades, comparadas

| Comunidad | Lo que verás |
|---|---|
| AniList | hilos por serie, foro aparte para manga |
| Shikimori | tema por serie, comunidad rusa |
| MAL | foro clásico |
| Discord | el chat del proyecto, no por serie |
| Nostr (Kototoro) | federado: relés públicos, sin servidor dueño |

Cada una con sus costumbres y su idioma.

## 5 · Las trampas

- **Comentar con datos personales** (teléfono, ubicación): el tablón es público.
- **Pensar que es privado** porque está dentro de la app: no lo es.
- **Contestar a un bot**: algunos comentarios automáticos parecen humanos.
- **Creer que borrar en la app borra en el servidor**: a veces sí, a veces queda.
- **Un solo conector**: si la app solo habla con una comunidad, tus comentarios viven solo ahí (por eso se pide un sistema modular).

## 6 · En esta casa (medido)

- Los issues propios de AniZen y ShinKu piden federar comentarios entre conectores en vez de uno solo, y un primer conector de Shikimori con pruebas.
- La comunidad de Kototoro (Nostr + índices estáticos) es el modelo medido de sistema abierto: opt-in y con la privacidad en el dispositivo.
- En esta casa, antes de publicar algo en un issue público se quitan tokens y datos: lo medido se comparte, lo privado no.

## 7 · Ejercicio de hoy

Piensa en tu último comentario en una app:
1. ¿Dónde quedó? ______
2. ¿Lo puede borrar? ______
3. ¿Qué datos tuyos llevaba? ______

Con las tres respuestas ya sabes qué firmaste.

---

# La Bandita 67 · Imágenes: formatos y por qué una app se cierra con fotos enormes

*Una página de manga es una imagen. Una ilustración de 8.000 × 8.000 píxeles puede ocupar cientos de MB en memoria. Esto explica los formatos, la memoria y por qué el 137 aparece justo al abrir la imagen.*

---

## 1 · La idea, con Feynman

Una imagen es una cuadrícula de puntos. Cada punto tiene un color (4 bytes en RGBA). Por eso, al descomprimirla:
- ancho × alto × 4 bytes = memoria.
- 8.000 × 8.000 × 4 = 256 MB. En un teléfono con heap de 512 MB, una sola imagen es la mitad.

El archivo comprimido (JPG/PNG/WebP) pesa poco; el bitmap en memoria pesa muchísimo. Es la diferencia entre un libro doblado y el libro abierto en la mesa.

---

## 2 · Los formatos, en claro

| Formato | Bueno para | Ojo |
|---|---|---|
| PNG | dibujos exactos, transparencia | pesa más que JPG |
| JPG | fotos, portadas | pierde calidad cada vez que se guarda |
| WebP | todo, más pequeño | soporte depende de Android |
| AVIF | fotos pequeñas | decodificación más cara |
| JXL | futuro, buena calidad | soporte raro |
| CBZ | carpeta de imágenes comprimida | es un ZIP de páginas |

## 3 · La memoria, con números reales

- Una página de 2.000×3.000: 24 MB en RGBA (2.000 × 3.000 × 4).
- Diez páginas así: 240 MB.
- Un teléfono con 512 MB de heap: no caben 20.

Por eso los lectores serios trocean en bandas o submuestrean (decodifican a menos resolución de la que sobra): gastan solo lo que la pantalla dibuja.

## 4 · Qué hace una app bien

- Muestrear a la resolución de la pantalla (no 8K para una pantalla de 1080p).
- Trocear páginas largas (bandas).
- Reciclar bitmaps al pasar la página.
- Usar hardware (GPU) cuando puede.
- No tener la página entera + todas las bandas a la vez.

## 5 · Las trampas

- **«Tengo 8 GB de RAM, ¿por qué se cierra?»**: el heap por app es aparte.
- **Convertir a PNG fotos enormes**: peor.
- **Guardar el doble (original + decodificado)**: doble memoria.
- **Confundir el tamaño del archivo con el de la memoria**: el .jpg de 2 MB puede ser 200 MB en pantalla.

## 6 · En esta casa (medido)

- ShinKu trocea páginas en bandas de ~4 MB (`STRIP_BYTES`) y tiene `MAX_PAGE_BYTES` de 128 MB, justo para esto (issue #75 abierto con 9 puntos medidos).
- El OOM al restaurar respaldos: el mismo enemigo (cargar todo antes de procesar).
- Las muestras de la casa (46 KB con 27 KB útiles): el tamaño del archivo no dice la calidad.

## 7 · Ejercicio de hoy

Abre una imagen tuya con una app de propiedades (o `file imagen.jpg`):
- Dimensiones: ______ × ______
- Memoria en pantalla (ancho × alto × 4): ______ MB
- ¿Tu teléfono podría con 10 a la vez? ______

---

# La Bandita 68 · Metadatos: cómo una app organiza tu biblioteca

*Título, autor, portada, estado, categoría, fecha… todo eso son metadatos: datos sobre tus obras. Entenderlos explica por qué una serie aparece dos veces o por qué no encuentra lo que buscas.*

---

## 1 · La idea, con Feynman

Un manga es el libro; sus metadatos son la ficha de la biblioteca: quién lo escribió, cuántos tomos, en qué estante, si lo leíste.
La app decide con la ficha: si dos fichas son iguales, junta; si difieren, separa.

---

## 2 · Los metadatos que usa una app

- Identidad: título, autor, artista, fuente y su identificador de serie.
- Estado: siguiendo, leído, pendiente, abandonado.
- Capítulos: número, fecha, páginas, marcador.
- Categorías y etiquetas propias.
- Portada y descripción (de la fuente).
- Fechas: añadido, actualizado, último leído.

## 3 · Por qué aparecen duplicados

1. La misma serie en dos fuentes (dos extensiones) → dos fichas.
2. La fuente cambió el título → nueva ficha.
3. Tú la añadiste dos veces.
4. La migración de una app a otra creó una nueva.

Por eso la fusión de duplicados existe: junta fichas que son la misma obra. Y por eso una detección por «el título contiene al otro» falla: *Naruto* y *Naruto: Boruto* son distintas.

## 4 · Cómo buscar bien

- Busca por el título original (no el traducido) y por autor.
- Si no aparece: prueba en el catálogo de otra fuente.
- Si aparece dos veces: mira la fuente de cada ficha antes de fusionar.

## 5 · Las trampas

- **Fusionar a ciegas**: pierdes capítulos de una obra distinta.
- **Cambiar de fuente sin respaldo**: la biblioteca se pierde.
- **Etiquetas enormes**: una categoría con 5.000 entradas va lenta sin índice.
- **Títulos repetidos**: *Naruto* hay varios (manga, anime, novelas): el autor desempata.

## 6 · En esta casa (medido)

- El issue #74 de ShinKu: la detección por subcadena daba 5 falsos positivos y 1 falso negativo en 8 pares reales.
- AniZen #111 y #123: la misma extensión listada dos veces si dos repos firmas distintas.
- El respaldo y migración: se preservan los `@SerialName` heredados para no perder campos al importar.

## 7 · Ejercicio de hoy

Abre tu biblioteca:
1. Una serie que aparezca dos veces: ______
2. ¿Por qué crees que se duplicó? ______
3. ¿Fusionarías sin mirar la fuente? ______

---

## 8 · Cómo se exporta la biblioteca con sus metadatos

Un respaldo no es solo la lista de títulos: lleva estado, capítulos, marcadores, categorías.

Antes de exportar:
- cuenta tus series (Ajustes o la pantalla de biblioteca),
- anota categorías y series en curso,
- elige el formato que la app destino pueda leer.

Después de importar, verifica con la misma cuenta:
- series: antes ______ / después ______
- categorías: antes ______ / después ______
- una serie al azar: ¿el capítulo leído coincide?

Si los números no cuadran, no borres la app vieja: vuelve a exportar e importar. Un respaldo sin verificar es una esperanza, y la verificación son estos tres números.

Y una nota de método: cuando compares, hazlo en el mismo momento. Si verificas a mano en dos sesiones distintas, el «después» puede haber cambiado por una sincronización del rastreador y culparás al respaldo de algo que no hizo. Un número con su hora vale más que dos números sin fecha.

La regla de la casa lo resume: se mide, se fecha y se declara; lo que no se midió, no se escribe.

Y si dudas de un número, vuelve a medirlo: repetir la medición es más barato que discutir sobre ella, y siempre deja una fecha nueva que citar.


---

## ❓ Preguntas frecuentes

**1 · ¿Puedo copiar un proyecto open source?**
Depende de su licencia: MIT/Apache casi siempre sí con aviso; GPL/AGPL exigen que tu versión también sea libre. Sin licencia: solo consultar.

**2 · ¿Es legal espejar un repo?**
Si su licencia lo permite y conservas atribución y condiciones, sí. Para analizar, mejor un clon local sin publicar.

**3 · ¿Por qué no puedo copiar el icono?**
Porque el icono es marca y suele tener derechos distintos al código. Se copia el patrón, no la marca.

**4 · ¿Un fork debe cambiar el nombre?**
Sí, casi siempre: el proyecto original lo pide en su guía de contribución, y evita confusión.

**5 · ¿Mi respaldo de una app sirve en otra?**
A veces: depende del formato y del paquete. Se prueba en la app nueva antes de borrar la vieja.

**6 · ¿Qué hago si un enlace de la guía muere?**
Se anota, se busca la fuente alternativa (como el enlace de DarshanComputing, sustituido por su sitio oficial) y se actualiza con fecha.

## 🔗 Enlaces

- https://github.com/fmhy/FMHYedit (el wiki de referencia de recursos, clonado para consulta)
- https://f-droid.org (tienda de apps open source)

## 📎 Apéndice · cómo se verifica esta pieza

- **Longitud**: `wc -m` sobre la publicación entera; el rango de la casa es 40.000–62.000 y el tope de WhatsApp 63.000.
- **Enlaces**: cada URL citada se abre hoy con `curl -o /dev/null -w '%{http_code}'`; una que responda 404 se anota y se busca sustituto, no se borra sin más.
- **Molde**: `python3 herramientas/validar_publicacion.py publicacion.md` ejecuta las 13 comprobaciones (cabecera, mapa real, firma, notas fechadas…).
- **Datos de «en esta casa»**: salen de los informes de auditoría del taller (`_informes/`), fechados; si un dato no se midió, no se escribe.
- **Corrección**: toda errata se corrige de forma visible, con nota fechada, y en la pieza gemela el mismo día.

---

—¿Y cuántas palabras tiene que tener una guía??
—Las que hagan falta para que puedas comprobarla; ni una más.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el que conserva el origen de lo que copia no se pierde a sí mismo.

---

**Nota del corte (14-dic):** tercera publicación, abierta con las partes 23 y 24; crece con las próximas partes hasta el rango de la casa.
**Nota de verificación final (14-dic):** medida con `wc -m` y validada con `validar_publicacion.py` antes de darla por publicada.

## 🧪 Lo que se probó
- `wc -m`: 40.478 caracteres (por debajo del mínimo nuevo de 50.000).
- Sus 3 URLs comprobadas el 15-dic: 2 vivas; 1 era un ejemplo de código (`github.com/original/proyecto.git`), sustituido por el marcador `OWNER/REPO`.

## ⚖️ Veredicto
Afirmable: los casos citados salen de auditorías fechadas. Hipótesis: las prácticas propuestas ayudan. No se sabe: si los proyectos citados cambian sus enlaces.

## 🕳️ Huecos declarados
- Longitud por debajo del mínimo nuevo.
- Las políticas de terceros (Meta) pueden cambiar: se re-consultan.

## 🔁 Actualización
Medida el 14-dic-2026. Vigencia del dato: 30 días.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 03 · El ecosistema open source
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 03 · El ecosistema open source
- 🪞 **espejo o copia** · 1 vez/veces · primera vez en: Publicación 03 · El ecosistema open source
- ⚖️ **veredicto** · 2 vez/veces · primera vez en: Publicación 03 · El ecosistema open source
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 03 · El ecosistema open source
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 03 · El ecosistema open source
- 💓 **firma de la casa** · 7 vez/veces · primera vez en: 6 · Ejercicio de hoy
- 📎 **adjunto** · 1 vez/veces · primera vez en: 📎 Apéndice · cómo se verifica esta pieza
- 🧪 **prueba o medición** · 1 vez/veces · primera vez en: 🧪 Lo que se probó
- 🕳️ **hueco declarado** · 1 vez/veces · primera vez en: 🕳️ Huecos declarados
- 🔁 **actualización o repetición** · 1 vez/veces · primera vez en: 🔁 Actualización

Este índice se genera del texto de la pieza (`anotar_emojis.py`): no se copia de otra lista.


**Nota de la versión privada (15-dic):** 0 enlace(s) se citan por nombre por no ser fuente oficial; la lista completa está en la versión pública.

## Cobertura de formatos de lectura y video: manga, manhwa, manhua, doujinshi, comics, novelas ligeras, novelas visuales, anime, donghua, series, películas, doramas, +18 (animado y real)

Esta pieza **cuenta paquetes en español por sede, no formatos**: el índice de cada sede declara idioma (o nombre de idioma), no el formato de la obra. La distinción de formato se anota **solo cuando el propio índice o el nombre del paquete/fuente la declaran**, con la misma vara que el tipo de fuente: es una anotación de esta casa, no una certificación.

| Categoría | ¿Qué cubre en esta pieza? | Dónde se ficha | Nota metodológica |
|---|---|---|---|
| **Manga** | Obras de historieta japonesa (shonen, seinen, shojo, josei, kodomo, 4-koma, etc.) | Tabla manga (público, META, PRIVADA) | Formato genérico del catálogo; se anota **(manga)** solo cuando el nombre del paquete lo sugiere o el índice lo declara. |
| **Manhwa** | Historieta coreana (webtoon vertical, formato tradicional) | No declarado por ningún paquete en español al corte | Hueco: ningún paquete de la pieza declara *manhwa* en su nombre ni en `language`. Quien lo busque debe revisar la lista de fuentes de cada paquete. |
| **Manhua** | Historieta china | SamuraiScan (`manhuaonline`) | Único caso con **(manhua)** explícito en el nombre del paquete. |
| **Doujinshi** | Comics de aficionados, obras derivadas, fan-works (incl. adulto) | E-Hentai, Hitomi (sede menor Cursed) | Anotado **(doujinshi)** + contenido adulto declarado. No certifica autoría ni legalidad. |
| **Comics** | Cómics occidentales, indie, formato página | Mangas Sin Censura, Lector Hentai, orígenes MangaDex | Sin declarar salvo lo que diga el índice; **doujinshi son comics de aficionados** por definición. |
| **Novelas ligeras (LN)** | Texto fluido con ilustraciones, típicamente serializado | Tabla novelas (público, META, PRIVADA) | Índice LNReader no declara formato por plugin; se infiere del nombre del plugin. |
| **Novelas visuales (VN)** | Texto + imágenes + decisiones (ren'ai, ADV, NVL) | No hay plugins específicos declarados en español | Hueco: ningún plugin de novela declara *visual novel* en su identificador. |
| **Anime** | Animación japonesa (TV, OVA, ONA, película, especial) | Tabla anime (público, META, PRIVADA) | 45 paquetes dedicados `.es.` en Project Nox; formato implícito en `animeextension`. |
| **Donghua** | Animación china | MundoDonghua | Anotado **(fansub)** por ser animación; índice no distingue donghua vs anime. |
| **Series / Películas** | Video live-action, cine, TV general | Cine24h, CineCalidad, Cuevana, PelisPlusHD, etc. | Anotados **(agregador)** por ser video no-animado genérico. |
| **Doramas** | Drama live-action asiático (K-drama, J-drama, C-drama) | AsiaLiveAction, Doramasflix, Doramasyt, EnNovelas, Pandrama | Anotados **(agregador)**; no hay fansub dedicado en la pieza. |
| **+18 Animado** | Hentai, ecchi, animación adulta | Hentaijk, Hentaila, HentaiTk, Samato's Den, TioanimeH, VeoHentai | Anotados **(fansub)** + contenido adulto declarado. |
| **+18 Real** | Video adulto live-action | LocoPelis, MhdFlix, Latanime (parcial) | Anotados **(agregador)** + contenido adulto declarado. |

**Principios de esta casa:**
1. **Formato ≠ procedencia ≠ autorización.** La anotación de formato (ej. *manhua*) no certifica la región de la obra ni su licencia. Un paquete puede traer manhua chino traducido por un fansub español y publicarse en una sede sin licencia.
2. **Evidencia del índice.** Solo se anota lo que el índice declara (`language`, nombre de paquete, `content_type` si existe) o lo que el nombre del paquete/fuente hace explícito. La ausencia es un **hueco declarado**, no una afirmación negativa.
3. **Separación de columnas.** El formato se anota aparte del **tipo de fuente** (oficial/fansub/scanlation/agregador) y del **contenido adulto**, porque cada pregunta tiene su propia evidencia en el índice.
4. **Manhwa pendiente.** Al corte, **ningún paquete en español declara *manhwa* ni *webtoon coreano***. Quien lo busque debe inspeccionar la lista de fuentes de cada paquete o recurrir a lectores especializados (ej. Neko para MangaDex, que sí trae manhwa).
5. **Novelas visuales.** El catálogo LNReader no distingue LN de VN en sus plugins; se ficha todo como novela ligera salvo que el nombre del plugin declare *visual novel* (ninguno lo hace hoy).

## Censo del Proyecto Nox — Extensiones en español

**Corte:** 1 de enero de 2027, 07:45 AST · **Fuentes:** índices del día de ProjectNox-org (manga-extensoes, anime-extensoes, novel-extensoes).

### Resumen global
- Total en español, todos los índices de ProjectNox-org: manga **152** + anime **45** + novela **25** = **222**.
- Dedicadas (.es.): manga 143, anime 45, novela 25 → **213**
- Alcance general (.all.): manga 9, anime 0, novela 0 → **9**
- Adulto (nsfw=1): manga 37, anime 10, novela 0 → **47**
- Versiones: manga 1.6.0 a 1.6.9 · anime 16.115 a 16.86 · novela 1.0.0 a 2.5.0
- Idiomas de fuentes manga: es (155), en (7), pt-BR (5), fr (2), tr (1), ru (1), de (1), th (1). Anime: es (46). Novelas: Español (25).
- Fuentes por entrada (manga): mínimo 1, máximo 5, media 1.1.

Ver detalle completo por extensión en `25-censo-project-nox-espanol.md`.
