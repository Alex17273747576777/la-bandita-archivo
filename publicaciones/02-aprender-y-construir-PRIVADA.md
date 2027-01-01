# Publicación 02 · Aprender y construir

⏱️ Tiempo estimado de lectura atenta: 44–47 minutos

La Bandita · 14 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🧑‍💻 Nivel 2: de cero a aportar
├── 🔍 Auditar una app de principio a fin
├── 📜 Licencias
├── 📚 Leer un repositorio en 10 minutos
├── 📈 Métricas que engañan
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La segunda guía de La Bandita: la parte de aprender y construir. Para quien ya usa el teléfono y quiere dar el paso de entender proyectos, compilar, medir y aportar.

**Qué se verifica aquí.** Cada comando que se enseña existe y cada regla sale de un fallo real medido: no hay pasos que «suenan bien» pero no funcionan.

**Qué se aprende.** A trabajar en un proyecto real (clonar, medir, probar, reportar), a auditar una app de principio a fin, a leer licencias, a leer un repositorio en diez minutos y a no dejarte engañar por una métrica.

**A quién le sirve.** A quien quiere adentrarse en programación e ingeniería de sistemas, con ejemplos que se pueden repetir en este mismo teléfono.

**Qué NO encontrarás.** Recetas mágicas, comandos sin probar, ni cifras de memoria. Si algo no se midió, se dice.

---

# Guía de La Bandita · Nivel 2: de cero a aportar en un proyecto real

*Para quienes quieren adentrarse en programación e ingeniería de sistemas. Mismo respeto, misma
claridad. Cada paso se puede comprobar.*

---

## Paso 0 · Lo que necesitas

- Un teléfono Android (este) o una computadora.
- Termux o AntiGem (que ya trae Termux dentro).
- Paciencia: se aprende haciendo, no leyendo solo.

---

## Paso 1 · Primer contacto con el terminal

Un terminal es una ventana donde escribes órdenes en vez de tocar botones.

```bash
pwd            # ¿dónde estoy?
ls             # ¿qué hay aquí?
cd proyectos   # entrar en una carpeta
```

**Con Feynman:** es como un chat, pero en vez de personas, hablas con el sistema, y él responde
con texto.

---

## Paso 2 · Instalar tus herramientas

En Termux/AntiGem:

```bash
pkg install git python nodejs
```

`git` guarda versiones del código, `python` y `nodejs` ejecutan programas.

**Cómo lo compruebas:** `git --version`, `python --version`, `node --version`.

**Nota de este entorno (medida):** los binarios oficiales de algunas herramientas de Android
(x86_64) no corren en un teléfono ARM. Si algo falla con «Exec format error», no es tu culpa:
es la arquitectura. Se busca la versión para tu teléfono.

---

## Paso 3 · Clonar un proyecto

Clonar es copiar un proyecto entero de GitHub a tu máquina, con su historia.

```bash
git clone https://github.com/antigem/antigem.git
cd antigem
git log --oneline -5    # los últimos cambios
```

**Con Feynman:** es como fotocopiar un libro entero, con todas sus ediciones anotadas.

---

## Paso 4 · Medir antes de opinar

Todo dato necesita fuente. Antes de decir «este proyecto hace X», abre el archivo y míralo.

```bash
grep -rn "palabra" app/ | head      # buscar en el código
wc -l archivo.kt                   # contar líneas
sha256sum archivo.apk              # huella de un archivo
```

**Regla de la casa:** *instalado ≠ en uso*. Que una herramienta exista no significa que el
proyecto la use: se comprueba lo que hace, no lo que hay.

---

## Paso 5 · Abrir un issue que ayude (no un «no funciona»)

Un issue útil tiene, en este orden:

1. **Qué pasó** (con el texto exacto del error, copiado, no de memoria).
2. **Cómo reproducirlo** (pasos numerados).
3. **Qué esperabas**.
4. **Tu entorno**: versión de la app, teléfono, Android, dónde corre.
5. **Logs o captura**.
6. **Lo que no pudiste verificar**.

**Antes de abrirlo:** lee la guía de issues del repositorio (cada uno tiene la suya) y busca si
ya existe uno igual. Un issue mal escrito no ayuda: cansa.

**Y nunca pongas claves, tokens ni datos personales en un issue**: es público.

---

## Paso 6 · Un cambio de código, con su prueba

1. Crea una rama: `git checkout -b mi-arreglo`
2. Cambia poco y con foco: un problema, un cambio.
3. Añade una prueba que falle sin tu cambio y pase con él (se llama *prueba que muerde*).
4. Comprueba: `pytest` o `./gradlew test`.
5. Revisa tu propio diff antes de mandarlo: `git diff`.

**Con Feynman:** una prueba que nunca ha fallado no demuestra nada. Se sabotea a propósito el
código, se comprueba que la prueba falla, y se restaura.

---

## Paso 7 · Mandar el cambio

Cada proyecto tiene su regla: algunos piden PR, otros no (por ejemplo, AniZen **no** acepta
pull requests: se integra empujando a `preview`). Se lee antes de mandar.

```bash
git add -A
git commit -m "arreglo: explicación corta"
git push origin mi-arreglo
```

Y luego el issue se enlaza con el cambio: el PR dice `Closes #123`, o si no hay PR, se comenta
en el issue.

---

## Paso 8 · Verificar y no fingir

- Si no se compiló, no digas «compila».
- Si no se instaló en un teléfono, dilo: «compila y pasa pruebas, pero no lo instalé».
- Etiquetas honestas: `VERIFICADO`, `PARCIAL`, `SIN_VERIFICAR`.
- Si te equivocaste, corrígelo en el mismo hilo, no lo borres.

---

## Chuleta de comandos

| Quiero… | Comando |
|---|---|
| ver dónde estoy | `pwd` |
| listar | `ls -la` |
| buscar texto | `grep -rn "x" carpeta/` |
| contar líneas | `wc -l f` |
| huella de archivo | `sha256sum f` |
| clonar | `git clone URL` |
| ver cambios | `git diff` / `git log --oneline` |
| probar Python | `pytest -q` |
| probar Kotlin | `./gradlew test` |

---

## Cierre

Con estos ocho pasos puedes: leer un proyecto, medirlo, abrir un issue que sirva y mandar un
cambio con prueba. Lo demás es practicar.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# Guía de La Bandita · El método completo: auditar una app de principio a fin

*Un caso real, paso a paso. Al terminar, tendrás una ficha que podrías defender delante de cualquiera: con evidencia, no con opiniones.*

El caso: quieres instalar una app de Android y saber **de verdad** si es de fiar.

---

## Paso 0 · Antes de nada: ¿qué promete la app?

Escribe en una línea qué crees que hace: «un reproductor de música», «una linterna».
Esa frase es tu hipótesis. Al final la compararás con lo que haya de verdad.

**Por qué:** sin hipótesis, cualquier cosa te parece normal. Con hipótesis, ves cuando la app hace más de lo que promete.

---

## Paso 1 · El APK: identidad y firma

Con el archivo en la mano:

```bash
aapt dump badging app.apk | head -5
```

Verás algo así:

```
package: name='com.ejemplo.app' versionCode='42' versionName='1.42'
...
application-label:'Ejemplo'
```

- **El paquete** es su carné (`com.ejemplo.app`). Si el de la web oficial no coincide, no es la misma app.
- **La versión** debe coincidir con la publicada.

```bash
apksigner verify --print-certs app.apk
```

- Te dice **quién** firmó el APK. Compara con la firma de la versión anterior: si cambia, desconfía.
- **Por qué importa:** Android no deja actualizar con otra firma. Un cambio de firma es un cambio de autor.

---

## Paso 2 · Los permisos: qué llaves pide

```bash
aapt dump permissions app.apk
```

Pregúntate por cada permiso: **¿lo necesita para lo que promete?**

| Permiso | Linterna | Reproductor |
|---|---|---|
| INTERNET | raro | normal (carátulas) |
| CONTACTS | ✗ no | ✗ no |
| LOCATION | ✗ no | ✗ no (normalmente) |
| STORAGE / MEDIA | tal vez | sí |

Un permiso que no se explica es una llave que no deberías entregar.

---

## Paso 3 · El origen: ¿hay código y quién lo mantiene?

1. Busca el repo original (su web, su GitHub).
2. Lee `LICENSE`.
3. Mira: último commit, releases, issues abiertos y si contestan.
4. Mira su CI: ¿sus pruebas pasan?

**Trampa:** estar en GitHub no es ser open source. La licencia es la que da permiso.

---

## Paso 4 · Las cifras: ¿es lo que dice?

- Si publica hash, compáralo: `sha256sum app.apk`.
- Si dice «50.000 descargas», no lo creas por un número: míralo en su repo o tienda.
- Si dice «sin anuncios», pruébalo: ¿tiene red publicitaria en el APK? (`unzip -l app.apk | grep -i ads`).

---

## Paso 5 · La prueba del tiempo: ¿está viva?

Un proyecto abandonado no es lo mismo que uno activo:

| Señal | Vivo | Abandonado |
|---|---|---|
| Último commit | < 6 meses | > 2 años |
| Issues | responden | cientos sin respuesta |
| Releases | recientes | paradas |

No es un castigo al proyecto: es información para ti. Si nadie lo mantiene, sus fallos de seguridad no se arreglan.

---

## Paso 6 · El veredicto, con sus tres columnas

Escribe tu ficha:

```
App:          ...
Paquete:      ...  (¿coincide con el oficial? sí/no)
Firma:        ...  (¿misma que antes? sí/no)
Permisos:     ...  (¿coherentes? sí/no/por qué)
Licencia:     ...  (¿cuál?)
Actividad:    ...  (último commit: fecha)
Confirmado:   ...  (lo que SÍ pudiste comprobar)
NO verificado: ... (lo que no pudiste: red, firma, código...)
VEREDICTO:    VERIFICADO / PARCIAL / SIN_VERIFICAR
```

**La tercera columna es la más importante.** Un hueco honesto vale más que un dato inventado.

---

## Ejemplo real de la casa (resumido)

- Se auditó un lector de manga: paquete propio, licencia Apache-2.0, 7.146 archivos, comunidad activa.
- Se encontró que su README era heredado y desactualizado (cita 16 veces al proyecto del que sale) aunque la app tenía funciones propias.
- Y se encontró que su APK era inestable **por una causa medida**: R8 (la herramienta que comprime el APK) rompe la carga de extensiones en las versiones Beta/Estable, mientras la Alpha funciona. Eso es un hallazgo con causa, no una queja.

---

## Por qué este método y no el atajo

El atajo es: «lo vio un youtuber, lo instalo». Funciona hasta que no: un solo APK malo basta para llevarse tus cuentas.

Este método cuesta una hora la primera vez, cinco minutos después. Y no depende de mí ni de nadie: lo puede repetir cualquiera, con los mismos comandos, en cualquier teléfono.

**Casa sobre la roca:** cada dato con su fuente, cada hueco declarado. Si llueve (una app rara), la casa no cae.

---

# La Bandita 13 · Qué es una licencia: MIT, Apache, GPL y AGPL, explicadas

*Cuando un proyecto publica su código, la licencia es la que dice qué puedes hacer con él. Es el documento más importante de un repositorio y el que casi nadie lee.*

---

## 1 · La idea, con Feynman

Un programa sin licencia es como una casa con la puerta abierta pero sin dueño que te invite a entrar: puedes verla, pero no tienes permiso de usarla.

La licencia es el permiso escrito del autor: dice si puedes usarlo, copiarlo, cambiarlo y repartirlo, y con qué condiciones.

**Sin licencia no es «libre»**: por defecto, el autor conserva todos los derechos.

---

## 2 · Las cuatro que te encontrarás

### MIT
- La más permisiva y la más corta.
- Puedes usar el código en cualquier proyecto (incluso uno cerrado), cambiarlo y venderlo.
- Condición: mantener el aviso de copyright.
- Ejemplos: React, jQuery, buena parte de las librerías de Python.

### Apache-2.0
- También permisiva, pero con más detalle: incluye una concesión explícita de **patentes**.
- Condiciones: conservar el aviso, indicar los cambios.
- Ejemplos: Android (AOSP), Kotlin.

### GPL (v2/v3)
- «Copyleft fuerte»: si usas código GPL en tu programa y lo distribuyes, **tu programa también debe ser GPL** (el código debe estar disponible).
- No obliga a liberar lo que haces en tu casa; sí lo que distribuyes.
- Ejemplos: Linux, Git, Termux.

### AGPL
- Como GPL, pero cierra el hueco del servidor: si ofreces el programa **como servicio en red**, también debes publicar el código.
- Ejemplos: MongoDB (en su día), Nextcloud, muchos servidores.

---

## 3 · Comparación en una tabla

| Licencia | ¿Puedo usar en app cerrada? | ¿Debo publicar mi código? | Lo que exige |
|---|---|---|---|
| MIT | Sí | No | Aviso de copyright |
| Apache-2.0 | Sí | No | Aviso + cambios + patentes |
| GPL | Solo si mi app es GPL | Sí, si distribuyo | Código de mi app GPL |
| AGPL | Solo si mi app es AGPL | Sí, también si sirvo en red | Código de mi app AGPL |

Ojo: esta tabla es un resumen; la letra exacta manda.

---

## 4 · Otras que verás

- **BSD-2/3**: como MIT, con matices.
- **MPL-2.0**: copyleft suave por archivo (Firefox).
- **LGPL**: GPL para librerías; permite enlazar desde una app cerrada.
- **CC-BY / CC-BY-SA / CC-BY-NC-ND**: para contenido (textos, imágenes), no para código. `NC` = no comercial, `ND` = sin obras derivadas.
- **Unlicense / CC0**: dominio público, sin condiciones.
- **Sin licencia / «todos los derechos reservados»**: solo consultar.

---

## 5 · Las tres trampas reales

**Trampa 1 · «Está en GitHub, luego es libre».**
Falso. Estar publicado es visible; la licencia es la que da permiso. Un repo sin `LICENSE` no es open source.

**Trampa 2 · `NOASSERTION`.**
GitHub muestra `NOASSERTION` cuando no reconoce la licencia. No significa «sin licencia»: hay que abrir el archivo y leerlo.

**Trampa 3 · Buscar «MIT» en todo el README.**
Puede ser la licencia de un proyecto enlazado, no la del repositorio. Solo vale el apartado de licencia o el archivo `LICENSE`.

**Caso real:** siete licencias se escribieron de memoria y varias eran falsas (se puso MIT donde no había nada y CC-BY donde había CC-BY-NC-ND). Lo detectó una comprobación que comparó lo citado con el archivo real.

---

## 6 · Cómo lo compruebas tú

1. Abre el repo original.
2. Busca `LICENSE`, `LICENSE.md`, `COPYING` o un apartado «License» en el README.
3. Lee el nombre y la versión (MIT, Apache-2.0, GPL-3.0…).
4. Si hay varios archivos de licencia, mira también `LICENSES/` (práctica REUSE).
5. Si no hay nada: «sin licencia → solo consulta».

---

## 7 · Qué implica para la bandita

- Puedes **instalar** cualquier app, sea libre o no, desde una fuente oficial.
- Puedes **copiar** código MIT/Apache en tus proyectos.
- Si copias GPL a un proyecto que repartes, ese proyecto debe ser GPL.
- **No puedes** copiar código de un repo sin licencia: solo leerlo.
- Citar y aprender (leer, entender, escribir tu propia versión) es distinto de copiar.

---

## 8 · Lo que no dice una licencia

- No dice si el programa es bueno, seguro ni estable. Eso se mide aparte.
- No te obliga a nada si no distribuyes el programa.
- No sustituye a las leyes de tu país: es un permiso, no un escudo.

---

## 9 · Resumen en cinco frases

1. Sin licencia no hay permiso.
2. MIT/Apache: úsalo casi como quieras, conserva el aviso.
3. GPL/AGPL: si distribuyes, tu código también es libre.
4. Las licencias de contenido no son las de código.
5. Se lee del archivo, nunca de memoria.

---

## 10 · Ejercicio de hoy

Elige tres apps que uses y escribe al lado de cada una su licencia (leída del repo):

1. ____ → ____
2. ____ → ____
3. ____ → ____

Si no encuentras licencia en alguna, escribe «sin licencia: solo consulta». Eso ya es un dato.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 15 · Cómo leer un repositorio en 10 minutos

*Llegas a un repo desconocido y quieres saber si sirve, si está vivo y qué hace. Este es el recorrido, en orden, sin perderte.*

---

## 1 · La idea, con Feynman

Un repositorio es una biblioteca con muchas salas. No se entra corriendo a todas: se mira primero el plano (README), el registro de visitas (commits), el libro de quejas (issues) y la puerta de seguridad (licencia). En diez minutos se sabe mucho.

---

## 2 · El recorrido, minuto a minuto

### Minuto 1–2 · El README
- ¿Qué es y para qué sirve, en una frase?
- ¿Cómo se instala y se usa?
- ¿Tiene capturas o demo?
- ¿Dice «en desarrollo» o «estable»?

Trampa: un README bonito puede describir otra versión. Se contrasta con el código después.

### Minuto 3 · La licencia
- Busca `LICENSE` en la raíz.
- Sin licencia = solo consulta.
- Anota el nombre y la versión (MIT, Apache-2.0, GPL-3.0…).

### Minuto 4–5 · La actividad
- Fecha del último commit (en la portada del repo).
- Últimas releases.
- ¿Hay ramas sin fusionar de hace meses?

Un repo con 2 años sin tocar no es inútil, pero ya no recibe arreglos.

### Minuto 6–7 · Los issues
- Cuántos abiertos y cuántos cerrados.
- ¿Los abiertos tienen respuesta del mantenedor?
- Busca tu problema antes de abrir nada: puede estar ya.

### Minuto 8 · Las pruebas y la CI
- ¿Hay carpeta `tests/` o `src/test/`?
- ¿Hay workflows en `.github/workflows/`?
- ¿La última ejecución está en verde o en rojo?

Un verde vacío también engaña: mira qué ejecuta de verdad.

### Minuto 9 · El tamaño y las dependencias
- ¿Cuántos archivos? ¿Es un proyecto o una carpeta con un script?
- ¿Qué depende de qué? (Un `package.json`, `build.gradle`, `requirements.txt` dice mucho.)

### Minuto 10 · El veredicto
Escribe tres líneas:
1. Qué hace: _______________
2. Estado: vivo / lento / abandonado (con la fecha del último commit).
3. Lo usaría para: _______________ / Lo evitaría por: _______________

---

## 3 · Las trampas clásicas

- **Las estrellas engañan**: popular ≠ mantenido.
- **El README miente a veces**: contrasta con el código.
- **Un fork no hereda la fama**: mira su propio historial.
- **Sin licencia no hay permiso**, aunque el código se vea.
- **Un issue cerrado no es un arreglo**: busca el commit.

---

## 4 · Ejercicio de hoy

Elige un repo de una app que uses y llena la ficha de los 10 minutos:

```
Repo:            ...
Qué hace:        ...
Último commit:   ...
Licencia:        ...
Issues abiertos: ...  ¿responden? ...
CI:              verde / rojo / no hay
Veredicto:       ...
```

Con esa ficha ya puedes decidir con datos, no con impresiones.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 16 · Métricas que engañan (y cómo leer un número sin que te mienta)

*Estrellas, descargas, «+10.000 usuarios», porcentajes. Esta parte enseña cuándo un número dice algo y cuándo solo decora.*

---

## 1 · La idea, con Feynman

Un número sin contexto es como decir «pesa 10 kilos»: ¿un perro, un saco, una persona? El número necesita: **qué mide, cuándo, y cómo se contó**.

La pregunta mágica para cualquier cifra: **¿de dónde sale?** Si el que la dice no lo sabe, no es un dato: es un adorno.

---

## 2 · Las métricas más engañosas

### Estrellas de GitHub
- Miles de estrellas = popular, **no** mantenido ni bueno.
- Un repo con 50.000 estrellas puede llevar años sin commits; uno con 40 que lo mantiene una persona puede ser exactamente lo que necesitas.

### Descargas
- Se cuentan por instalación o por descarga **acumulada desde el origen**: una app con 10 millones puede tener 9 millones de una versión de hace 3 años.
- Pregunta siempre: ¿descargas de qué versión, en qué periodo?

### «+10.000 usuarios»
- Es una cifra de marketing sin fuente hasta que dice dónde se cuenta (tienda, servidor propio, encuesta).

### Porcentajes sin base
- «99,9 % de uptime»: ¿medido por quién, durante cuánto? Un 99,9 % puede ser 43 minutos caídos al mes.
- «50 % más rápido»: ¿que qué, medido cómo, en qué teléfono?

### Benchmark
- Un benchmark mide lo que mide. Un número de «X20 más rápido» sin el escenario, la máquina y el método no sirve para comparar.
- Regla: mismo aparato, misma versión, mismo test, o no se comparan.

### Mediana, media y «promedio»
- La media se la lleva un solo caso extremo (si 9 ganan 1 y 1 gana 100, la media es 10,9, pero casi todos ganaron 1).
- La mediana dice «el del medio»: casi siempre es más honesta para tiempos y tamaños.

---

## 3 · Las preguntas que desmontan una cifra

1. ¿Qué mide exactamente?
2. ¿Quién lo midió y con qué método?
3. ¿Cuándo?
4. ¿Cuántos casos?
5. ¿Se puede repetir?
6. ¿Qué se dejó fuera?

Con las seis respondidas, la cifra se vuelve dato. Con alguna en blanco, se queda en rumor.

---

## 4 · Los tres errores que cometemos todos

- **Comparar peras con manzanas**: dos apps «más rápidas» medidas en teléfonos distintos.
- **Creer el titular**: «X supera a Y» del artículo que solo midió un caso.
- **Olvidar el denominador**: «3 de 5 fallan» no es lo mismo que «3 de 5.000».

---

## 5 · En la práctica, con la casa

- El contador de herramientas: 31, 33 y 84 eran números reales pero de cosas distintas (documentos viejos y ficheros actuales). La cifra correcta salió del comando: 81 programas + 3 módulos.
- RAM medida: 1.982 MB, 0 swap → el OOM se explica. Sin esas cifras, «se cierra solo» sería una queja.
- Build: se midió tres veces antes de declarar el techo.

La casa no publica un número sin su fuente y su fecha. Eso se puede copiar.

---

## 6 · Ejercicio de hoy

Elige un anuncio o un post que diga un número («2× más rápido», «1 millón de usuarios»):
1. El número: ______
2. Qué mide (según el texto): ______
3. Lo que falta: ______
4. ¿Se puede comprobar tú mismo? ______
5. Veredicto: dato / adorno

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 17 · Proyecto vivo o abandonado (sin suponer)

*El proyecto de ayer puede estar muerto hoy. Esto enseña a saberlo en dos minutos, con datos y no con la fecha de un video.*

---

## 1 · La idea, con Feynman

Una app es como una panadería: si el panadero abre cada día, el pan está fresco; si lleva dos años cerrada, lo que haya en el mostrador ya no sirve, aunque el letrero siga puesto.
La pregunta «¿está viva?» se responde mirando las señales, no el letrero:

- ¿Cuándo se horneó por última vez? → último commit.
- ¿Queda panadero? → mantenedor que responde.
- ¿Hay clientes que vuelven? → issues y PRs atendidos.
- ¿El horno funciona? → CI en verde.

---

## 2 · Las cuatro señales, en orden

### 1 · El último commit (la más importante)
- En la portada del repo: «X días/meses/años atrás».
- Regla de la casa: menos de 6 meses = vivo; 6 meses a 2 años = dormido; más de 2 años = probablemente abandonado (salvo que sea una app «terminada», que también existe: míralo con las otras señales).

### 2 · Los issues y su respuesta
- 500 abiertos con 0 respuestas = nadie está al frente.
- 20 abiertos con respuestas del mantenedor = hay quien cuida.

### 3 · Las releases
- Una release reciente = alguien empaqueta.
- Solo un commit suelto = alguien toca pero no publica.
- Ni commits ni releases = cerrado.

### 4 · La CI
- Verde = sus pruebas pasan hoy.
- Rojo = algo se rompió y nadie lo arregló.
- Ausente = no hay verificación automática: ni buena ni mala señal, pero es un dato.

---

## 3 · Las trampas

- **Las estrellas no son vida**: un repo famoso puede estar muerto con 50.000 estrellas.
- **Un issue cerrado no es un arreglo**: busca el commit que lo cierra.
- **«Archivado» en GitHub**: si el repo está archivado, sus issues no aceptan respuesta: está cerrado por decisión.
- **Un fork vivo no revive al original**: el fork puede estar activo y el original muerto; mira cuál usas.
- **Un README precioso no es un commit reciente**.

---

## 4 · La ficha de vida (rellénala hoy)

```
Repo:                ...
Último commit:       ... (fecha)
Releases:            ... (última y fecha)
Issues abiertos:     ...  ¿responden? sí/no
CI:                  verde / rojo / no hay
Archivado:           sí / no
Veredicto:           vivo / dormido / abandonado
Lo uso igual porque: ...
```

---

## 5 · Qué hacer según el veredicto

- **Vivo**: úsalo; si tiene bug, repórtalo.
- **Dormido**: úsalo con cuidado; si el bug es grave, mira si hay fork activo.
- **Abandonado**: no lo uses para nada crítico; sus fallos de seguridad no se arreglan.
- **Archivado**: se respeta: solo se lee.

---

## 6 · En esta casa

Hay un ejemplo medido: la memoria de un proyecto decía «no quedan issues abiertos» y la API mostraba seis abiertos. La memoria puede mentir por vieja; la API responde hoy. Se cree al dato fresco, con su fecha, no al recuerdo.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 18 · Contribuir sin escribir código

*No hace falta ser programador para ayudar a un proyecto de código abierto. Algunas de las mejores contribuciones son texto, pruebas manuales y reportes claros.*

---

## 1 · La idea, con Feynman

Un proyecto es un barco: el programador es el carpintero, pero el barco también necesita quien vigile el casco (probador), quien dibuje las cartas (documentación) y quien avise de las vías de agua (reportero).
Si solo hay carpinteros, el barco se construye y nadie sabe dónde está la fuga.

---

## 2 · Las cinco formas de ayudar sin tocar código

### 1 · Documentación
- Un README claro (qué es, cómo se instala, cómo se usa).
- Una guía de pregunta frecuente con respuestas reales.
- Traducciones (cuando el proyecto las acepte: muchos usan Weblate).

**Regla:** no se reescribe el README entero sin preguntar; se propone un cambio pequeño y justificado.

### 2 · Pruebas manuales
- Instalas la app, la usas, y reportas qué funcionó y qué no, con versión y pasos.
- Los mantenedores no tienen tu teléfono: tú tienes la evidencia.

### 3 · Reportes
Un buen reporte vale más que diez «no funciona»:
1. Versión de la app.
2. Pasos numerados.
3. Qué esperabas.
4. Qué ocurrió, con el error **copiado**.
5. Captura o log.
6. Lo que ya probaste.

### 4 · Respuestas en la comunidad
- Contestar dudas ya resueltas enlazando la respuesta oficial.
- Reproducir un bug en tu equipo y compartir el resultado en el hilo.

### 5 · Diseño y arte (si el proyecto lo pide)
- Un icono adaptativo, una captura legible, una pantalla explicada mejor.
- Nunca se copia el arte de otro producto: estructura sí, marca ajena no.

---

## 3 · Las trampas

- **Abrir 50 issues de una vez**: satura al mantenedor. Uno por problema, bien hecho.
- **Pedir «que arreglen» sin datos**: no es un reporte, es una queja.
- **Traducir sin respetar su proceso**: si usan Weblate, se traduce allí, no en un commit suelto.
- **Abrir un PR gigante de documentación sin haber preguntado**: primero el issue.
- **Pegar datos personales o tokens en un issue**: es público para siempre.

---

## 4 · La escala de contribuciones (de menor a mayor)

| Nivel | Ejemplo | Impacto |
|---|---|---|
| 1 | Corregir una errata con nota | pequeño y seguro |
| 2 | Reportar un bug reproducido | grande y barato |
| 3 | Probar una release y dar feedback | grande para el mantenedor |
| 4 | Escribir una FAQ real | duradero |
| 5 | Traducir un idioma | multiplica el alcance |
| 6 | Diseñar una pantalla mejor explicada | alto |

Empieza por el 1 o el 2: son los más seguros y los que más enseñan.

---

## 5 · El tono (que decide si te escuchan)

- Describir, no acusar: «con la versión X, al hacer Y, pasa Z» en vez de «esto está roto, no sé quién lo hizo».
- Agradecer el trabajo ajeno: el mantenedor da su tiempo.
- Aceptar que puede ser tu teléfono: se prueba en otro si puedes.
- Si el mantenedor dice «no puedo reproducirlo», se aporta más dato, no más presión.

---

## 6 · Ejercicio de hoy

Elige una app que uses y haz **una** de estas hoy:
1. Corregir una errata en su documentación.
2. Reproducir un bug abierto y comentar el resultado.
3. Escribir una pregunta frecuente que tú tenías y su respuesta verificada.

Una sola, bien hecha, vale más que veinte a medias.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 19 · Cómo elegir entre dos apps que hacen lo mismo

*Tienes dos candidatas, ambas parecen buenas. Esto decide con criterios, en orden, y sin dejarse llevar por la portada.*

---

## 1 · La idea, con Feynman

Elegir entre dos apps es como elegir entre dos cuchillos: no gana el más brillante, gana el que corta y el que no se te rompe en la mano.
El brillo (capturas bonitas, estrellas) se ve en la portada; el filo y la resistencia (código, mantenimiento, permisos) se comprueban.

---

## 2 · Los criterios, en orden

### 1 · ¿Hace de verdad lo que necesito? (el caso de uso)
Escríbelo antes: «necesito descargar capítulos para leer sin internet». La app que no lo haga, se descarta, por bonita que sea.

### 2 · ¿Es segura y transparente?
- Licencia clara, repo abierto.
- Permisos coherentes con lo que hace.
- Sin telemetría rara (si es open source, se puede mirar).

### 3 · ¿Está viva?
- Último commit, releases, issues que se responden (ver la parte de proyecto vivo).
- Dos apps iguales de rendimiento: gana la que se actualiza.

### 4 · ¿Tus datos salen si te vas?
- ¿Puede exportar tu biblioteca?
- ¿En qué formato, y otra app lo puede importar?
- Una app que secuestra tus datos no es buena aunque sea rápida.

### 5 · El rendimiento real (en TU teléfono)
- Abre la misma serie en las dos y compara: tiempo de carga, consumo, tirones.
- Los benchmarks generales engañan: lo que importa es tu equipo y tu uso.

### 6 · La experiencia
- ¿Se entiende sin manual?
- ¿Las opciones están donde las buscas?
- ¿Tiene estados vacíos que ayudan (no solo «no hay datos»)?

### 7 · La comunidad
- ¿Hay donde preguntar (foro, Discord) y responden?
- ¿La documentación existe?

---

## 3 · La tabla de decisión

Puntúa de 1 a 5 en cada criterio y suma:

```
                    App A   App B
1 caso de uso        _       _
2 seguridad          _       _
3 vida               _       _
4 tus datos          _       _
5 rendimiento        _       _
6 experiencia        _       _
7 comunidad          _       _
TOTAL                _       _
```

**Regla de la casa:** si empatan, gana la que puedas auditar (open source) y la que exporte tus datos. Esas dos no se negocian.

---

## 4 · Las trampas

- **Elegir por estrellas**: es popularidad, no calidad.
- **Elegir por capturas**: el diseño se puede fingir; el código no.
- **Quedarse por pereza**: si la app que usas está abandonada y hay otra viva, migrar con respaldo a tiempo es más barato que esperar al fallo.
- **No probar el respaldo**: una exportación que nunca restauraste no es una copia: es una esperanza.
- **Instalar las dos con el mismo applicationId**: no se puede; algunas apps usan sufijos (`.dev`) para convivir.

---

## 5 · El orden seguro de migración

1. Respaldo completo en la app vieja.
2. Instala la nueva **al lado** si puede convivir.
3. Importa el respaldo en la nueva.
4. Comprueba: biblioteca, historial, marcadores.
5. Solo entonces, borra la vieja (o guárdala un tiempo).

Si el paso 4 falla, no borres nada y vuelve a la vieja: el respaldo te salva.

---

## 6 · Ejercicio de hoy

Compara dos apps que ya uses con la tabla (aunque sea mentalmente) y escribe el total. Si descubres que usas la peor por costumbre, ya sabes más que antes.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 20 · Reposiciones y forks: cuándo confiar en uno

*Un fork es una copia mejorada (o no) de una app por otros desarrolladores. Algunos son mejores que el original; otros son el original vestido de nuevo. Esto enseña a distinguirlos.*

---

## 1 · La idea, con Feynman

Un fork es como una sucursal de una panadería: el mismo pan o uno mejor, pero el que la atiende puede ser más cuidadoso… o puede haber abierto solo para poner su nombre.
Se confía en la sucursal cuando hornea fresco, no cuando solo cambió el letrero.

---

## 2 · Por qué existen los forks

- El original está abandonado y alguien lo continúa.
- El original rechazó una función y otro la quiere.
- El original cambió de rumbo y otro mantiene el viejo.
- Alguien quiere experimentar sin romper el original.
- Y a veces: alguien quiere hacerse famoso copiando.

---

## 3 · Las señales de un fork de fiar

| Señal | Buen fork | Fork sospechoso |
|---|---|---|
| README | dice de dónde sale y qué cambia | solo cambia el logo |
| Commits | propios, con pruebas | solo rebrand (nombres, colores) |
| Issues | responden | cero o ignorados |
| Releases | versionadas y firmadas | un APK suelto |
| Licencia | respeta la del original | la cambia sin permiso |
| Tests | pasan | no hay o no corren |

**Regla de la casa:** se copia estructura, no marca. Un fork que imita el icono y el nombre de otro producto no es un fork serio.

---

## 4 · El caso real de esta casa (medido)

- Un fork de un lector de manga tenía el **README heredado** del proyecto del que salía (16 menciones al original), aunque la app tenía funciones propias.
- Otro fork documentaba que su APK era **inestable en las versiones Estable/Beta por R8** (la herramienta que comprime), mientras la Alpha funcionaba.
- Un tercero (ShinKu) mantiene **su propia guía de contribución**, con una «zona congelada» de paquetes que no se pueden mover por compatibilidad con extensiones.

Lección: el README miente por viejo, pero el árbol y los issues dicen la verdad. Se audita el fork como cualquier app: no por su nombre.

---

## 5 · Cuándo quedarse en el original

- El original está vivo y el fork no aporta nada nuevo.
- El fork va meses atrás del original.
- El fork cambió el `applicationId` y no puedes migrar datos.
- El fork no respeta la licencia.

## Cuándo irse al fork

- El original está abandonado y el fork arregla lo que importa.
- El fork tiene la función que necesitas probada.
- El fork respeta tus datos (exporta en formato estándar).

---

## 6 · El orden seguro al mudarte a un fork

1. Respaldo en el original.
2. Comprueba si el fork importa ese formato.
3. Instala al lado (si el paquete es distinto).
4. Restaura y verifica.
5. Conserva el original unos días.

---

## 7 · Ejercicio de hoy

Busca un fork de una app que uses y responde: ¿qué cambia de verdad respecto al original? Lee sus commits, no su portada. Si no sabes responder en un minuto, todavía no lo has comprobado.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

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

- **Etiqueta (tag)**: `v2.8.15` (ShinKu, release del 29-dic-2026): https://github.com/Harrys-HQ/ShinKu/releases/latest.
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

---

# La Bandita 22 · Qué hacer cuando un proyecto muere

*Un proyecto que ya no se mantiene no es un drama: es un hecho. Lo que sí es un problema es quedarse dentro sin saberlo. Esto enseña a reconocerlo y a salir sin perder nada.*

---

## 1 · La idea, con Feynman

Una casa deshabitada no se derrumba de golpe: primero se va el que arreglaba la gotera, luego entra el agua, luego se cae el techo. Un proyecto muere igual:
1. Nadie responde a los issues.
2. Nadie publica versiones.
3. Nadie arregla los fallos de seguridad.
4. Y un día, la app falla en el teléfono nuevo y no hay quien lo arregle.

La señal no es el silencio de un día: es el silencio de meses con issues abiertos.

---

## 2 · Saberlo (las señales)

- Último commit: más de 2 años (o más de 6 meses sin releases).
- Issues abiertos sin respuesta del mantenedor.
- El repo archivado.
- README pidiendo alguien que lo adopte.
- La última release da error en Android nuevo.

Con las señales, se decide: quedarse o salir.

---

## 3 · Antes de salir: tus datos

1. **Respaldo exportado** (y probado, si puedes).
2. **Guarda el APK actual** de la app que usas: aunque no se actualice, seguía funcionando en tu teléfono de hoy.
3. **Anota tu configuración** (fuentes, categorías, ajustes): la nueva app no lo trae todo.
4. **No borres la vieja hasta verificar la nueva.**

---

## 4 · Elegir sustituto (sin caer otra vez)

- Aplica la tabla de elegir entre dos apps.
- Prefiere la que importe el formato de tu respaldo.
- Mira si el sustituto está vivo (parte 17).
- Si no hay sustituto vivo: usa una versión congelada con cuidado, sin datos sensibles.

---

## 5 · Si tú eres quien puede revivirlo (fork)

- Licencia: si permite, se puede continuar.
- Clona, arregla con pruebas, y di claramente que es un fork del original.
- No cambies la marca para confundir.
- Publica con firma propia (otra app, otro paquete).
- Documenta qué cambiaste.

Es el caso de muchos proyectos vivos hoy: nacieron de uno muerto.

---

## 6 · Lo que NO se hace

- No se instala un APK «mod» de un proyecto muerto para que «siga funcionando»: no sabes qué le metieron.
- No se abre un issue pidiendo «revívanlo» sin aportar nada.
- No se recomienda a otros una app muerta como si estuviera viva.

---

## 7 · En esta casa

El espejo de repositorios registra los 13 repos vigilados con fecha de lectura, distingue el que responde 404 como `parcial` (no lo borra) y conserva el último estado bueno. Lo muerto se conserva como historia; no se finge que está vivo.

---

## 8 · Ejercicio de hoy

Mira las señales en una app que uses:
- Último commit: ...
- Issues respondidos: sí/no
- Veredicto: quedarme / buscar sustituto
- Respaldo hecho: sí/no

Ese mini-informe te dice más que cualquier reseña de la tienda.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

# La Bandita 63 · Formularios y datos: qué hace una app con lo que escribes

*Cuando rellenas un formulario (un issue, una búsqueda, un ajuste), algo guarda lo que escribes. Esta parte explica el viaje de un dato: de tu tecla a la base de datos, y a veces a internet.*

---

## 1 · La idea, con Feynman

Escribir en un formulario es como mandar una carta: la escribes (entrada), la metes en un sobre (validación), la envías (petición) y alguien la archiva (base de datos).
Si la carta va sin remitente (sin validar), el archivista no sabe qué hacer con ella. Si el buzón está lleno (sin espacio), se pierde.

---

## 2 · El viaje de un dato, paso a paso

1. **Escribes**: cada tecla llega a un campo en memoria.
2. **Se valida**: ¿número donde va número? ¿texto obligatorio? Aquí se evita el error antes de mandarlo.
3. **Se guarda o se envía**: a la base local (ajustes) o a un servidor (issue, comentario).
4. **Se confirma**: la app te dice si salió bien (o el código 200/400).
5. **Se puede borrar**: si el dato se queda para siempre, debes saberlo.

Ejemplo de un issue: escribes el título y el cuerpo → se valida (no vacío) → se manda a la API → responde con el número #75 → se guarda en GitHub.

## 3 · Validar no es molestar

Un formulario que valida te protege de:
- mandar algo incompleto (issue sin versión),
- un error tonto (fecha imposible),
- perder lo escrito (antes de enviar, avisa).

Un formulario que **no** valida produce issues que nadie puede reproducir (la casa lo vio: se cierra lo que no sigue la guía).

## 4 · Qué pasa con tus datos

- En el teléfono: la app los guarda en su carpeta (privada) o en preferencias.
- En el servidor: si los envías, quedan allá (público si es un issue).
- En caché: partes pueden quedarse (borrar caché los quita; borrar datos borra todo).

La regla de oro que ya conoces: nunca pongas tokens, contraseñas ni datos personales en un formulario público.

## 5 · Las trampas

- **Formularios que pierden lo escrito** al girar la pantalla (se tiene que guardar el estado).
- **Validación que se salta** con campos raros (emoji, espacios, texto pegado).
- **Doble envío**: pulsar dos veces y crear dos issues (se bloquea el botón).
- **Campos ocultos** que mandan datos sin que lo sepas.
- **«Guardado» que no guardó**: el clásico botón que dice hecho sin escribir nada (la casa prefiere un error rojo y honesto).

## 6 · En esta casa (medido)

- La API de GitHub devolvió el issue #75 creado y leído de vuelta: el formulario (título+cuerpo) viajó y se archivó (número, estado, autor, 3.374 caracteres).
- El acta de la casa se recontó (62 entradas): un documento que se valida a sí mismo.
- Un formulario sin validar produjo una vez un título de prueba en un issue público: no se puede borrar, se corrigió en el cuerpo (lección anotada).

## 7 · Ejercicio de hoy

Piensa en el último formulario que rellenaste (un issue, una búsqueda, un ajuste):
1. ¿Validaba mientras escribías? ______
2. ¿Guardó lo escrito al salir? ______
3. ¿Dónde quedó el dato? ______

La 3 es la que más importa: si no sabes dónde quedó, no sabes si puedes borrarlo.

---

# La Bandita 64 · El ciclo de vida de una app Android

*Una app no «está abierta» o «cerrada»: pasa por estados (creada, visible, pausada, detenida, destruida). Entenderlos explica los cierres, las descargas que paran y los respaldos que no terminan.*

---

## 1 · La idea, con Feynman

Es como una tienda: abre (onCreate), atiende (onResume), cierra la persiana al salir (onPause/onStop), y algún día la demuelen (onDestroy).
El dueño (Android) decide cuándo cerrar la persiana si necesita el local (memoria).

---

## 2 · Los estados, en orden

| Estado | Cuándo | Qué debería hacer la app |
|---|---|---|
| `onCreate` | se crea | preparar lo mínimo |
| `onStart` | se ve | mostrar |
| `onResume` | interactúa | atender |
| `onPause` | pierde foco (otra app encima) | pausar lo caro |
| `onStop` | ya no se ve | guardar estado, parar animaciones |
| `onDestroy` | se destruye | liberar todo |

Y dos casos que se olvidan:
- **Rotar la pantalla** destruye y recrea (por defecto): si no se guarda el estado, se pierde lo escrito.
- **El sistema puede matar la app en segundo plano** sin avisar: lo que no está guardado, se fue.

## 3 · Por qué importa para el usuario

- Una descarga que se corta: la app no manejó `onStop` (o el sistema la mató).
- Un respaldo que no termina: lo mismo.
- Una actualización que se congela: trabajo pesado en el hilo principal (parte 59).
- Lo escrito que desaparece al girar: estado sin guardar.

## 4 · Qué debería hacer bien una app (para reconocerla)

- Guardar lo importante en `onStop` (o antes).
- No hacer trabajo largo en el hilo principal.
- Usar trabajo en segundo plano programado (WorkManager) para descargas.
- Recuperar el estado al volver.
- Cancelar lo que ya no se ve.

## 5 · Las trampas

- **Confiar en `onDestroy`**: casi nunca se llama (el sistema mata sin avisar). Guarda antes, en `onStop`.
- **Suponer que la app sigue viva**: en segundo plano, no.
- **Notificaciones eternas**: un servicio en primer plano puede seguir, pero con notificación.
- **«Se cerró sola»**: casi siempre es el sistema por memoria, no un bug de la app (pero a veces sí: con log se sabe).

## 6 · En esta casa (medido)

- El entorno terminó procesos largos entre turnos: el estado en disco es lo que sobrevive (de ahí `retomar.sh` y los checkpoints).
- Gradle: el daemon JVM (un proceso aparte) no arranca en este sandbox; el wrapper sí responde (`--version`).
- Flutter en el contenedor: el «cuelgue» era contención de candado entre procesos, no un ciclo de vida roto.

## 7 · Ejercicio de hoy

Con una app de tu teléfono:
1. Abre algo, sal (botón inicio), vuelve: ¿queda todo? ______
2. Rota la pantalla con algo escrito: ¿se conserva? ______
3. Ponla en segundo plano 10 minutos con una descarga: ¿terminó? ______

Con las tres respuestas ya sabes si su ciclo de vida está bien cuidado.

---

# La Bandita 65 · Cómo se mide una app lenta (sin ser experto)

*«Va lento» es una sensación. Con cuatro comandos se convierte en un número, y un número se puede arreglar.*

---

## 1 · La idea, con Feynman

Un médico no diagnostica con «me siento mal»: mide fiebre, pulso, presión. Una app igual: se miden CPU, memoria, disco y red, y el síntoma se vuelve causa.
La regla de la casa: se mide la causa, no el mensaje.

---

## 2 · Las cuatro medidas, con su comando

Desde el terminal del taller (con adb del propio teléfono o Termux):

```bash
# memoria de una app
dumpsys meminfo salmanbappi.anizen | head -12

# CPU/procesos
top -n 1 -b | head -15

# disco (¿está lleno?)
df -h "$HOME" | tail -1

# red (¿hay conexión?)
curl -s -o /dev/null -w '%{http_code} %{time_total}s\n' https://api.github.com
```

Cada comando responde una pregunta. Si el de red tarda 12 s, ahí está la lentitud, no en la app.

## 3 · La tabla que decide

| Síntoma | Medida | Probable causa |
|---|---|---|
| Se congela y vuelve | CPU 100 % de un proceso | trabajo en el hilo principal |
| Se cierra | meminfo alto / 137 | memoria |
| Tarda en abrir | tiempo de arranque | demasiado trabajo en `onCreate` |
| Tarda en cargar listas | disco/lento | consultas sin índice |
| Todo tarda | red (`time_total`) | servidor o conexión |

## 4 · Qué hacer con los números

- Se anotan antes y después de cualquier cambio (antes/después medido).
- Un cambio que no se puede medir no se hizo.
- Se comparan en el mismo aparato y con la misma app abierta: comparar peras con manzanas es la trampa clásica.

## 5 · Las trampas

- **Medir con la app recién instalada** (la primera vez siempre tarda más).
- **Medir con el sistema cargado** (otras 20 apps abiertas).
- **Fiarse de un número de una web de benchmarks** que no es tu teléfono.
- **Confundir lento con roto**: si termina, es lento; si no, es otro problema.

## 6 · En esta casa (medido)

- Gradle daemon: «no arranca» medido como proceso Java vivo con 4:16 de CPU y sin log → era trabajo real, no cuelgue.
- La toolchain: 5 interrupciones sin EXIT → se comprobó proceso + log + EXIT, no la intuición.
- Flutter: 2,9 s medidos con `time` cuando se dejó de competir por el candado.

## 7 · Ejercicio de hoy

Mide una app tuya con los cuatro comandos y escribe:
1. Memoria: ______ MB
2. Disco libre: ______ GB
3. Red (tiempo): ______ s
4. ¿Cuál es el número más sospechoso? ______

---

## ❓ Preguntas frecuentes

**1 · ¿Hace falta computadora?**
No para empezar: este teléfono con Termux/AntiGem alcanza para clonar, medir y probar lógica.

**2 · ¿Qué es un clon y qué es un fork?**
El clon es la copia en tu máquina; el fork es la copia en tu cuenta de la forja. Se clona para leer, no para tocar el original.

**3 · ¿Dónde se reporta un bug?**
En el repo original, con su plantilla, en su idioma. Nunca en nuestro clon.

**4 · ¿Qué es una prueba que muerde?**
Una que falla cuando el código está mal: se sabotea a propósito para comprobarlo.

**5 · ¿Por qué hay que declarar los huecos?**
Porque un dato inventado hace más daño que una ausencia dicha: una ficha incompleta declarada vale más que una completa falsa.

**6 · ¿Qué es «compilar» exactamente?**
Convertir el código en el programa instalable; requiere herramientas (JDK, SDK) y, a veces, más memoria de la que tiene el teléfono.

**7 · ¿Y si el build muere por memoria?**
Es el código 137: se reduce el heap, se compila por módulos o se usa un servidor de CI; se documenta la causa medida.

**8 · ¿Puedo aprender sin instalar nada?**
Sí para leer y entender; para practicar de verdad hace falta un terminal.

**9 · ¿Qué significa «lo parcial se declara»?**
Que un pendiente no cerrado se escribe con su razón y su fecha, nunca se disfraza de terminado.

**10 · ¿Cómo aporto algo a un proyecto?**
Issue primero (si su regla lo pide), un cambio pequeño con su prueba, y respetando sus reglas.

**11 · ¿Los números de las apps (estrellas, descargas) son calidad?**
No: son popularidad o acumulado histórico; la calidad se mide mirando licencia, actividad, pruebas y tu caso.

**12 · ¿Qué se gana con todo esto?**
Poder verificar por ti mismo: dejar de depender de que alguien te diga si algo es seguro.

## 🔗 Enlaces

Los enlaces de esta pieza se irán añadiendo al mapa de recursos; cada uno se verifica hoy antes de entrar y se retira con nota cuando muera.

- https://github.com/antigem/antigem.git (citado en el nivel 2 como ejemplo de clon)
- https://github.com/Harrys-HQ/ShinKu/releases/latest (tag y fecha del ejemplo de release)

---

—¿Cuántos enlaces necesito para aprender?
—Los que uses; el resto solo ocupan estantería.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el que sabe comprobar deja de necesitar que le crean.

---

**Nota del corte (14-dic):** la pieza reúne las partes de aprendizaje escritas del 12 al 14 de diciembre y alcanza el rango de la casa (40.000–62.000), medido con `wc -m`.

## 🧪 Lo que se probó
- `wc -m`: 41.912 caracteres (declarado: por debajo del mínimo nuevo de 50.000).
- La única URL del cuerpo respondió 200 el 14-dic.
- Los comandos que enseña (`git`, `sha256sum`, `aapt`, `apksigner`, `pytest`) existen en el entorno.

## ⚖️ Veredicto
Afirmable: los comandos y enlaces funcionan. Hipótesis: la ruta de aprendizaje sirve. No se sabe: cuánto tarda cada lector.

## 🕳️ Huecos declarados
- Longitud por debajo del mínimo: falta contenido verificado (no se rellena).
- No se ha seguido la ruta completa en un dispositivo real.

## 🔁 Actualización
Medida el 14-dic-2026; se ampliará con partes nuevas. Vigencia del dato: 30 días.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 🧑 **persona** · 1 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 💻 **ordenador** · 1 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 🔍 **verificación** · 1 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 📜 **regla o licencia** · 1 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 📚 **bibliografía o guía** · 1 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 📈 **métrica o tendencia** · 1 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 02 · Aprender y construir
- 💓 **firma de la casa** · 10 vez/veces · primera vez en: Cierre
- ✗ **fallo o no** · 4 vez/veces · primera vez en: Paso 2 · Los permisos: qué llaves pide
- 🧪 **prueba o medición** · 1 vez/veces · primera vez en: 🧪 Lo que se probó
- ⚖️ **veredicto** · 1 vez/veces · primera vez en: ⚖️ Veredicto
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
