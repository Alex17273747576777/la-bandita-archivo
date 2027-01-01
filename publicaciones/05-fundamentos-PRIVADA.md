# Publicación 05 · Los fundamentos, explicados

⏱️ Tiempo estimado de lectura atenta: 43–46 minutos

La Bandita · 14 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 📖 Estudiar documentación
├── 🧮 Algoritmo
├── 🔌 API
├── 🗄️ Base de datos
├── 🖥️ Servidor
├── 🌙 Segundo plano
├── 🧠 Memoria RAM
├── 📜 Log
├── 🔑 Hash y llaves
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La quinta guía de La Bandita: los fundamentos técnicos que explican casi todo lo demás, contados desde cero y sin matemáticas.

**Qué se verifica aquí.** Cada concepto se explica con un ejemplo real de este ecosistema, y cada número sale de una medición de la casa, no de la memoria.

**Qué se aprende.** A estudiar documentación ajena, qué es un algoritmo y su coste, una API y sus códigos, una base de datos, un servidor y por qué se cae, el trabajo en segundo plano, la memoria RAM y el famoso 137, a leer un log, y qué son un hash y las llaves públicas/privadas.

**A quién le sirve.** A quien usa apps de manga/anime y quiere entender qué pasa cuando algo falla, y a quien empieza a programar y necesita el vocabulario real.

**Qué NO encontrarás.** Fórmulas sin ejemplos, jerga sin traducir, ni la promesa de que todo esto sustituye a practicar: leer explica, hacer enseña.

---

# La Bandita 49 · Cómo estudiar documentación ajena

*La documentación de un proyecto ajeno es su manual de instrucciones. Leerla bien ahorra días; leerla mal los quema.*

---

## 1 · La idea, con Feynman

Estudiar documentación es como leer el mapa de una ciudad que no conoces: primero buscas dónde estás, después la calle que necesitas, y solo al final el barrio entero.
El error de novato: leer el mapa entero de arriba abajo. El acierto: ir con una pregunta.

---

## 2 · El orden que funciona

1. **README**: qué es, cómo se instala, cómo se usa.
2. **La guía de inicio** (getting started): el primer camino feliz.
3. **El índice** (docs/): qué hay y dónde.
4. **La página de TU problema** (no antes): busca la función o el error.
5. **El código**: cuando la documentación no alcanza, el código es la verdad.
6. **Los issues/changelog**: si algo cambió, está ahí.

## 3 · Leer con un lápiz

- Apunta las preguntas antes de leer: «¿cómo se configura?», «¿qué versión?».
- Subraya lo que responde.
- Anota lo que NO encuentras (esos son los huecos que luego reportas).
- Al final: escribe la respuesta con tus palabras. Si no puedes, no lo entendiste.

## 4 · Las cinco preguntas que siempre responden

1. ¿Qué versión documenta? (¿la mía?)
2. ¿Qué requisitos tiene?
3. ¿Cuál es el ejemplo mínimo que funciona?
4. ¿Dónde falla habitualmente? (FAQ, troubleshooting)
5. ¿Cómo sé que lo hice bien?

## 5 · Las trampas

- **Documentación desactualizada**: contrasta con el código (versión).
- **Ejemplos que no funcionan**: suelen ser de otra versión. Pega el error.
- **Documentación oficial vs. tutoriales de terceros**: primero la oficial, luego la comunidad.
- **Leer sin hacer**: la mitad se olvida. Haz el ejemplo.
- **Confundir la doc del proyecto con la de la herramienta que usa**: cada una tiene la suya.

## 6 · En esta casa (medido)

- ShinKu tiene `docs/` (arquitectura, diseño, FAQ, benchmarks) y `PROJECT_MEMORY.md` como punto de entrada; su AGENTS pide leer primero la memoria y ver el estado real antes de auditar.
- Antigem tiene `ISSUE_GUIDE.md`, `CONTRIBUTING.md` y `docs/`; su `AGENTS.md` limita lo que un agente debe tocar.
- La regla de la casa: se cita el fichero y la línea reales, nunca una estructura de memoria.

## 7 · Ejercicio de hoy

Elige una herramienta que uses (por ejemplo git) y busca en su documentación oficial:
1. El comando que resuelve algo que haces a mano: ______
2. Un ejemplo oficial que hayas probado: ______
3. Algo que no entendiste y anotaste: ______

Con tres respuestas, has estudiado más que leyendo veinte páginas sin pregunta.

---

# La Bandita 50 · Qué es un algoritmo (sin matemáticas)

*La palabra suena a matemáticas. En realidad es una receta ordenada: pasos finitos para resolver algo. Lo usas cada día.*

---

## 1 · La idea, con Feynman

Un algoritmo es una receta de cocina: ingredientes (datos), pasos en orden, resultado.
- Hacer café: pasos finitos, resultado claro.
- Buscar tu manga en la biblioteca: mirar una por una (lento) o saltar a la estantería correcta (rápido).
Ambas son algoritmos; la diferencia es el **coste**.

---

## 2 · Tres ejemplos de la vida

1. **Ordenar tu biblioteca**: por título (alfabético), por autor, por leídos. Tres algoritmos, tres órdenes.
2. **Buscar la palabra en un libro**: página por página (búsqueda lineal) o índice alfabético (búsqueda binaria).
3. **Una receta de arepas**: pasos exactos; si cambias el orden, saben distinto.

## 3 · El coste, dicho sin fórmula

- **Lineal**: mirar N cosas una por una. 10.000 mangas → hasta 10.000 miradas.
- **Binaria**: partir a la mitad cada vez. 10.000 → ~14 miradas (log₂).
- **Cuadrática**: comparar cada una con todas. 10.000 → 100 millones (se siente lento).

Eso es todo lo que hace falta saber: el algoritmo decide cuánto trabajo crece con los datos.

## 4 · Qué hace bueno a un algoritmo

1. **Correcto**: da el resultado correcto.
2. **Finito**: termina.
3. **Eficiente**: no hace trabajo de más.
4. **Claro**: otra persona lo puede seguir.

## 5 · Las trampas

- **Confundir algoritmo con programa**: el algoritmo es la idea; el programa, una implementación.
- **«Funciona con mis datos»**: prueba con bordes (vacío, uno, miles, repetidos).
- **Optimizar sin medir**: primero se mide dónde duele.
- **Recursión sin caso base**: el algoritmo que se llama a sí mismo sin parar (infinito).

## 6 · En esta casa (medido)

- el decodificador de ShinKu: elige entre decodificar regiones o el bitmap completo según el formato, y trocea en bandas para no cargar la página entera (un algoritmo de memoria, explicado en el issue #75).
- el espejo: compara 13 cabezas en 20 s porque no descarga los repos (evita el trabajo de más).
- el validador de publicaciones: recorre una vez y comprueba 13 cosas (lineal, no cuadrático).

## 7 · Ejercicio de hoy

Escribe el algoritmo de algo que haces a diario (preparar el desayuno):
1. Pasos, numerados: ______
2. ¿Termina? ______
3. ¿Qué pasa si falta un ingrediente? ______

El punto 3 es el que enseña: un algoritmo sin manejo de errores es una ilusión.

---

# La Bandita 51 · Qué es una API, con ejemplos del mundo real

*API suena a cosa de programadores. Es, simplemente, la ventanilla donde un programa pide algo a otro.*

---

## 1 · La idea, con Feynman

Una API es el mostrador de un restaurante: tú (la app) pides del menú (funciones permitidas), el cocinero (el servidor) prepara, y te devuelve el plato (la respuesta).
No entras a la cocina: pides por el mostrador. Eso protege la cocina y te da un menú claro.

---

## 2 · Ejemplos reales que ya usas

- **La API de GitHub**: `gh api repos/...` pide datos y los devuelve en JSON. Es como pedir «el menú de este restaurante» y que te den exactamente ese plato.
- **La API de AniList**: la app pide tu lista y AniList contesta con tus series y episodios.
- **La API de la tienda de apps**: la app pregunta «¿qué versión hay?» y la tienda responde.
- **La API de un banco** (no pública): el cajero pide «saldo de esta cuenta» y el banco responde.

## 3 · Las piezas de una API

- **Petición**: qué quieres y a quién (`GET /repos/owner/repo`).
- **Método**: leer (GET), crear (POST), cambiar (PATCH/PUT), borrar (DELETE).
- **Parámetros**: filtros (`?state=open`).
- **Autenticación**: la llave (token) que dice quién eres.
- **Respuesta**: datos (JSON) y un código (200 bien, 404 no existe, 403 prohibido, 500 error del servidor).

## 4 · Los códigos, en lenguaje humano

| Código | Significa |
|---|---|
| 200 | bien, aquí está |
| 301/302 | se mudó, ve a la nueva dirección |
| 400 | pediste mal |
| 401/403 | no sé quién eres / no puedes |
| 404 | no existe |
| 429 | vas muy rápido, espera |
| 500/502 | el servidor falló |

Con esta tabla ya puedes leer un error sin adivinar.

## 5 · Las trampas

- **Confundir API con app**: la API es el mostrador; la app es el cliente que pide.
- **Guardar tokens en el código**: los tokens son contraseñas (ver la parte de seguridad).
- **No respetar el límite** (rate limit): te bloquean por abuso.
- **No comprobar el código**: un 200 con contenido vacío no es lo mismo que un 404.
- **Suponer la respuesta**: la API es un contrato; se lee su documentación.

## 6 · En esta casa (medido)

- el espejo de estado consulta la API de GitHub: 13 repos en ~20 s, guardando el código HTTP de cada uno (un 404 se declara `parcial`, no se borra).
- números medidos por la API hoy: 70 repos de la guía maestra vivos, 0 borrados; 87 issues abiertos en la cuenta.
- La regla de la casa: se cita la salida de la API con fecha, no de memoria.

## 7 · Ejercicio de hoy

Abre una API pública en el navegador (por ejemplo `https://api.github.com/repos/antigem/antigem`):
1. Código de respuesta: ______
2. Tres campos que traiga: ______
3. Qué pasa si pides un repo que no existe (añade `/nonexistent`) → código: ______

Con eso has visto el 200 y el 404 con tus ojos.

---

# La Bandita 52 · Qué es una base de datos y por qué importa

*Tu biblioteca de mangas, tus marcas, tus ajustes… todo vive en una base de datos. Entenderla explica por qué a veces una app «se cierra» o «pierde» cosas.*

---

## 1 · La idea, con Feynman

Una base de datos es un archivo ordenado con reglas: como una biblioteca con fichas, donde cada libro tiene su tarjeta con autor, título y estante, y nadie mueve un libro sin actualizar la tarjeta.
La regla es lo que la hace fiable: si dos personas apuntan a la vez, la biblioteca decide quién escribe primero.

---

## 2 · Las palabras en claro

- **Tabla**: una hoja del archivo (mangas, capítulos, categorías).
- **Fila/registro**: un manga concreto.
- **Columna/campo**: título, autor, estado, fecha.
- **Consulta**: «dame todos los mangas leídos este año».
- **Transacción**: o se hacen los cambios todos, o ninguno (evita medias bases).
- **Índice**: el buscador rápido del archivo (como el índice de un libro).
- **Migración**: el cambio de la estructura cuando la app se actualiza.

## 3 · Por qué importa en tu teléfono

- Tu biblioteca es una base (SQLite, normalmente).
- Los respaldos son copias de esa base en otros formatos.
- Cuando actualizas, la app puede **migrar** la base: si falla a medias, se cierran cosas.
- Los duplicados son filas repetidas en la base.
- Un índice que falta hace las listas grandes lentas.

## 4 · Las trampas

- **Apagar el teléfono a mitad de una migración** → base a medias.
- **Borrar los datos de la app** → se borra la base entera (no «solo caché»).
- **Respaldos viejos de una versión que no entiende la nueva** → restaurar un backup de hace un año puede fallar.
- **Editar la base a mano con otra app** → corrupción.
- **Tener la app abierta dos veces** escribiendo → conflictos.

## 5 · Lo que una base buena garantiza

1. **Atomicidad**: o todo o nada.
2. **Consistencia**: las reglas se cumplen.
3. **Aislamiento**: dos escrituras no se pisan.
4. **Durabilidad**: lo confirmado no se pierde.

Es el famoso ACID. Suena grande; significa: *no deja la biblioteca a medias*.

## 6 · En esta casa (medido)

- el registro de la-bandita son 6.864 fichas JSON validadas contra un esquema: la base de datos explicada en su `docs/CODIGO.md`.
- AniZen y ShinKu usan SQLDelight (`.sq`/`.sqm`): las tablas reales (`mangas.sq`, `chapters.sq`) se citan del árbol, nunca de un fork.
- el respaldo OOM que documenta la casa: cargar el respaldo entero en memoria antes de escribirlo en la base es lo que mata a la app en teléfonos pequeños.

## 7 · Ejercicio de hoy

Abre las notas de tu app de lectura mentalmente y responde:
1. Qué datos son tuyos: ______
2. Dónde viven: ______
3. Cómo los exportas: ______

Si no sabes la 3, haz un respaldo hoy: es la respuesta práctica.

---

# La Bandita 53 · Qué es un servidor (y por qué a veces se cae)

*«El servidor está caído» se dice mucho y se entiende poco. Un servidor es un ordenador que atiende peticiones; caerse puede significar diez cosas distintas.*

---

## 1 · La idea, con Feynman

Un servidor es el cocinero de un restaurante enorme: recibe pedidos de muchos clientes a la vez, los prepara, y devuelve platos. Si se llena de pedidos, la cola crece; si se cae la nevera, no cocina.
Tu teléfono es el cliente: pide. El servidor responde.

---

## 2 · Qué hace un servidor

- Escucha en una dirección (y un puerto).
- Recibe peticiones (las APIs de la parte 51).
- Procesa (consulta una base de datos, genera una imagen…).
- Responde (datos o un código de error).

## 3 · Por qué «se cae» (las causas reales)

| Causa | Qué se ve | Qué significa |
|---|---|---|
| Se acabó la memoria | 500 / 502 / timeouts | demasiados pedidos a la vez |
| Disco lleno | errores al escribir | logs o caché sin límite |
| Base de datos lenta | respuestas lentas | muchas consultas pesadas |
| Despliegue roto | 502 justo tras una versión | el código nuevo falló |
| Red / DNS | no conecta | el nombre no resuelve |
| Proveedor caído | todo falla a la vez | no es tu culpa |
| Rate limit | 429 | pediste demasiado |
| Ataque (DDoS) | lentitud global | tráfico malicioso |

«Se cayó» sin más no es diagnóstico: cada fila se comprueba distinto.

## 4 · Qué puedes hacer tú (cliente)

1. Comprobar si es tu red (otra web, otra conexión).
2. Mirar su página de estado o su repo (issues de caída).
3. Reintentar con calma (no en bucle).
4. Si usas API: respetar el límite, guardar la respuesta.
5. Reportar con: hora, código, mensaje literal, y qué hacías.

## 5 · Las trampas

- **Culpar a la app de lo que es la red del servidor.**
- **Reintentar 100 veces**: empeora la caída.
- **Suponer que una caída es permanente**: casi siempre vuelve.
- **Confundir «mi cuenta» con «el servidor»**: un error 403 no es caída.
- **No guardar tus datos**: si todo vive en el servidor, una caída te deja fuera.

## 6 · En esta casa (medido)

- el espejo guarda el código HTTP de cada repo: un 404 se marca `parcial` y conserva el último estado bueno (el servidor falló, no nuestros datos).
- la descarga de la-bandita se truncó (un servidor cortando a medio camino) y se detectó comparando tamaños: no se dio por buena.
- el contenedor local es también un «servidor» de mentira: si el daemon de Gradle no arranca, es un servidor caído por memoria.

## 7 · Ejercicio de hoy

La próxima vez que algo «no cargue»:
1. Código o mensaje literal: ______
2. ¿Tu red u otra? ______
3. ¿Falla una cosa o todas? ______

Con esas tres líneas ya puedes distinguir red, servidor y app.

---

# La Bandita 54 · Qué es trabajar en segundo plano (y por qué a veces no termina)

*«Se actualiza en segundo plano», «la descarga sigue aunque cierres»… ¿qué es exactamente y por qué a veces muere sin avisar?*

---

## 1 · La idea, con Feynman

Segundo plano es la cocina mientras tú ves la película: trabaja aunque no mires. Primer plano es lo que ves y tocas.
Android deja cocinar un rato, pero si te quedas sin mesa (memoria) o sin fogón (proceso), la comida se enfría.

---

## 2 · Cómo funciona en Android

- **Primer plano**: la app visible.
- **Segundo plano**: la app no se ve; el sistema puede matarla cuando necesita memoria.
- **Servicio en primer plano**: con notificación visible, más difícil de matar (descargas).
- **WorkManager / JobScheduler**: trabajo diferido que el sistema reanuda cuando puede.
- **Workflow en servidor (GitHub Actions)**: sale de tu teléfono: sigue sin ti.

## 3 · Por qué «no terminó»

| Causa | Cómo se reconoce |
|---|---|
| El sistema mató la app por memoria | log 137, o simplemente desaparece |
| El usuario cerró la app | no hay proceso |
| Batería / ahorro agresivo | el fabricante lo limita |
| Red caída | timeout |
| Bug de la app | crash en el log |
| Se reinició el teléfono | todo termina |

## 4 · Qué se puede hacer

- Para descargas: servicio en primer plano (con notificación).
- Para trabajos programados: WorkManager con restricciones (red, batería).
- Para continuidad real entre sesiones: en el servidor (workflow), no en el teléfono.
- Para procesos largos de compilación: `setsid`/desacoplado en un entorno de escritorio; en el móvil, aceptar que el sistema manda.

## 5 · Las trampas

- **Prometer «seguirá aunque cierres»**: a veces sí, a veces no; se dice la verdad.
- **Trabajos sin reanudación**: si muere a mitad, empieza de cero.
- **No guardar estado**: lo que no está en disco se pierde.
- **Confundir «notificación» con «proceso vivo»**: la notificación puede seguir y el proceso no.

## 6 · En esta casa (medido)

- El entorno terminó procesos largos varias veces sin EXIT: se adoptó relanzar (idempotente) y comprobar proceso + log + EXIT antes de afirmar que algo «sigue corriendo».
- La toolchain apt sobrevivió al usar `setsid` desacoplado y terminó con EXIT=0.
- El espejo guarda estado en disco para que una pasada muerta no pierda lo leído.

## 7 · Ejercicio de hoy

Piensa en una tarea larga de tu teléfono (una descarga, una actualización):
1. ¿Tenía notificación? ______
2. ¿Terminó si cerrabas la app? ______
3. ¿Cómo sabes que terminó? ______

La 3 es la importante: si la respuesta es «porque ya no está», no lo sabes: necesitas un estado (hecho/falló).

---

# La Bandita 55 · Qué es la memoria RAM y por qué se cierra una app

*«Se cierra sola» tiene casi siempre la misma explicación: memoria. Esta parte la cuenta en claro, con números reales.*

---

## 1 · La idea, con Feynman

La RAM es la mesa de trabajo: cuanto más grande, más cosas abiertas a la vez. El almacenamiento es la despensa: cabe todo, pero es lento de servir.
Cuando la mesa se llena, el camarero (Android) retira los platos que nadie está comiendo (apps en segundo plano). Si un plato no cabe ni en la mesa vacía, se cae: eso es el OOM (Out of Memory).

---

## 2 · Los números que importan

- **RAM total del teléfono**: 2, 4, 8, 12 GB según modelo.
- **Heap por app**: un límite que el sistema da a cada app (a veces 256–512 MB).
- **Umbral de OOM**: cuando el heap se llena y el GC no recupera, el proceso muere.
- **Código 137**: el proceso fue matado (kill -9), típicamente por el OOM killer del sistema.

Ejemplo real de este taller: 3,8 GB de RAM totales, ~750 MB libres, y un build que pedía 4 GB de heap → muere siempre. Reducido a 768 MB: sigue sin arrancar el daemon. No era el código: era la mesa.

## 3 · Por qué una app se cierra

1. Muchas apps abiertas → el sistema mata la más pesada.
2. Una operación pico (restaurar un respaldo enorme, decodificar una imagen gigante).
3. Fuga: la app retiene cosas y crece hasta el techo.
4. Un build o un juego exige más que la mesa.

## 4 · Qué puedes hacer tú

- Cerrar lo que no usas antes de una tarea pesada.
- Usar versiones que manejen respaldos en streaming (si existen).
- Dividir respaldos grandes en partes si la app lo permite.
- Reportar: versión, tamaño del archivo, teléfono, error literal.

## 5 · Qué puede hacer el desarrollador

- Streamear en vez de cargar todo (decodeFromStream).
- Reutilizar buffers (inBitmap, pool).
- Reciclar bitmaps cuando ya no se ven.
- Medir el pico con meminfo y perfiles, no con la sensación.
- Fijar pruebas que midan el pico constante respecto al tamaño.

## 6 · Las trampas

- **«El teléfono tiene 8 GB, ¿por qué se cierra?»**: el heap por app es un límite aparte; y la RAM se comparte con el sistema.
- **«Más heap lo arregla»**: largeHeap es un parche; en gama baja el techo lo pone el dispositivo.
- **Confundir almacenamiento con memoria**: 200 GB de disco no son RAM.
- **Limpiar RAM a mano con apps milagro**: el sistema ya sabe gestionarla; esas apps gastan más de lo que ahorran.

## 7 · En esta casa (medido)

- El OOM al restaurar respaldos (documentado): cargar todo en memoria antes de escribir mató la app en un heap de 512 MB.
- El build de ShinKu: 4 veces OOM killer en `dmesg`, con 1.982 MB de RAM y 0 swap; con 4 GB de swap pasó a «GC overhead limit» (mejor, no suficiente).
- Los procesos de segundo plano: se terminaban sin EXIT al pausar la sesión.

## 8 · Ejercicio de hoy

En tu teléfono: Ajustes → Acerca de → memoria. Apunta:
1. RAM total: ______
2. RAM libre ahora: ______
3. La app más pesada: ______

Con la 1 y la 2 ya entiendes por qué «se cierra sola» cuando abres la app número veinte.

---

# La Bandita 56 · Cómo leer un log sin ser programador

*Un log es el diario de la app: lo que hizo, lo que falló y por qué. No hace falta programar para leer lo importante.*

---

## 1 · La idea, con Feynman

Un log es como la caja negra de un avión: no explica el accidente, pero dice lo que pasó justo antes.
Tú buscas: la hora, el último error antes del fallo y la palabra clave (exception, error, failed).

---

## 2 · Dónde están los logs

- En la app: Ajustes → Diagnóstico / Acerca de → enviar logs.
- En Android: `adb logcat`.
- En el taller: ficheros `*.log` (los de la toolchain, de Gradle…).

## 3 · Lo que se lee (y lo que no)

Primero el **primer** error, no el último: los demás suelen ser consecuencias.

Palabras que importan:
- `Exception` / `Error` / `FATAL`: algo se rompió.
- `Caused by`: la causa real, debajo.
- `OutOfMemoryError`: memoria (parte 55).
- `timeout` / `refused`: red.
- `404` / `403` / `500`: HTTP (parte 51).
- `W/`: aviso, no siempre grave.
- `I/`: información.

## 4 · Un log leído, de verdad

```
E/AndroidRuntime: FATAL EXCEPTION: main
  Process: app.anizen, PID: 12345
  java.lang.OutOfMemoryError: Failed to allocate ...
    at ProtobufDecoder.populateCache(...)
Caused by: ... tamaño del archivo ...
```

Lectura:
1. `FATAL` → la app murió.
2. `OutOfMemoryError` → por memoria.
3. `populateCache` → dónde.
4. La línea `Caused by`/el tamaño → con qué (un respaldo grande).
Conclusión sin ser programador: «se cerró por memoria al cargar un respaldo grande, en la función que lo mete en caché».

## 5 · Las trampas

- **Copiar 2.000 líneas al issue**: se pega el trozo relevante, con la primera y la última línea del error.
- **Ocultar el log**: sin él, el mantenedor adivina.
- **Pegar datos personales en el log**: se limpian (rutas, correos, tokens).
- **Creer el último error**: casi siempre es la consecuencia del primero.

## 6 · En esta casa (medido)

- El «sin EXIT» de la toolchain: el log sin cambios desde las 15:24 fue la evidencia de que el proceso había muerto.
- El build de Gradle: «Not enough memory to run compilation» en `:app:compileDevDebugKotlin` fue el muro medido.
- El 137 del proceso java: el OOM killer lo mató (dmesg lo confirma 4 veces).

## 7 · Ejercicio de hoy

Abre el log más reciente de cualquier app del taller y busca:
1. La palabra `error` más antigua: ______
2. `Caused by` debajo: ______
3. Qué conclusión sacas en una frase: ______

Con esas tres líneas ya haces lo que hace un programador experto: no adivinar, leer.

---

# La Bandita 57 · Qué es un hash y para qué sirve

*Lo has visto ya: `63d0d02d…`, `sha256`. Esta parte explica qué es, qué garantiza y qué no.*

---

## 1 · La idea, con Feynman

Un hash es la huella digital de un archivo: un código corto que cambia si cambia un solo byte.
Como la huella de una persona: identifica, pero no dice si la persona es buena. Solo si es la misma.

---

## 2 · Tres propiedades que lo hacen útil

1. **Misma entrada → misma huella** (siempre).
2. **Un cambio mínimo → huella totalmente distinta** (no «parecida»).
3. **No se puede volver atrás**: de la huella no se reconstruye el archivo (a propósito).

---

## 3 · Para qué se usa

- **Verificar descargas**: comparas la huella publicada con la tuya (`sha256sum app.apk`).
- **Detectar duplicados**: dos archivos iguales tienen la misma huella (los 10 muestras del taller se agrupan así).
- **Sellos de integridad**: si alguien cambia un archivo sellado, la huella no cuadra.
- **Encadenar lotes**: el sello de hoy lleva dentro la huella de ayer (así un cambio en el pasado se detecta).
- **Contraseñas**: se guarda la huella, no la contraseña (aunque para eso se usa otra variante lenta, por seguridad).

## 4 · Lo que el hash NO garantiza

- No dice si el archivo es seguro, bueno o legal.
- No firma: cualquiera puede calcular la huella de cualquier cosa.
- No impide cambiar el archivo: solo lo revela si comparas con la huella buena.

Por eso el hash va con la **firma** (la llave, parte 58): la firma dice *quién*; el hash dice *qué*.

## 5 · Las trampas

- **Confiar en la huella que viene con la descarga** (si el archivo fue cambiado, la huella también). La huella buena viene de una fuente independiente.
- **Usar MD5 por costumbre**: para integridad seria, SHA-256.
- **Comparar huellas «a ojo»**: se comparan completas o con herramienta (`sha256sum -c`).
- **Confundir huella de archivo con identificador de commit**: en git, el hash identifica contenido, no persona.

## 6 · En esta casa (medido)

- El sello de la-bandita: 14.538 archivos con su huella encadenada al lote anterior (`atestar.py`).
- El respaldo del ZIP se verificó por SHA-256 antes de usarlo: 14.537 OK, 0 alterados.
- Las muestras de 46 KB con el mismo párrafo repetido: se detectaron por medición, no por hash (el hash dice «igual», la medición dice «cuánto útil»).

## 7 · Ejercicio de hoy

En el terminal:
1. `echo hola > a.txt; sha256sum a.txt` → ______
2. `echo hola! > a.txt; sha256sum a.txt` → ______
3. ¿Se parecen las dos huellas? ______

Esa es la propiedad 2, vista con tus ojos: un carácter más, huella completamente distinta.

---

# La Bandita 58 · Llaves públicas y privadas (la criptografía, en claro)

*La firma de un APK, el candado del navegador, tu 2FA… todos usan el mismo truco: dos llaves. Esta parte lo explica con una analogía que no se olvida.*

---

## 1 · La idea, con Feynman

Imagina un buzón con dos llaves:
- la **pública**: la puedes dar a todo el mundo, sirve para **meter** cartas (cerrar el buzón);
- la **privada**: solo la tienes tú, sirve para **sacar** las cartas (abrir el buzón).

Cualquiera puede escribirte, solo tú leer. Eso es **cifrar**.

Y al revés para **firmar**: si cierras un sobre con TU llave privada, cualquiera con la pública comprueba que solo tú pudiste cerrarlo.

---

## 2 · Las dos funciones

| Quieres | Usa | Resultado |
|---|---|---|
| Que solo yo lea | pública del receptor para cerrar | solo su privada abre |
| Que todos sepan que fui yo | privada del autor para firmar | su pública verifica |

---

## 3 · Dónde lo usas sin saberlo

- **El candado del navegador (HTTPS)**: el sitio presenta un certificado firmado; tu navegador comprueba con la clave pública de la autoridad.
- **La firma del APK**: dice quién hizo la app (se comprueba con `apksigner`).
- **GitHub con SSH**: tu llave privada en el equipo, la pública registrada en tu cuenta.
- **2FA/TOTP**: un secreto compartido genera códigos (otro truco, pero primo hermano).
- **Firmas de releases** (Sigstore): verificar que un binario lo publicó quien dice.

## 4 · Las trampas (las que de verdad importan)

- **La privada NUNCA se comparte**: ni se pega, ni se sube a un repo, ni se manda por chat. La pública sí.
- **Perder la privada = perder la identidad**: se guarda con respaldo seguro.
- **El candado del navegador no dice «buen sitio»**: dice «este sitio es quien dice ser». Un estafador también puede tener candado.
- **Confundir cifrar con hashear**: el hash es una huella, no un buzón.
- **«Cifrado de extremo a extremo» sin más**: pregunta qué llaves y quién las tiene.

## 5 · En esta casa (medido)

- las llaves de las forjas viven en ficheros `600`/carpetas `700` y nunca se imprimen.
- La firma del APK de la app se verifica antes de publicar: cambiar de firma rompe las actualizaciones de quien ya la tiene.
- El sello de la-bandita se firma con Sigstore desde su CI, y se verifica sin llave (`atestacion_verificar.py`).

## 6 · Ejercicio de hoy

1. Encuentra un sitio HTTPS y pulsa el candado: quién emitió su certificado: ______
2. ¿Ese sitio tiene candado y es de confianza? (el candado no basta): ______
3. ¿Tu 2FA usa app o SMS? ______

El punto 2 es el que salva: el candado dice identidad, no bondad.

---

# La Bandita 59 · Procesos e hilos: por qué una app «se congela»

*«Se congela» y «se cierra» no son lo mismo, y la diferencia está en procesos e hilos. Esta parte lo explica en simple.*

---

## 1 · La idea, con Feynman

Un **proceso** es una fábrica: tiene su espacio y su memoria (la app entera). Un **hilo** es un trabajador dentro de la fábrica: hace una tarea.
- Si la fábrica se queda sin luz → **se cierra** la app (el proceso muere).
- Si un trabajador se queda atascado en una tarea larga → **se congela** la pantalla (el hilo principal está ocupado).

---

## 2 · El hilo principal (main/ui)

Es el trabajador que atiende la puerta (tus toques, la pantalla, el dibujo). Si le mandas una tarea larga (descargar, comprimir, leer un respaldo enorme), la puerta deja de atender: la pantalla se congela.
Regla de oro: el trabajo pesado va a otros hilos (IO, background).

## 3. Síntomas y su significado

| Síntoma | Probable causa |
|---|---|
| Se congela unos segundos y vuelve | trabajo pesado en el hilo principal |
| Se congela para siempre | bloqueo (lock) o bucle |
| Se cierra | proceso muerto (memoria, crash) |
| Va lento pero responde | muchos hilos compitiendo o CPU al límite |
| «ANR» (Application Not Responding) | el hilo principal no responde en ~5 s |

## 4 · Qué significa para ti

- Una app que congela al actualizar cientos de extensiones → trabajo en main (issue real de la casa: AniZen #122).
- Una app que se cierra al restaurar un respaldo → memoria (parte 55).
- Una app lenta con la biblioteca enorme → consultas/índice (parte 52).

Son tres problemas distintos con tres arreglos distintos.

## 5 · Qué puede hacer el desarrollador

- Mover trabajo a Dispatchers.IO / Default.
- Cancelar el trabajo que ya no se necesita (al salir de la pantalla).
- Evitar locks híbridos en el hilo principal.
- Medir con perfiladores (macrobenchmark, traces).

## 6 · En esta casa (medido)

- El daemon de Gradle: un proceso Java que intenta nacer dentro de otro proceso y no completa. No es un hilo colgado: es un proceso que no arranca en este sandbox.
- Flutter «colgado»: era el candado de su caché retenido por intentos previos (contención), no un bucle infinito. Se diagnosticó comparando procesos vivos + tiempo de CPU.
- El sincronizador: se le puso un candado de directorio para que dos ejecuciones no se pisen (dos procesos a la vez = carrera).

## 7 · Ejercicio de hoy

Cuando una app te vaya mal, clasifícala:
1. ¿Congela o se cierra? ______
2. ¿Cuándo (al abrir, al descargar, al actualizar)? ______
3. ¿Lo hace siempre o a veces? ______

Con esas tres respuestas ya distingues memoria, hilo y red.

---

# La Bandita 60 · Almacenamiento y permisos de archivos

*Casi todos los «misterios» de apps que no ven sus descargas o no pueden escribir se resuelven entendiendo dos cosas: dónde está el archivo y quién puede tocarlo.*

---

## 1 · La idea, con Feynman

El almacenamiento es un edificio con habitaciones:
- tu habitación (datos de la app),
- la habitación compartida (DCIM, Downloads, tu carpeta),
- habitaciones del sistema (no se tocan).

Los permisos son las llaves de cada puerta: leer (r), escribir (w), abrir (x), y para quién (dueño, grupo, otros).

---

## 2 · Los números que ves: 600, 700, 644, 755

Son tres dígitos: dueño / grupo / otros.

| Número | Significa |
|---|---|
| 600 | dueño: leer y escribir. Otros: nada. (credenciales) |
| 700 | dueño: todo. Otros: nada. (carpeta privada) |
| 644 | dueño: leer y escribir; otros: solo leer. (documento público) |
| 755 | dueño: todo; otros: leer y abrir. (programa) |

Verlos: `ls -la archivo` → `-rw-------` = 600.

## 3 · Dónde vive cada cosa

- `$HOME` (tu carpeta): lo tuyo, persiste.
- `$TMPDIR`: lo temporal (en Android no hay `/tmp`).
- `/sdcard` o `~/storage`: lo compartido (fotos, descargas).
- Datos de la app: privado, invisible sin root.
- El sistema: no se toca.

## 4 · El problema clásico de Android moderno

Desde Android 10+, una app no puede escribir en cualquier sitio: usa "scoped storage" (su carpeta o las carpetas de medios con permiso). Por eso:
- descarga en su carpeta privada → no la ves en el gestor de archivos;
- o pide permiso para tus carpetas → la ves.

Cuando una app «no ve» sus descargas, primero: ¿dónde las guarda?

## 5 · Las trampas

- Dar 777 «para que funcione» → cualquiera puede escribir: inseguro.
- Guardar tokens en un fichero 644 → los puede leer cualquier app.
- Confundir «borrar caché» con «borrar datos» → la segunda borra la biblioteca.
- Mover archivos con la app abierta → la base puede quedar a medias.
- Rutas hardcodeadas (`/home/user`, `/tmp`) → no existen en Android.

## 6 · En esta casa (medido)

- Las llaves viven con permisos 600 y carpetas 700, y nunca se imprimen.
- Un script fallaba porque usaba `/tmp` (no existe en Android): se cambió a `TMPDIR`.
- El guardado del workspace omitía rutas en silencio al pasarse del tope: un problema de almacenamiento con consecuencia de pérdida.

## 7 · Ejercicio de hoy

En el terminal:
1. `ls -la ~/.bashrc` → permisos: ______
2. `ls -la ~/.config` → permisos: ______
3. Crea un fichero y protégelo: `touch secreto.txt; chmod 600 secreto.txt; ls -la secreto.txt` → ______

Con el 3° has hecho con tus manos lo que hace una buena app con sus tokens.

---

# La Bandita 61 · La red en cuatro palabras: IP, DNS, puerto, protocolo

*Cuando una app «no conecta» hay cuatro sospechosos. Conocerlos convierte el «no funciona» en un diagnóstico.*

---

## 1 · La idea, con Feynman

Conectar es como mandar una carta:
- **IP** = la dirección de la casa.
- **DNS** = la guía telefónica que traduce «anizen.app» a una dirección.
- **Puerto** = el número de la puerta (443 suele ser HTTPS).
- **Protocolo** = el idioma de la carta (HTTP, WebSocket…).

Si falla algo, falla una de las cuatro.

---

## 2 · La tabla de diagnóstico

| Qué ves | Sospechoso | Cómo comprobar |
|---|---|---|
| «No hay conexión» | tu red / datos | abre otra web |
| «No se pudo resolver» | DNS | `ping 1.1.1.1` (si va, es DNS) |
| «Timeout» | servidor lento o bloqueado | otra red; su página de estado |
| «Connection refused» | puerto cerrado | el servicio no escucha ahí |
| 403/401 | credenciales | tu token/cuenta |
| 429 | demasiadas peticiones | espera |
| 500/502 | el servidor | no es tu culpa |
| Certificado inválido | HTTPS roto | fecha, MITM, VPN |

## 3 · Cómo se comprueba desde el terminal

```bash
curl -sI https://api.github.com | head -3     # código HTTP
getent hosts example.com                      # DNS
nc -z example.com 443 && echo "puerto abierto" # puerto (si nc existe)
```

Cada comando responde a uno de los cuatro.

## 4 · Las trampas

- **Culpar a la app de tu red.**
- **VPN que rompe HTTPS** (certificados).
- **DNS lento**: la app «tarda» pero funciona.
- **Bloqueo por país** (451: razones legales).
- **Un solo sitio caído no significa internet caído.**

## 5 · En esta casa (medido)

- El espejo de repos: 13 cabezas en ~20 s por la API; un repo con 404 se declara `parcial`.
- Un enlace de autor dio 404 (cuenta borrada) y otro 451 (legal): se distinguen, no se dice «todos muertos».
- El candado del sincronizador: dos procesos a la vez no; es contención local, no red.

## 6 · Ejercicio de hoy

Cuando algo no conecte:
1. ¿Otra web funciona? ______
2. Código HTTP exacto: ______
3. ¿Con VPN/sin VPN? ______

Con las tres, ya sabes si culpar a la red, al servidor o a la app.

---

# La Bandita 62 · Compresión: por qué un APK pesa menos

*«El ZIP comprime»: has leído eso en la casa. Esta parte lo explica y aclara una confusión habitual: comprimir no es rellenar.*

---

## 1 · La idea, con Feynman

Comprimir es como doblar la ropa para la maleta: cabe más en el mismo espacio.
- **Sin comprimir**: cada archivo ocupa su tamaño.
- **Con compresión**: se buscan repeticiones y se guardan como «igual que hace 200 bytes».

Al abrir (descomprimir) vuelve a ser la misma ropa, sin perder nada.

## 2 · Qué se comprime y qué no

- Texto, JSON, código: se comprime muy bien (hay patrones).
- Imágenes JPG/WebP, audio MP4/AAC: ya están comprimidos: poco margen.
- APK: es un ZIP: el APK entero ya es una caja comprimida.

## 3 · Los formatos que verás

| Formato | Uso |
|---|---|
| ZIP | general, el de un APK |
| GZ | un archivo comprimido (censos `.json.gz`) |
| XZ / ZSTD | mejor ratio / más rápido |
| APK | ZIP con firma y estructura Android |
| `.tachibk` | protobuf (a veces comprimido dentro) |

## 4 · La confusión que importa: comprimir ≠ rellenar

- **Comprimir** reduce tamaño sin perder información.
- **Rellenar** añade texto repetido para que «pese más».

Un archivo de 14 MB de datos reales puede ocupar 3 MB de APK comprimido (es lo correcto). Si alguien quiere un APK «de más MB», lo honesto es entregar la variante sin comprimir, no meter basura.

## 5 · Las trampas

- **Confundir bytes con contenido útil**: un archivo puede pesar 46 KB y tener 27 KB útiles (texto repetido).
- **Comprimir un JPG** para «que pese menos»: apenas cambia.
- **Editar dentro de un ZIP sin descomprimir**: se corrompe.
- **Confiar en el tamaño como prueba de calidad.**
- **Medir el «peso» como sinónimo de valor**: 46 KB pueden ser 27 KB útiles; se mide lo útil, no el tamaño.

## 6 · En esta casa (medido)

- El censo de Appteka va en `.json.gz`: se descomprime para leerlo.
- La variante cruda del APK (sin comprimir) existe para quien quiera el tamaño real.
- Las muestras de 46.300 bytes con 27.400 caracteres útiles: se midió el relleno, no se estimó.

## 7 · Ejercicio de hoy

```bash
echo "hola hola hola hola hola" > r.txt
gzip -k r.txt && ls -la r.txt r.txt.gz
```

1. Tamaño original: ______
2. Tamaño comprimido: ______
3. ¿Cuántos «hola» caben? ______

Has comprimido tú, y has visto por qué: la repetición.
Con eso ya sabes leer un `.gz` sin miedo: es el mismo texto, doblado.

---

# La Bandita 72 · Permisos de Android 13+: qué cambió y qué te piden

*En Android 13 (y 14, 15, 16…) los permisos cambiaron: ya no se da «almacenamiento» entero, sino acceso a fotos, audio o archivos concretos. Entenderlo evita el «no me deja descargar».*

---

## 1 · La idea, con Feynman

Antes, el permiso de almacenamiento era la llave de toda la casa: entrabas a todas las habitaciones. Ahora Android te da la llave de una habitación: fotos, música o documentos, solo eso.
La app que quiere guardar tu manga descargado necesita la llave correcta; si pide la de fotos, no puede.

---

## 2 · Lo que se pide hoy (Android 13+)

| Permiso | Para qué | Ejemplo |
|---|---|---|
| `READ_MEDIA_IMAGES` | leer fotos | galería de portadas |
| `READ_MEDIA_VIDEO` | leer videos | reproductor |
| `READ_MEDIA_AUDIO` | leer música | reproductor |
| `POST_NOTIFICATIONS` | notificaciones | aviso de capítulo nuevo |
| `READ/WRITE_EXTERNAL_STORAGE` | viejo (Android ≤12) | descargas antiguas |
| `MANAGE_EXTERNAL_STORAGE` | todos los archivos (peligroso) | gestores de archivos reales |
| `REQUEST_INSTALL_PACKAGES` | instalar APK | actualizador propio |

**Regla de oro:** la app pide solo lo que necesita; si pide de más, se le niega.

## 3 · El caso de las descargas

Una app puede escribir en:
1. su carpeta privada → sin permiso, pero no la ves en el gestor;
2. `Downloads` con MediaStore → con permiso, la ves;
3. cualquier carpeta con MANAGE_EXTERNAL_STORAGE → permisos amplios (se justifica).

Por eso «descargué pero no la encuentro» casi siempre es el caso 1: la app guardó en su carpeta privada.

## 4 · Las trampas

- Dar todos los permisos «para que funcione».
- Conceder MANAGE_EXTERNAL_STORAGE a una app de lectura (no se justifica).
- Notificaciones negadas y luego «no me avisa» (es por eso).
- Conceder «solo esta vez» y luego cerrar la app: se pierde el acceso.
- Confundir «denegado» con «no existe».

## 5 · Cómo se revisa (30 segundos)

Ajustes → Apps → [app] → Permisos:
- ¿cuáles tiene? ______
- ¿cuáles no necesita? ______
- quítalos y prueba: si funciona, no eran necesarios.

O desde terminal:
`aapt dump permissions app.apk`

## 6 · En esta casa (medido)

- AniZen: 18 permisos en el manifest (medido hoy): se revisan uno a uno, no se condena por el número.
- AntiGem: usó termux-api para compartir archivos con el sistema, en vez de pedir todo el almacenamiento.
- El script del taller fallaba al escribir en `/tmp` (no existe en Android); se cambió a `TMPDIR`.

## 7 · Ejercicio de hoy

Con tu app de manga:
1. Permisos que tiene: ______
2. Permiso que le quitarías: ______
3. ¿Sigue descargando sin él? sí / no

---

# La Bandita 73 · SAF: por qué una app te pide «elegir una carpeta»

*Cuando instalas o restauras algo y la app te abre el selector de carpetas de Android, está usando SAF (Storage Access Framework): el modo moderno y seguro de acceder a archivos sin pedir acceso total.*

---

## 1 · La idea, con Feynman

SAF es como un conserje: la app no entra a tu casa; el conserje va, toma lo que le señalas y se lo entrega.
Tú eliges qué carpeta compartir (una sola vez) y la app solo ve esa.

---

## 2 · Cuándo lo verás

- Al restaurar un respaldo («Selecciona el archivo .bk.zip»).
- Al crear un respaldo («Elige dónde guardar»).
- Al instalar una extensión desde un archivo.
- Al descargar contenido a una carpeta tuya.

## 3 · Por qué existe

Antes, las apps pedían acceso a todo el almacenamiento (riesgo enorme). SAF cambia eso:
- la app pide un documento o una carpeta concreta;
- tú la concedes;
- la app pierde acceso al cerrar la sesión (según el permiso).

## 4 · Lo que suele ir mal (y cómo se arregla)

| Problema | Causa | Arreglo |
|---|---|---|
| «No puedo escribir aquí» | la carpeta elegida no concede escritura | elige otra, o «permitir modificar» al conceder |
| «El archivo no se lee» | formato o archivo corrupto | prueba con otro archivo / verifica tamaño |
| «Se perdió el acceso» | reinicio de la app | vuelve a elegir la carpeta |
| «Descarga invisible» | guardó en carpeta privada | elige la carpeta con el selector |
| «No veo mi carpeta» | está en la raíz protegida | usa Download o Documents |

## 5 · Las trampas

- Dar acceso a la carpeta raíz del almacenamiento (expone todo): mejor una subcarpeta.
- Pensar que elegir la carpeta da permiso permanente (a veces solo «esta vez»).
- Restaurar un respaldo desde una carpeta que luego se mueve.
- Confundir el selector de Android con el gestor de archivos de la app.

## 6 · En esta casa (medido)

- Kototoro y AniZen usan SAF para descargas y respaldos: por eso ves el selector del sistema.
- En el taller, los scripts usan `$HOME` y `$TMPDIR` directamente porque son del propio entorno; las apps, en cambio, no pueden pedir eso: necesitan SAF.

## 7 · Ejercicio de hoy

Cuando la próxima app te abra el selector:
1. ¿Qué te pide: archivo o carpeta? ______
2. ¿Qué elegiste? ______
3. ¿Funcionó a la primera? ______

---

# La Bandita 74 · Leer un JSON sin ser programador

*Casi todos los datos que ves en una app (tu lista, una extensión, un respaldo) viajan en JSON: texto con llaves. Leerlo es más fácil de lo que parece, y sirve para comprobar cualquier dato.*

---

## 1 · La idea, con Feynman

JSON es una manera de escribir una lista ordenada, como una libreta con apartados:
- `{ }` = una caja (objeto) con etiquetas.
- `[ ]` = una lista de cosas.
- `"clave": valor` = una etiqueta y lo que lleva.
- `,` separa; `:` asigna.

Ejemplo:
```json
{
  "nombre": "ShinKu",
  "version": "2.8.15",
  "modulos": ["app", "core-metadata", "core:common", "data", "domain", "i18n", "i18n-sy", "macrobenchmark", "presentation-core", "presentation-widget", "source-api", "source-local"],
  "descargas": 5
}
```
Se lee como una ficha: ShinKu v2.8.15 (release del 29-dic-2026), 12 módulos en su `settings.gradle.kts` y cinco assets en la release. Fuentes: https://github.com/Harrys-HQ/ShinKu/blob/v2.8.15/settings.gradle.kts y https://github.com/Harrys-HQ/ShinKu/releases/latest.

---

## 2 · Las cuatro formas que hay dentro

1. Texto (entre comillas): `"app"`.
2. Número (sin comillas): `5`.
3. Verdadero/falso: `true` / `false`.
4. Nulo (vacío): `null`.
Y las anidadas: listas `[]` y objetos `{}` dentro.

## 3 · Para qué lo usas sin saberlo

- Ver el estado de un espejo (`estado.json`).
- Leer la respuesta de una API (`gh api`).
- Comprobar un respaldo (a veces es JSON dentro de un zip).
- Entender el índice de extensiones (`index.min.json`).

## 4 · Cómo mirar un JSON enorme

- Con `jq` en el terminal:
```bash
jq '.repos | length' estado.json        # cuántos repos
jq '.repos[0]' estado.json              # el primero
jq '.repos[] | select(.fallos) | .repo' estado.json   # los que fallaron
```
- O con un editor de texto: buscar `"clave"` y seguir las comillas.

`jq` es el cuchillo suizo del JSON: filtra, cuenta, transforma. Sin él, se lee a ojo.

## 5 · Las trampas

- **Comillas tipográficas** («» o “”) en vez de rectas: no es JSON válido.
- **Coma final** antes del cierre: error clásico.
- **Confiar en el orden**: las claves no tienen orden obligatorio.
- **Confundir `null` con ausente**: null es «existe y está vacío»; ausente es «no está».
- **Leer 1.000 líneas a ojo**: usa `jq`.

## 6 · En esta casa (medido)

- `estado.json` del espejo: un objeto con la lista de repos, cada uno con su cabeza, issues, releases y fecha de lectura.
- El informe de enlaces: `{"fichas": 70, "repos": {...}, "urls": {...}}`, 70 repos todos `vivo`.
- El error de un lector propio: se leía `release-group` cuando la clave es `release-groups`; con `jq` se habría visto en un segundo.

## 7 · Ejercicio de hoy

```bash
echo '{"app":"marea","version":1,"modulos":["a","b"],"vivo":true}' > "$TMPDIR/p.json"
jq '.app, .modulos | length' "$TMPDIR/p.json"
```
1. ¿Qué imprime? ______
2. Y `jq '.vivo'`? ______

---

## 8 · JSON frente a los otros formatos que verás

| Formato | Aspecto | Se usa para |
|---|---|---|
| JSON | `{"clave": valor}` | APIs, estado, índices, respaldos |
| YAML | `clave: valor` con sangría | configuración, workflows de GitHub |
| CSV | `a,b,c` por líneas | tablas, catálogos |
| TSV | `a\tb\tc` | datos con texto que lleva comas |
| XML | `<etiqueta>valor</etiqueta>` | Android (manifest, recursos) |
| TOML | `clave = valor` | configuración (gradle versions a veces) |
| Protobuf | binario | respaldos de la familia Tachiyomi |

Sabes leer JSON → sabes leer casi todo: los demás son variantes con el mismo espíritu (clave y valor, o fila y columna).

Dos consejos que valen en todos:
1. Los espacios y saltos de línea en JSON no importan (menos dentro de las comillas).
2. Si un fichero se ve binario (`�`), no es texto: usa la herramienta de su formato (`protoc --decode`, `unzip`, `jq` si es JSON comprimido con gzip).

Y el rescate universal: cuando algo no parsea, la primera línea del error suele decir la línea y la columna exacta del fallo. Ve allí antes de buscar en todo el fichero.

Un último truco honesto: si un dato te importa, guárdalo con su fecha al lado. Un JSON sin fecha es una foto sin pie: en un mes no sabrás si sigue siendo cierto. En esta casa cada informe lleva su `fecha` y cada espejo su `leidoEn`, justo por eso.

## 9 · Resumen en una línea

JSON se lee como una libreta: cajas `{}` con etiquetas, listas `[]`, comas que separan, comillas para el texto y números sin comillas. Con `jq` se consulta, con la fecha al lado se conserva, y con la primera línea del error se depura. Con eso puedes comprobar cualquier dato de cualquier app sin ser programador: abrir, contar, filtrar y decidir.

Y si un día el dato no cuadra, no lo maquilles: anota la diferencia, busca la causa y publica las dos cifras. Eso es lo que separa un dato de un adorno, y lo que hace que se pueda confiar en la siguiente cifra que escribas.

---

## ❓ Preguntas frecuentes

**1 · ¿Necesito saber matemáticas para esto?**
No: se explican los costes con palabras (lineal, binario, cuadrático) y ejemplos. La intuición basta para empezar.

**2 · ¿Qué es lo primero que debo entender?**
El hash y la memoria RAM: explican las descargas, las firmas y por qué «se cierra sola» una app.

**3 · ¿Por qué distinguir «sin medir» de «muerto»?**
Porque un 403 o un timeout no dicen que algo no exista: dicen que no se pudo mirar. Confundirlos es una media verdad.

**4 · ¿Un servidor caído es culpa de la app?**
No siempre: puede ser red, rate limit, proveedor o nuestra propia máquina. Se mide cuál antes de culpar.

**5 · ¿Qué hago si un proceso largo «no termina»?**
Comprobar proceso + log + línea EXIT. Si murió, relanzar (idempotente) y anotar la hora del último cambio.

**6 · ¿Cómo leo un log sin ser programador?**
El primer error, no el último; la línea `Caused by`; y una frase de conclusión. Con eso ya ayuda.

**7 · ¿El candado del navegador me protege?**
Dice que el sitio es quien dice ser, no que sea de fiar: la identidad no es la bondad.

**8 · ¿Qué significa el 137?**
Que el sistema mató el proceso (normalmente por memoria). Es un dato, no una maldición.

**9 · ¿Qué significa «en rango»?**
Que la publicación mide entre 40.000 y 62.000 caracteres con `wc -m`, contados no estimados: por debajo se amplía, por encima se recorta.

**10 · ¿Por qué las notas llevan fecha?**
Porque sin fecha una nota no existe: en un mes nadie sabe si sigue siendo cierta. La fecha es lo que la hace verificable.

## 🔗 Enlaces

- https://github.com/Harrys-HQ/ShinKu/blob/v2.8.15/settings.gradle.kts (módulos del ejemplo)
- https://github.com/Harrys-HQ/ShinKu/releases/latest (versión y assets del ejemplo)
- https://api.github.com/repos/antigem/antigem (usado en el ejercicio de la parte 51)
- https://github.com/antigem/antigem (el proyecto de referencia)

---

—¿Y para qué me sirve entender esto?
—Para que cuando algo falle, sepas qué preguntar en vez de qué temer.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el que entiende el mecanismo deja de culpar a la suerte.

---

**Nota del corte (14-dic):** quinta publicación con las partes 49–58; se ampliará si el tema lo pide.
**Nota de verificación final (14-dic):** los ejemplos numéricos citan mediciones reales de la casa y los comandos son los que existen en este entorno.

## 🧪 Lo que se probó
- `wc -m`: 40.032 caracteres (por debajo del mínimo nuevo de 50.000).
- Sus 3 URLs comprobadas el 14-dic: 3 respondieron 200.

## ⚖️ Veredicto
Afirmable: los fundamentos explicados están medidos o citados de la casa. Hipótesis: la explicación es suficiente para un lector nuevo. No se sabe: si sustituye a practicar (declarado que no).

## 🕳️ Huecos declarados
- Longitud por debajo del mínimo nuevo.
- No hay ejercicio ejecutado por un lector real todavía.

## 🔁 Actualización
Medida el 14-dic-2026. Vigencia del dato: 30 días.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 📖 **lectura** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🧮 **algoritmo o cuenta** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🔌 **API o conector** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🗄️ **base de datos** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🖥️ **servidor** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🌙 **segundo plano o nocturno** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🧠 **memoria o razonamiento** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 📜 **regla o licencia** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🔑 **llave o clave** · 1 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 05 · Los fundamentos, explicados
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
