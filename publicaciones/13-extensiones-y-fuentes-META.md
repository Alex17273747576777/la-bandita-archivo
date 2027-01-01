# Publicación 13 · Extensiones y fuentes: el motor del contenido

⏱️ Tiempo estimado de lectura atenta: 42–45 minutos

La Bandita · 16 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 1 · Tus copias, contadas
├── 2 · Ejemplo concreto de la casa
├── 3 · Qué NO cuenta como copia
├── 4 · Cuándo probar
├── 5 · En esta casa (medido)
├── 6 · Ejercicio de hoy
├── 1 · Qué viaja bien
├── 2 · Qué no viaja
├── 3 · El plan sin ataduras
├── 4 · Las trampas
└── 5 · En esta casa (medido)

## ⚡ En una página

**Qué es.** La decimotercera guía: cómo una app de manga/anime obtiene de verdad el contenido, a través de extensiones y fuentes, explicado desde cero.

**Qué se verifica aquí.** Las afirmaciones sobre la API de extensiones salen del árbol real de los proyectos (los paquetes congelados `eu.kanade.tachiyomi.source.*`) y de la documentación de sus repos, con fecha.

**Qué se aprende.** Qué hace una extensión por dentro (pedir, parsear, devolver imágenes), cómo se instala y se depura una, y qué significa «compatible» entre apps.

**A quién le sirve.** A quien quiere entender por qué una fuente deja de funcionar, y a quien se plantea escribir su primera extensión.

**Qué NO encontrarás.** Código de extensiones ajenas copiado, ni la promesa de que cualquier extensión funciona en cualquier app: la compatibilidad se mide.

---

# La Bandita 210 · 3-2-1 en la práctica (con números)

*La regla 3-2-1 suena abstracta: 3 copias, 2 soportes, 1 fuera. Con números y ejemplos deja de ser un eslogan.*

## 1 · Tus copias, contadas
- Copia 1: el original (el teléfono).
- Copia 2: un disco o tarjeta (o el PC).
- Copia 3: la nube (o un disco en otra casa).

3 copias, 2 tipos de soporte (no dos copias en el mismo teléfono), 1 fuera de casa.

## 2 · Ejemplo concreto de la casa
| Copia | Dónde | Qué |
|---|---|---|
| 1 | el teléfono | la biblioteca viva |
| 2 | `~/respaldos` (zip + sha256) | el archivo y la guía |
| 3 | el repo GitHub privado/público | los textos versionados |

La 1 y la 2 están en el mismo aparato: por eso la 3 (el repo remoto) es la que hace la regla completa. Un apagón no quita GitHub.

## 3 · Qué NO cuenta como copia
- Dos carpetas en el mismo disco.
- Un respaldo que no se puede restaurar.
- «Sincronizar» la misma carpeta (si borras, se borra).

## 4 · Cuándo probar
- Una vez al mes: restaurar algo (parte 203).
- Tras cada cambio grande de la biblioteca.
- Antes de borrar o migrar (siempre).

## 5 · En esta casa (medido)
- zip del archivo (92 MB, 19.289 entradas, sha256) + clon git + repo remoto: tres copias y una fuera.
- Antes de tocar nada del archivo viejo, se verificó el respaldo.

## 6 · Ejercicio de hoy
Dibuja tus tres copias:
1. ______ 2. ______ 3. ______
¿Están en dos soportes? ¿Una fuera de casa? Si no, ¿cuál te falta?

---

# La Bandita 211 · Leer en cualquier dispositivo (sin atarte)

*Tu biblioteca y tus marcadores deberían seguirte al teléfono nuevo, a la tableta o al ordenador. Esto explica qué sí viaja y qué no.

## 1 · Qué viaja bien
- Archivos (CBZ, PDF, imágenes): copiándolos.
- Respaldos estándar (protobuf/JSON): entre apps compatibles.
- Rastreadores (AniList/MAL): tu progreso público.
- Texto y notas: en la nube que elijas.

## 2 · Qué no viaja
- Descargas internas de una app (su carpeta privada), sin copiarlas.
- Ajustes no exportados.
- Cachés (no hace falta).

## 3 · El plan sin ataduras
1. Biblioteca en formato estándar + archivos originales.
2. Respaldo cifrado en tu nube (parte 201).
3. Progreso también en un rastreador (opcional).
4. Una app nueva: importar y verificar.

## 4 · Las trampas
- Depender de una sola app (si muere, ¿qué queda?).
- Formatos raros sin exportación.
- Copiar solo la base de datos sin su clave.

## 5 · En esta casa (medido)
- Los respaldos entre apps compatibles existen pero con pérdidas declaradas (Kotatsu, Usagi, Kototoro).
- El formato `.tachibk` es de la familia Tachiyomi; JSON/ZIP de otras.
- applicationId distinto = dos apps instaladas al lado (parte 30).

## 6 · Ejercicio de hoy
1. App actual: ______ 2. ¿Exporta todo? ______
3. Dónde guardas la copia: ______ 4. La has probado en otra app: ______

---

# La Bandita 212 · Compartir tu biblioteca (con cuidado)

*Prestar un manga a un amigo es normal; compartir tu cuenta o tu carpeta entera, no. Esto separa lo uno de lo otro.*

## 1 · Qué se puede compartir
- Un fichero suelto (un capítulo) que sea tuyo o libre.
- Una lista de recomendaciones (no los archivos).
- Un respaldo **tuyo** en un dispositivo de confianza.
- Extensiones abiertas (sus repositorios públicos).

## 2 · Qué NO se comparte
- Tu cuenta de rastreador (es tuya: puede pausarse de un dispositivo).
- Tu biblioteca entera con cuentas y tokens (se filtra sin querer).
- Obras con derechos (compartir copias no autorizadas no es legal).
- Datos personales en capturas (nombres, correos, ubicación).

## 3 · Pasar un capítulo suelto
1. Comprueba que es legal (libre, tuyo o con permiso).
2. Quita metadatos si lleva datos personales (parte 198).
3. Envíalo por un canal que espere: el tamaño importa.
4. Di qué es (título, autor) para que el otro decida.

## 4 · Respaldar para otro dispositivo TUYO
- Cifrado (parte 202).
- Contraseña por otro canal (no junto al archivo).
- Restaurar y verificar (parte 203).

## 5 · Las trampas
- Compartir la carpeta de la app con tokens dentro.
- Mandar un ZIP sin contraseña a un chat público.
- Publicar un respaldo con tu nombre completo dentro.
- Instalar extensiones de un repo desconocido «de un amigo».

## 6 · En esta casa (medido)
- Los tokens viven fuera de los repos, con permisos 600/700, y nunca se imprimen.
- Un respaldo se lee de vuelta antes de declararlo hecho.
- Las extensiones son código de terceros: se evalúan como cualquier app (parte 89).

## 7 · Ejercicio de hoy
Antes de compartir algo hoy:
1. ¿Es legal lo que comparto? ______
2. ¿Lleva datos míos? ______
3. ¿Lo cifro? ______
4. ¿Lo he probado al recibirlo? ______

---

# La Bandita 213 · Mantener la biblioteca viva (rutina mensual de 30 minutos)

*Una biblioteca se mantiene como un jardín: poco y a menudo. Treinta minutos al mes evitan la tarde perdida.*

## 1 · La rutina (30 min)

1. **Respaldo del mes** (5 min): ejecuta el script (parte 209) y lee la salida.
2. **Restauración de prueba** (10 min): restaura en un dispositivo o carpeta limpia (parte 203) y compara números.
3. **Limpieza de duplicados** (5 min): hash (parte 200) y revisa antes de borrar.
4. **Actualizar apps** (5 min): lee qué cambia; no en automático sin respaldo.
5. **Inventario** (5 min): hash nuevo y compara con el del mes pasado (parte 208).

## 2 · Las señales de alarma
- El respaldo pesa menos que el mes pasado (¿se perdió algo?).
- Más de X duplicados nuevos en un mes (¿la app guarda dos veces?).
- Un error nuevo en el log al abrir.
- Una app sin actualizar hace meses (¿viva?, parte 17).

## 3 · Qué anotar
```
2026-12-15 · respaldo 92 MB OK · restauración: 350 series (antes 350) · duplicados: 12 → 3
```

Una línea al mes: en un año sabes exactamente cómo evolucionó tu biblioteca.

## 4 · En esta casa (medido)
- El archivo: respaldo verificado (19.289 entradas), clon git y sha256.
- La guía: versiones con fecha y validadores.
- El taller: retomar.sh al volver de cada pausa (verifica entorno y publicaciones).

## 5 · Las trampas
- Hacerlo «cuando haga falta» (nunca).
- Correr todo en una noche agotado.
- No anotar el resultado.
- Borrar sin revisar.

## 6 · Ejercicio de hoy
Agenda el día 1 de cada mes: «rutina de biblioteca». Pon una alarma ahora (es el único paso que falla).

---

# La Bandita 214 · Tu biblioteca, para siempre (el resumen)

*Cierre de la publicación: todo lo aprendido en una página que puedes releer en cinco minutos.*

## 1 · Los cinco mandamientos
1. **El original no se borra** (se convierte aparte).
2. **3-2-1**: tres copias, dos soportes, una fuera.
3. **El respaldo se prueba** (restaurar, con números).
4. **Cifra lo que sale** (y guarda la llave aparte).
5. **Anota**: una línea al mes con fecha y tamaño.

## 2 · El kit mínimo
- Un script de respaldo con verificación (parte 209).
- Un lugar fuera (nube o disco) (parte 201).
- Un inventario con hash (parte 208).
- Una rutina mensual (parte 213).

## 3 · La tabla de decisiones
| Situación | Haz |
|---|---|
| Voy a migrar de app | respaldo → instalar al lado → importar → verificar |
| Voy a borrar algo | hash + comparar + copia |
| Archivo raro | revisar antes de usar |
| Fichero corrupto | otra copia primero, reparar después |
| Compartir | legal, cifrado, sin datos personales |
| Nube | copia, no la única |

## 4 · Lo que esta serie midió
- 11 publicaciones de la guía, 10 completas en rango y la 06 declarada corta por falta de hechos.
- Todas con el molde (13 comprobaciones) y el comprobante de contenido.
- 267+ ficheros en el repo de la guía, leídos de vuelta al subir.

## 5 · La última regla
La biblioteca no se pierde por el desastre: se pierde por lo pequeño sin hacer (una copia, una fecha, una prueba). Haz lo pequeño hoy.

## 6 · Nota final de la serie

Es tu memoria de lectura: cuídala con un respaldo, una fecha y una prueba al mes; si un día se pierde, la parte 217 tiene el plan de rescate. Hoy, con esto, empieza: la costumbre de cuidarla es lo único que viaja contigo al cambiar de teléfono.

---

# La Bandita 215 · Leer sin conexión (modo avión y viajes)

*Parte de tener biblioteca es poder leer donde no hay red: en el metro, en el avión, en el monte. Prepararse antes es todo.*

## 1 · Antes de salir
1. Descarga lo que vas a leer (capítulos completos).
2. Abre cada uno una vez con red (algunas apps cargan la portada al abrir).
3. Comprueba el modo avión: que siga leyendo.
4. Respaldo rápido (por si el viaje incluye accidentes).

## 2 · Qué suele fallar sin red
- Extensiones que necesitan el sitio (no hay capítulos nuevos).
- Carátulas que no se cachearon.
- Rastreadores (sin sincronizar; no pasa nada).
- Comentarios y comunidad (no cargan).
- Actualizaciones (mejor no).

## 3 · Qué sí funciona
- Capítulos descargados.
- Biblioteca local e historial.
- Marcadores y notas.
- Ajustes del lector.

## 4 · En un viaje largo
- Descarga el doble de lo que crees que leerás.
- Baja la calidad si el almacenamiento aprieta.
- Lleva un respaldo en la nube antes de irte.

## 5 · Las trampas
- Confiar en «streaming» sin red (no hay).
- Descargar solo la portada.
- Salir sin cargar el teléfono (obvio, pero pasa).

## 6 · En esta casa (medido)
- El modo avión se probó con la app de lectura: los capítulos descargados se leen sin red.
- La verificación de enlaces usa red: sin ella se declara «sin medir», no «muerto» (parte 170).

## 7 · Ejercicio de hoy
Antes de tu próximo viaje sin red:
1. Capítulos descargados: ______
2. Probados en modo avión: sí/no
3. Respaldo hecho: sí/no

---

# La Bandita 216 · Elegir lector: los criterios finales

*Has visto formatos, respaldos, duplicados y rutinas. Con todo eso, la decisión final en una tabla.*

## 1. Los siete criterios (con peso)
| Criterio | Peso | Cómo se mide |
|---|---|---|
| Lee tus formatos | alto | abre tu biblioteca real |
| Respaldos estándar | alto | exporta/importa hoy |
| Activo (hoy) | alto | último push, issues |
| Sin permisos raros | medio | manifest |
| Rápido con 10.000 | medio | tu cronómetro |
| Fuentes que usas | medio | su catálogo hoy |
| Comunidad | bajo | dónde preguntar |

## 2. La tabla de bolsillo
```
                    A     B
formatos            _     _
respaldos           _     _
activo              _     _
permisos            _     _
rápido              _     _
fuentes             _     _
comunidad           _     _
TOTAL               _     _
```

## 3. La regla de oro
Si dos empatan: la que exporte tus datos y sea open source. Esas dos no se negocian (te atan o te liberan).

## 4. Antes de decidir
- Instálala al lado si puedes (parte 30).
- Importa tu respaldo (parte 204).
- Úsala una semana.
- Solo entonces borra la otra.

## 5. En esta casa (medido)
- AniZen, ShinKu, Kototoro y kisara se audit-an con criterios, no con estrellas.
- El veredicto de AniZen: vivo y bien documentado, débil en pruebas (0 de 6 workflows las ejecutan).
- Kisara: inestable por R8 en beta/estable (documentado por el propio proyecto).

## 6. Ejercicio de hoy
Rellena la tabla con dos lectores que tengas o conozcas y decide:
1. Ganador por números: ______
2. ¿Cambiarías? ______
3. Primer paso seguro: ______

---

# La Bandita 217 · Emergencia: «mi biblioteca desapareció»

*El susto más grande: abres la app y no hay nada. Casi siempre se recupera. Estos son los pasos, en orden, sin hacer nada irreversible.*

## 1 · Primero: no hagas nada que borre
- No desinstales.
- No borres datos de la app.
- No la actualices ahora mismo.

## 2 · Comprueba lo básico
1. ¿Estás en el perfil/usuario correcto de la app?
2. ¿Cambió la app (actualización) justo antes?
3. ¿Es una categoría oculta o un filtro activo («solo leídos», «búsqueda vacía»)?
4. ¿Cambiaste de almacenamiento (SD) o de carpeta?

## 3 · Recupera con respaldo (el camino bueno)
1. Busca tu último respaldo (zip/tachibk/JSON) y su fecha.
2. Ajustes → Datos → Restaurar → elige el archivo.
3. Verifica los números (series, capítulos, categorías).
4. Si falla: prueba uno anterior (a veces el último está a medias).

## 4 · Si no hay respaldo
- Mira si la app guarda copias automáticas (muchas sí, en su carpeta).
- Revisa la carpeta de la app (con permisos) por ficheros .bak, .db, .zip.
- ¿Tienes la app en otro dispositivo con rastreador sincronizado? Importa desde el rastreador.
- Último recurso: recuperar la base de datos (sqlite) con herramientas de recuperación, si no está corrupta.

## 5 · Lo que NO se debe hacer
- Restaurar el respaldo de OTRA app esperando que funcione (a veces, pero puede mezclar).
- Instalar encima otra versión sin respaldo.
- Asumir «se borró todo» sin mirar carpeta y rastreador.

## 6 · Después: prevenir
- Respaldo automático mensual (parte 209).
- Restauración probada (parte 203).
- Progreso también en un rastreador (parte 28).

## 7 · En esta casa (medido)
- Un respaldo grande puede matar la app al restaurarse (OOM): usa respaldos más pequeños o una versión con streaming.
- Se comprobó que restaurar un respaldo entre apps compatibles funciona, con pérdidas declaradas.
- Los formatos más comunes: .tachibk (protobuf), JSON/ZIP.

## 8 · Ejercicio de hoy
Simula el susto (en una copia):
1. Copia tu biblioteca a un sitio seguro.
2. Borra un registro de prueba.
3. Restaura del respaldo.
4. Verifica que volvió.

## 9 · Preguntas del susto

**¿Y si el respaldo también falla?** Prueba uno anterior; si ninguno abre, recupera la base de datos (con ayuda técnica) antes de desinstalar. **¿Desinstalar arregla algo?** Casi nunca: borra justo lo que quieres recuperar. **¿Cuánto tarda?** Minutos en un respaldo normal; si la app se cierra al restaurar, trocea o usa otra versión. **¿Pierdo las descargas?** Suelen vivir en otra carpeta: respáldalas aparte antes de tocar nada.

---

# La Bandita 218 · Una extensión por dentro (sin ser el autor)

*Qué hace exactamente el paquete que le da contenido a tu app: pedir, leer y devolver. En claro.*

---

## 1 · La idea, con Feynman

Una extensión es un traductor con tres encargos:
1. **Pedir** la página al sitio (como un navegador).
2. **Leer** lo que le interesa (título, capítulos, imágenes).
3. **Devolver** esos datos en el formato que la app entiende.

Si el sitio cambia su página, el traductor se queda con el diccionario viejo: eso es «fuente caída».

## 2 · Las tres partes, con nombres

- **Conexión (HTTP)**: pide URLs, con cabeceras (User-Agent, cookies si hacen falta).
- **Parseo (HTML/JSON)**: busca en la respuesta los datos (un selector o una clave).
- **Modelo**: convierte lo encontrado a los objetos de la app (serie, capítulo, página).

Ejemplo mental: pedir `Sitio/serie/naruto`, leer el `<h1>` (título), la lista de capítulos y las imágenes de cada uno, y devolverlos.

## 3 · Las partes que la app congela

La app declara una API de extensión estable: ciertos paquetes y clases no cambian, para que las extensiones viejas sigan funcionando. Eso es la «zona congelada» que verás en las guías de contribución de los proyectos.

Si cambias de sitio en la API, rompes todas las extensiones a la vez: por eso se congela.

## 4 · Por qué una extensión se rompe

- El sitio cambió el HTML (el selector ya no encuentra nada).
- El sitio pide iniciar sesión o tiene captcha.
- El sitio bloquea por región o por User-Agent.
- La extensión vieja usa una función que la app nueva cambió (raro, si congela bien).

## 5 · Qué puedes hacer tú (usuario)

1. Actualizar la extensión (a veces el autor ya la arregló).
2. Actualizar la lista del repositorio (a veces cambió de sitio).
3. Probar otra fuente del mismo título.
4. Reportar en el repo de la extensión: sitio, pasos, error exacto.

## 6 · En esta casa (medido)

- ShinKu mantiene congelados `source-api` y `network` en `eu.kanade.tachiyomi` por compatibilidad binaria (su AGENTS lo exige).
- Los issues propios de extensiones (#111/#123 de AniZen) tratan catálogos con dos filas para el mismo paquete: el contrato, visto desde dentro.

## 7 · Ejercicio de hoy

Abre el catálogo de extensiones de tu app y responde:
1. Una extensión instalada: ______
2. Una fuente caída: ______
3. ¿Cuándo la actualizaste: hoy o nunca? ______

---



**Lector y extensión son piezas distintas:** ShinKu es un lector de manga; la extensión consulta la fuente. Comprueba compatibilidad de formatos y extensiones; eso no certifica una fuente.
# La Bandita 219 · Tu primera extensión mínima (con cabeza)

*No es para todos, pero es más fácil de lo que parece: una extensión es una clase que sabe pedir y devolver. Este es el esqueleto y las reglas.*

---

## 1 · Antes de empezar

- Necesitas: Kotlin, un editor, y el árbol de la API de extensión (el del linaje).
- Necesitas entender el sitio: qué URLs tiene, qué HTML devuelve.
- Necesitas respetar sus términos y la ley.

## 2 · El esqueleto (conceptual)

```kotlin
class MiFuente : HttpSource() {
    override val name = "Mi fuente"
    override val baseUrl = "sitio.example"

    override fun popularMangaRequest(page: Int) = GET("$baseUrl/popular?page=$page", headers)
    override fun popularMangaParse(response: Response) = ...
    override fun mangaDetailsParse(response: Response) = ...
    override fun chapterListParse(response: Response) = ...
    override fun pageListParse(response: Response) = ...
}
```

Cinco métodos de petición y parseo; el resto lo pone la clase base.

## 3 · El ciclo de trabajo

1. Abrir el sitio en un navegador y ver el HTML.
2. Escribir el parseo.
3. Ejecutarlo con la app de desarrollo.
4. Comparar con el sitio: ¿coinciden los capítulos?
5. Arreglar cuando el sitio cambie.

## 4 · Las reglas que no se negocian

- No saltarse captchas ni logins.
- No sobrecargar el sitio (pide con calma).
- No distribuir contenido con derechos.
- Declarar la licencia y el autor.
- Probar con casos raros: serie sin capítulos, imagen rota.

## 5 · Las trampas

- Selectores frágiles (se rompen con cualquier cambio).
- Suponer que todos los capítulos tienen el mismo formato.
- No manejar errores (una página rota no debe tumbar todo).
- Copiar de otra extensión sin su licencia.

## 6 · En esta casa (medido)

- La API de extensiones del linaje está documentada en los repos de los proyectos, con ejemplos.
- La regla de la casa: se cita el fichero y la línea reales; nunca una estructura de memoria.

## 7 · Ejercicio de hoy

Antes de escribir código: elige un sitio y anota:
1. URL de la lista: ______
2. URL de detalle: ______
3. Dónde están los capítulos en el HTML: ______
4. Dónde las imágenes: ______
Con esas cuatro respuestas, ya está a medio hacer.

---



Para manga o cómic, ShinKu es un lector evaluable: compara formatos, compatibilidad y exportación; no instales una extensión solo porque el lector la admita.
# La Bandita 220 · Depurar una extensión: 403, captcha, cookies y Cloudflare

*La extensión pide, el sitio responde «no». Esto enseña a distinguir los «no» y qué se puede hacer honestamente.*

---

## 1 · Los códigos que verás

| Código | Significa | Qué se puede hacer |
|---|---|---|
| 403 | prohibido | User-Agent realista, cookies si el usuario las aporta |
| 404 | no existe | la URL cambió: mirar el sitio |
| 429 | demasiadas peticiones | bajar el ritmo (rate limit) |
| 503 | servicio no disponible | reintentar con espera |
| 200 pero vacío | el HTML cambió | revisar selectores |
| desafío intermedio | Cloudflare/captcha | **no saltarlo**: está prohibido |

## 2 · La regla de la casa

No se salta un captcha ni un desafío anti-bot. Si un sitio no quiere ser leído por una app, se respeta: se busca otra fuente o se lee en el navegador. Las extensiones legítimas usan las APIs o el contenido que el sitio ofrece.

## 3 · Qué sí se puede

- Respetar `robots.txt` y los términos.
- Poner un User-Agent que identifique (algunos proyectos lo hacen).
- Reutilizar las cookies que el propio usuario haya iniciado sesión (con su interfaz, no robadas).
- Caché local para no pedir dos veces lo mismo.
- Reintentos con espera creciente ante 429/503.

## 4 · Depurar con datos

```bash
curl -sI -A "Mozilla/5.0" "sitio.example/serie/1" | head -3
curl -s "sitio.example/serie/1" | grep -o "<h1[^>]*>[^<]*" | head -2
```

Compara con lo que ve el navegador (misma página, mismo HTML). Si difieren: el sitio detecta el User-Agent, o pide cookies, o sirve otro HTML.

## 5 · Las trampas

- Culpar a la app de un 403 del sitio.
- Meter un captcha «resuelto» a mano en el código.
- Reintentar 100 veces un 429 (empeora).
- Suponer que el HTML del navegador es el mismo que el de curl.

## 6 · En esta casa (medido)

- Un enlace de autor dio 404 y otro 451 (legal): se distinguieron, no se dijo «todos muertos».
- Un repo con 404 en el espejo se marcó `parcial` conservando el último estado bueno.
- El «http suelto» se corrigió en el validador: un falso positivo también se arregla.

## 7 · Ejercicio de hoy

Elige un sitio y comprueba con curl:
1. Código: ______ 2. ¿HTML igual al navegador? ______ 3. Qué difiere: ______

---



Que ShinKu admita extensiones no demuestra que una fuente funcione: comprueba lector y extensión por separado.
# La Bandita 221 · El repositorio de extensiones por dentro

*La dirección que pegas en la app apunta a un índice. Qué es, qué contiene y por qué a veces «no carga».*

---

## 1 · Qué es un índice

Un fichero que lista todas las extensiones del repositorio, con sus datos:

- nombre, paquete, versión, idioma,
- URL del APK de cada una,
- firma/hash (en algunos),
- fecha de la versión.

Dos formatos típicos:
- `index.min.json` (texto, legible con `jq`).
- `index.pb` (protobuf, binario compacto).

## 2 · Por qué protobuf

Es más pequeño y más rápido de leer en el teléfono (miles de extensiones). El JSON se puede mirar a mano; el `.pb` se lee con la herramienta del proyecto.

## 3 · Qué pasa cuando «no carga»

1. La URL cambió de sitio (404).
2. El servidor está caído (5xx).
3. La extensión de la app que lo lee está vieja (no entiende el formato nuevo).
4. El índice está vacío (el repo se movió).
5. Sin red.

Diagnóstico: abre la URL en el navegador. Si responde con contenido → el problema es la app o la red; si 404 → la dirección.

## 4 · Lo que un índice NO es

- No es la app: es el catálogo.
- No garantiza que las extensiones funcionen (cada fuente se mide aparte).
- No es una aprobación: instalar extensiones de un repo desconocido es como instalar APKs desconocidos.

## 5 · La confianza

- Repo oficial del ecosistema: se usa.
- Repo comunitario: se mira quién lo mantiene y la fecha.
- Sin firmas ni fecha: sospecha.

## 6 · En esta casa (medido)

- En este ejemplo solo se describe el catálogo de extensiones compiladas publicado en el repositorio `ProjectNox-org/anime-extensoes`; no se infiere el estado de extensiones individuales.
- El `index.pb` se lee como binario: no se abre con el editor de texto; se usa la herramienta.

## 7 · Ejercicio de hoy

```bash
# Usa el comando file con una copia local de un índice que tengas autorización para inspeccionar.
```
1. ¿Es texto o binario? ______ 2. ¿Qué esperabas? ______

---



Project Nox mantiene `ProjectNox-org/anime-extensoes`, catálogo de extensiones de anime (AGPL-3.0, revisado el 2026-12-31); eso no acredita seguridad ni funcionamiento de cada extensión.
# La Bandita 222 · Firmas y actualizaciones de extensiones (por qué una se marca obsoleta)

*Actualizaste una extensión y la app sigue diciendo «actualizar». Esto explica por qué y qué es una firma en este mundo.*

---

## 1 · Los tres datos de una extensión

1. `pkgName`: quién es.
2. `versionCode`: qué tan nueva es (número).
3. `libVersion` / firma: con qué API se compiló y quién la firmó.

La app compara: si `versionCode` sube → actualiza. Si la firma no coincide → conflicto.

## 2 · El issue real del linaje

Se documentó: tras actualizar, la app seguía ofreciendo actualizar. Causa medida: la comparación incluía `libVersion` (una versión inferida del nombre) además del `versionCode`, y una firma distinta marcaba la extensión obsoleta.
Es un caso perfecto de «el estado no significa lo que la app supone».

## 3 · Dos repositorios, mismo paquete

Si dos repos publican el mismo paquete con firmas distintas, verás la extensión dos veces (o una imposible de actualizar). La solución medida: una fila por paquete, con la firma del instalado.

## 4 · Qué puedes hacer tú

- Actualizar desde el mismo repositorio del que instalaste.
- Si una extensión no actualiza: desinstalar e instalar de una sola fuente (con la biblioteca respaldada).
- Reportar con: paquete, versión instalada, versión ofrecida, firma (si la app la muestra).

## 5 · Las trampas

- Mezclar repos con el mismo paquete.
- Forzar la instalación de un APK con otra firma (falla o duplica).
- Creer que «actualizar» siempre funciona.

## 6 · En esta casa (medido)

- Los issues propios #116 (AniZen) y #123 tratan justo esto, con propuestas medidas.
- El catálogo de extensiones debe tener una fila por paquete: la solución que se propuso.

## 7 · Ejercicio de hoy

En tu app de extensiones:
1. Una que se quede pidiendo actualizar: ______
2. Su versión instalada / ofrecida: ______
3. ¿Mismo repositorio?: ______

---



Lector (ShinKu) y extensión cumplen funciones distintas: compatibilidad de formato/API en uno; identidad, versión y firma en otra. Evalúa ambas por separado.
# La Bandita 223 · Extensiones de novela y de anime: el mismo oficio, otros datos

*No todas las extensiones leen mangas. La de novela devuelve capítulos de texto; la de anime, episodios y servidores de vídeo. Esto explica en qué cambian.*

---

## 1 · Manga, novela y anime: tres formas

| Tipo | Qué devuelve la fuente | Dificultad típica |
|---|---|---|
| Manga | lista de páginas (imágenes) | paginación, imágenes protegidas |
| Novela | capítulos de texto (HTML/texto) | parseo de texto, capítulos largos |
| Anime | episodios y servidores de vídeo (enlaces) | extractores por servidor, cifrado |

## 2 · La novela

- El «capítulo» es texto, no imagen: el lector debe formatearlo bien (párrafos, negritas).
- Suele haber capítulos pagados u ocultos: la extensión solo ve lo público.
- La importación local (TXT/FB2) es la alternativa sin fuente.

## 3 · El anime

- Cada episodio puede tener varios servidores.
- Cada servidor suele tener su propio «extractor» (cómo sacar el vídeo).
- Es lo más frágil: un servidor cambia y se rompe solo ese.
- El reproductor (mpv, ExoPlayer) hace el resto.

## 4 · Qué comparten

- El mismo esqueleto de API (lista, detalle, capítulos, páginas).
- El mismo problema: el sitio cambia.
- La misma regla: sin captchas, con respeto.

## 5 · Las trampas

- Suponer que el texto llega limpio: viene con HTML y basura.
- Mezclar tipos en una app sin soporte (una app de manga no lee novelas: comprueba su catálogo).
- Un extractor de vídeo que depende de una web concreta (se rompe a menudo).

## 6 · En esta casa (medido)

- Kototoro lee manga, novela y vídeo: su comunidad lo cubre por conectores.

## 7 · Ejercicio de hoy

En tu app, cuenta:
1. Extensiones de manga: ______ 2. De anime: ______ 3. De novela: ______
4. ¿Cuál es la más frágil según tú? ______

---



Para anime, AniZen es un cliente evaluable (consultado el 2026-12-31) y no implica que una fuente esté disponible; para manga, ShinKu es otro ejemplo: no mezcles ambos usos.
# La Bandita 224 · Seguridad: qué puede hacer una extensión maliciosa

*Una extensión es código de terceros corriendo en tu teléfono con acceso a la red y a tus datos de lectura. Esto dice qué puede pasar y cómo reducirlo.*

---

## 1 · Qué puede hacer (capacidades reales)

- Leer tu biblioteca e historial (si la app se lo da).
- Hacer peticiones a internet (cualquier sitio, no solo el que dice).
- Enviar datos a un tercero (tu biblioteca, sin que lo veas).
- Consumir batería y datos.
- Molestarte con anuncios o redirecciones.
- Romper la app.

## 2 · Qué NO puede hacer

- Acceder a `/system` (sin root).
- Leer los datos de otras apps (aislamiento de Android).
- Instalar otra app sin permiso.
- Saltarse la verificación de Google.

## 3 · Cómo se reduce el riesgo

- Instala extensiones de repositorios conocidos.
- Usa pocas extensiones, las que necesitas.
- Revisa: ¿el código está en un repo público? ¿la firma es estable?
- Revoca extensiones que no uses.
- No instales APKs «de regalo» de extensiones.

## 4 · El caso real del linaje

Los issues de extensiones tratan firmas y duplicados: dos repos con el mismo paquete y distinta firma = confusión (y riesgo si instalas la equivocada).

## 5 · Las trampas

- Creer que «está en la lista oficial» = seguro.
- Instalar 40 extensiones «por si acaso».
- Ignorar que una extensión puede ver tu historial.
- Dar permisos raros a la app que las carga.

## 6 · En esta casa (medido)

- Se verifica la firma de los APK antes de confiar (`apksigner`).
- La regla: no fingir un arreglo; un botón que dice «aplicado» sin aplicar es el peor fallo.
- Las extensiones del taller se evalúan como cualquier código de terceros.

## 7 · Ejercicio de hoy

Con tus extensiones:
1. Cuántas tienes: ______ 2. De cuántos repos distintos: ______
3. Cuántas no usas: ______ → desinstálalas hoy.

---



Revisar repo y procedencia de una extensión ayuda a decidir; no la convierte en garantía, y un lector como ShinKu no certifica el código de terceros que carga.
# La Bandita 225 · Cómo se reporta una extensión rota (y que te sirva)

*El reporte de una extensión cae en el repo de la extensión, no en el de la app. Esto es el reporte que un mantenedor puede usar.*

---

## 1. Dónde va

- **Extensión rota** → repo de la extensión (el que la publica).
- **App rota al instalar extensiones** → repo de la app.
- **Sitio caído** → no es un bug de nadie: espera o busca otra fuente.

## 2 · Lo mínimo del reporte

```
Extensión: <nombre> <versión>
App: <nombre> <versión>
Sitio: <url> (¿abre en el navegador? sí/no)
Qué haces: 1) … 2) … 3) …
Esperado: …
Obtenido: … (error literal)
Frecuencia: siempre / a veces
Captura o log: …
```

## 3 · Lo que hace que te ayuden

- El error exacto (copiado).
- Si el sitio abre en el navegador (descarta el sitio caído).
- Si pasa con una serie y no con otra.
- La versión de la extensión y de la app.

## 4 · Lo que cansa

- «No funciona» sin datos.
- Reportar en el repo de la app lo que es de la extensión.
- Reabrir diez veces.
- Capturas del error en vez de texto.

## 5 · Después del reporte

- Prueba otra fuente mientras tanto.
- Si el mantenedor pide datos, dáselos.
- Si se arregla, actualiza y confirma.

## 6 · En esta casa (medido)

- Los issues propios de extensiones (#111, #116, #123) siguen este molde: paquete, versión, causa medida, propuesta.
- El reporte del modo claro en Miyomi (#96) declaró lo que no pudo verificar: forma parte del molde.

## 7 · Ejercicio de hoy

Toma una extensión caída y rellena el bloque de la sección 2 completo (aunque no lo envíes):
1. Extensión y versión: ______
2. El error literal: ______
3. ¿El sitio abre en el navegador? ______

---



Al reportar un fallo, anota lector (p. ej. ShinKu), extensión afectada y repo de origen; verifica procedencia y permisos antes de instalar una alternativa.
# La Bandita 226 · Colaborar con la comunidad de extensiones

*Las extensiones las mantiene la comunidad: alguien escribe, alguien prueba, alguien traduce. Esto es cómo entrar sin estorbar.*

---

## 1 · Las formas de ayudar (de más fácil a más difícil)

1. **Probar** una extensión y reportar con datos.
2. **Traducir** (si el proyecto usa Weblate, se hace allí).
3. **Documentar**: una guía de instalación que falte.
4. **Arreglar** un selector roto (con pruebas).
5. **Mantener** una extensión entera.

## 2 · Antes de tocar

- Lee el CONTRIBUTING del repo de extensiones.
- Busca si ya hay un issue.
- Fíjate en el idioma del proyecto (a veces inglés).
- Comprueba la licencia.

## 3 · El primer parche útil

Un selector que ya no encuentra nada (el sitio cambió una clase). El parche:
1. reproduce el fallo (la serie no carga),
2. cambia el selector,
3. prueba con 3 series distintas,
4. explica qué cambió en el sitio.

## 4 · Las trampas

- Mandar un parche sin probar con el sitio real.
- Duplicar una extensión existente.
- Cambiar el comportamiento de otras series.
- No seguir el formato del repo.

## 5 · El tono

- Describir, no juzgar.
- Agradecer el mantenimiento.
- Ofrecer ayuda concreta.
- Aceptar que digan no.

## 6 · En esta casa (medido)

- Los conejos de Shikimori (#72/#73 de ShinKu) son un ejemplo de conector comunitario hecho con pruebas y revisiones.
- La lista curada de apps Shizuku (204 estrellas hoy) es otro punto de colaboración de la comunidad.

## 7 · Ejercicio de hoy

Elige una extensión que uses y mira su repo:
1. ¿Tiene CONTRIBUTING? ______ 2. ¿Issues respondidos? ______ 3. ¿Podrías ayudar con algo? ______

---

# La Bandita 227 · Caché y almacenamiento de una app de lectura

*Las imágenes de los capítulos se guardan temporalmente para no volver a bajarlas. Saber qué es caché y qué es tuyo evita borrar la biblioteca sin querer.*

---

## 1. Las tres zonas

| Zona | Qué guarda | ¿Se borra sin perder nada? |
|---|---|---|
| Caché | imágenes y páginas descargadas | sí (se vuelven a bajar) |
| Datos | biblioteca, historial, ajustes | NO (es tuyo) |
| Descargas | capítulos para leer sin red | depende (si las borras, se re-descargan) |

## 2 · Los botones de Ajustes

- «Borrar caché»: seguro (libera espacio).
- «Borrar datos»: borra todo (biblioteca incluida) → respaldo antes.
- «Borrar descargas»: quita tu lectura offline.

## 3 · Cuánto ocupa

```bash
du -sh ~/Android/data/* 2>/dev/null | sort -rh | head   # si es accesible
# o en Ajustes → Apps → la app → Almacenamiento
```

## 4 · Cuándo limpiar

- La app lenta o el disco lleno: caché primero.
- Después de actualizar: a veces la caché vieja da problemas.
- Nunca «datos» sin respaldo.

## 5 · Las trampas

- Borrar datos creyendo que era caché.
- Desinstalar pensando que las descargas quedan.
- Caché gigante (10 GB) por capítulos leídos.
- Respaldos guardados en la carpeta de la app (se van con ella).

## 6 · En esta casa (medido)

- Un workspace pasó de 483 MB a 19 MB solo con sacar cachés (`GRADLE_USER_HOME` fuera).
- Un APK de 50 MB puede generar 500 MB de caché de imágenes: el archivo pesa y la caché pesa más.
- El `registry/_evidencia/` del archivo son datos, no caché: no se borra.

## 7 · Ejercicio de hoy

En tu app de lectura:
1. Caché: ______ MB 2. Datos: ______ MB 3. Descargas: ______ MB
¿Qué borrarías hoy? ______

---

# La Bandita 228 · Shizuku en Android TV y Wear OS (lo que se sabe y lo que no)

*Shizuku no es solo para teléfonos: algunos proyectos lo declaran en TV y reloj. Esto separa lo declarado de lo probado.*

---

## 1 · Lo que se declara

- Algunas utilidades (OmniShizuku, comprobado en el catálogo el 31-dic-2026) declaran soporte para teléfono, Android TV y Wear OS.
- Shizuku en sí está pensado para Android: TV y Wear son Android también.

## 2 · Lo que cambia en TV

- Interfaz con mando (foco, no toque).
- Más potencia de procesador, misma RAM a veces.
- ADB suele estar disponible en el menú de desarrollador del televisor.

## 3 · Lo que cambia en el reloj

- Pantalla pequeña y batería pequeña.
- Pocas apps y menos compatibilidad.
- El emparejamiento por ADB es más incómodo.

## 4 · Lo honesto

Declarado ≠ probado. En esta casa no se ha probado en un televisor ni en un reloj: se declara y no se afirma.

## 5 · Las trampas

- Comprar por el «compatible con TV» sin comprobarlo.
- Instalar en el reloj una app de teléfono.
- Suponer que todas las funciones tienen sentido en el reloj (congelar apps en un reloj: raro).

## 6 · En esta casa (medido)

- La ficha de OmniShizuku: temas `android-tv` y `wear-os` declarados por el proyecto (API de GitHub, 31-dic-2026).
- El gran-apoyo: el adb de Termux funciona (aarch64), no el oficial (x86-64).

## 7 · Ejercicio de hoy

Si tienes TV Android o reloj:
1. ¿Se puede activar depuración? ______
2. ¿Instalarías Shizuku ahí? ______
3. ¿Qué función tendría sentido? ______

---

# La Bandita 229 · Compatibilidad: por qué una extensión va en una app y en otra no

*Las apps del linaje comparten ADN, pero cada una evoluciona. Esto explica qué significa «compatible» y cómo comprobarlo.*

---

## 1 · La capa común

Todas las apps de la familia hablan una API de extensión parecida: un paquete con clases fijas (`source`, `network`, `manga`/`anime`/`novel`). Una extensión escrita contra esa API funciona en las que la respetan.

## 2 · Lo que puede romper la compatibilidad

- La app cambió la API (aunque sea un método).
- La extensión usa una función nueva que la app vieja no tiene.
- La app es de otro linaje (manga vs anime).
- La firma del APK choca con otra instalada.

## 3 · Cómo se comprueba (sin adivinar)

1. Instala la extensión en la app.
2. Abre el catálogo de la fuente.
3. Prueba una serie: lista, detalle, capítulo.
4. Si falla, el error dice si es de la API o del sitio.

## 4 · La tabla de compatibilidad

| Extensión | App | ¿Funciona? | Nota |
|---|---|---|---|
| ______ | ______ | sí/no | ______ |

Se hace con cada extensión que importe.

## 5 · Las trampas

- Suponer que «el linaje» garantiza compatibilidad.
- Instalar la de otro tipo (anime en lector de manga).
- Reportar en la app un fallo que es de la extensión.

## 6 · En esta casa (medido)

- ShinKu congela `source-api` y `network` en `eu.kanade.tachiyomi` por compatibilidad binaria.
- Al revisar el README del catálogo de anime de Nox el 2026-12-31, este enumera tres formatos de índice: `index.pb`, `index.json` e `index.min.json`; indica que los dos JSON se mantienen sincronizados para clientes legados.

## 7 · Ejercicio de hoy

Prueba una extensión en dos apps del linaje (si tienes dos):
1. Extensión: ______ 2. Funciona en A: ______ 3. En B: ______

---

# La Bandita 230 · Mantener extensiones a largo plazo (para quien hereda una)

*Una extensión vive más de lo que su autor imagina. Esto es la guía de mantenimiento para quien se hace cargo de una.*

---

## 1 · Primero, el inventario

- ¿Qué sitios cubre?
- ¿Qué versiones de la API usa?
- ¿Tiene pruebas?
- ¿Quién la mantiene ahora?

## 2 · El ciclo de vida

1. **Activa**: el sitio no cambió.
2. **Rota**: el sitio cambió → se arregla.
3. **Sin autor**: hay que decidir (continuar o retirar).
4. **Retirada**: el sitio murió → se declara.

## 3 · Cómo se arregla una rota

1. Abrir el sitio (el que entiendas).
2. Ver qué HTML da.
3. Comparar con el selector de la extensión.
4. Cambiar el selector mínimo.
5. Probar con 3 series y 3 capítulos.
6. Publicar versión nueva.

## 4 · Cómo se retira

- Se declara (README + issue).
- Se quita del índice.
- Se conserva el código como historia.
- No se deja una extensión que miente («funciona» y no carga).

## 5 · Las trampas

- Arreglar el sitio A rompiendo el B.
- Publicar sin subir la versión (nadie actualiza).
- Cambiar la firma (todo el mundo reinstala).
- Mantener una extensión muerta por cariño.

## 6 · En esta casa (medido)

- El proyecto congeló paquetes para no romper las extensiones viejas.
- Un catálogo con dos filas por paquete se propuso a una fila: el mantenimiento también es catálogo.
- La regla: una extensión retirada se declara, no se deja fingiendo.

## 7 · Ejercicio de hoy

Elige una extensión sin autor activo:
1. ¿Sitio vivo? ______ 2. ¿La continuarías? ______ 3. ¿O la declararías retirada? ______

---

# La Bandita 231 · Resumen: el mapa de las extensiones en una página

*Todo lo del taller de extensiones, condensado para releer en cinco minutos.*

---

## 1 · Lo esencial

- La app es el lector; las extensiones son las fuentes; el índice es el catálogo.
- Una extensión pide, lee y devuelve: si el sitio cambia, se rompe.
- Una API congelada permite que las viejas sigan funcionando.

## 2 · Los seis problemas y su respuesta

| Problema | Respuesta |
|---|---|
| Fuente no carga | ¿sitio vivo? ¿extensión actualizada? ¿índice correcto? |
| Extensión pide actualizar siempre | mismo repo, firma, versión |
| App congela al actualizar | actualiza pocas, pantalla abierta, reporta |
| Extensión duplicada | una fila por paquete |
| Extensión desconocida | repo, firma, permisos, código |
| Sitio caído | espera o cambia de fuente |

## 3 · Las reglas de la casa

- No se saltan captchas.
- Se respeta el sitio (ritmo, robots).
- Se reporta en el repo de la extensión.
- Se mide antes de opinar.
- Se declara lo que no se pudo.

## 4 · La tabla de seguridad

| Instalar de… | Riesgo |
|---|---|
| repo oficial | bajo |
| repo comunitario conocido | medio |
| APK suelto de Telegram | alto |
| extensión «premium gratis» | alto |

## 5 · El resumen del resumen

La extensión es código de terceros con acceso a tu red y a tus datos de lectura: instala pocas, de sitios conocidos, y revoca las que no uses.

## 6 · En esta casa (medido)

- Tres índices del ecosistema respondieron hoy (200).
- Los issues propios de extensiones siguen abiertos con propuestas medidas.

## 7 · Ejercicio de hoy

Escribe tu propio resumen en tres líneas:
1. Lo que haré distinto con mis extensiones: ______
2. Lo que revisaré esta semana: ______
3. Lo que reportaré si vuelve a pasar: ______

---

# La Bandita 232 · Las extensiones en el espejo: medir su ecosistema

*Un ecosistema de extensiones se puede medir: cuántos repos, cuántas vivas, cuántas caídas. Esto es cómo se hace con las herramientas de la casa.*

---

## 1 · Qué se mide

- Repositorios de extensiones (índices) que responden.
- Extensiones por tipo (manga, anime, novela).
- Actividad: último push del repo.
- Licencia del repo.

## 2 · El comando

```bash
for u in <índice1> <índice2>; do
  echo "$(curl -s -o /dev/null -w '%{http_code}' -L "$u") $u"
done
```

Para el conteo de extensiones de un `.min.json`:
```bash
curl -s "$URL" | jq 'length'
```

(El `.pb` necesita su herramienta: es binario.)

## 3 · El registro

```
fecha · índice · código · nº extensiones · nota
2026-12-16 · manga (Nox) · 200 · ? · binario
2026-12-16 · anime (Nox) · 200 · ? · min.json
```

El «?» es un hueco declarado: no se inventa.

## 4 · En esta casa (medido)

- El 2026-12-31, los tres índices de anime de Nox (`index.pb`, `index.json` e `index.min.json`) respondieron HTTP 200.
- El registro del espejo guarda los repos con su fecha de lectura.
- Un repo que falla queda `parcial`, no se borra.

## 5 · Las trampas

- Medir una vez y citar siempre.
- Suponer que el número de extensiones es estable.
- Confundir repositorios con extensiones.

## 6 · Ejercicio de hoy

Mide un índice hoy:
1. URL: ______ 2. Código: ______ 3. Extensiones: ______ 4. Fecha: ______

---

# La Bandita 233 · Cierre del taller de extensiones: preguntas finales

*Las dudas que quedan al terminar la serie, respondidas en corto.*

---

## 1 · Las preguntas finales

**¿Puedo escribir mi propia extensión?**
Sí, si entiendes Kotlin y el sitio. Empieza por la parte 219.

**¿Puedo ganar dinero con ella?**
Depende de la licencia y del contenido; casi todas las del linaje son gratuitas. Consulta la ley.

**¿Por qué mi extensión favorita desapareció?**
Su autor la retiró, el sitio murió o la movieron de repo. Busca su nombre en el repo del índice.

**¿Las extensiones son seguras?**
Tan seguras como su autor: revisa repo, firma y permisos (parte 224).

**¿Puedo tenerlas todas?**
Puedes, pero pocas y usadas es mejor que muchas sin abrir.

**¿Y si el sitio pone captcha?**
No se salta: se respeta (parte 220).

## 2 · La regla final

Una extensión es un traductor: si el original cambia, se rompe; si el traductor es honesto, se arregla.

## 3 · En esta casa (medido)

- Serie documentada con datos del 16-dic; los tres índices respondieron 200.

## 4 · Ejercicio final

«Esta semana revisaré mis extensiones: ______, y desinstalaré ______.»

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-16; se mide con `wc -m` en cada parte.
- Las referencias a la API de extensiones salen del árbol de los proyectos clonados y de su documentación.
- Se valida con `validar_publicacion.py` en cada pasada.

## ❓ Preguntas frecuentes

**1 · ¿Qué es una extensión?**
Un pequeño paquete que sabe leer un sitio concreto y devolver series, capítulos e imágenes a la app.

**2 · ¿Por qué una extensión deja de funcionar?**
Porque el sitio cambió su web (o su API): la extensión dejó de leerlo. Se arregla en la extensión, no en la app.

**3 · ¿Puedo escribir la mía?**
Sí: hay plantillas y APIs documentadas. Necesitas Kotlin (o el lenguaje de la plantilla) y el sitio que quieras leer.

**4 · ¿Es legal?**
Depende de lo que leas y de cómo: la misma discusión que cualquier cliente de un sitio. Se aplica la ley de tu país y los términos del sitio.

**5 · ¿Compatible significa que funciona en mi app?**
Significa que usa la misma API de extensión. La app puede tener una versión distinta; se comprueba instalándola.

**6 · ¿Dónde se reporta una extensión rota?**
En el repositorio de la extensión (no en el de la app), con el sitio y el error exacto.

## ⚖️ Veredicto

- **Afirmable**: la API de extensiones es un contrato con paquetes y clases fijos, por eso se congelan.
- **Hipótesis**: que el lector pueda escribir su primera extensión con las plantillas.
- **No se sabe**: cuántas fuentes seguirán vivas; cada una se mide por separado.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan las partes de escritura de una extensión y de depuración.
- No se ha probado ninguna extensión en un dispositivo real desde aquí.

## 🔁 Actualización

Medida el 2026-12-16. Se amplía parte a parte; cada añadido con `wc -m` y el molde. Vigencia del dato: 30 días.

## 📤 Compartir sin enlaces

Versión sin enlaces para Meta. Recursos por nombre: GitHub/aniyomiorg/aniyomi, GitHub/komikku-app/anikku, Raw/ProjectNox-org/manga-extensoes/repo/index.pb, sitio.example, sitio.example/serie/1. Búscalos en tu buscador; la lista completa está en las versiones privada y pública.
---

—¿Y por qué se rompió mi fuente?
—Porque la web cambió; la extensión es el traductor, y hoy el original habla otro idioma.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: entender la extensión es dejar de culpar a la app.

---

**Nota del corte (16-dic):** decimotercera publicación, abierta; crece por partes hasta el rango de la casa.

#LaBandita #SoftwareLibre #publicacion #extensiones #fuentes #motor #contenido

**Nota de recorte para Meta (15-dic; condensada el 31-dic-2026):** esta versión se recortó al límite medido de la plataforma (~49.166 caracteres; Meta cortó la entrada ahí). Se omitieron partes del cuerpo: # La Bandita 234 · Glosario de las extensiones; se condensa la «Nota final de la serie» (parte 214) por repetir sus cinco mandamientos, se resumen en una frase las notas cruzadas sobre lector/extensión repetidas entre partes, las «Preguntas del susto» (parte 217) y el cierre de la parte 233. El cierre completo (firma, meme, notas) se conserva. La versión íntegra está en la pública y en la privada.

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
