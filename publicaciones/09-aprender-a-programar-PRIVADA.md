# Publicación 09 · Aprender a programar de verdad

⏱️ Tiempo estimado de lectura atenta: 43–46 minutos

La Bandita · 15 de diciembre de 2026

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 🐍 Primer programa en Python
├── 🧠 Variables, funciones y errores
├── 📖 Leer código ajeno
├── 🌿 Git: guardar versiones
├── 🧪 Una prueba que muerde
├── 🐞 Depurar: de síntoma a causa
├── ❓ Preguntas frecuentes
└── 🔗 Enlaces

## ⚡ En una página

**Qué es.** La novena guía de La Bandita: el camino práctico para aprender a programar desde el teléfono, con proyectos pequeños y criterios de avance, no con listas de enlaces.

**Qué se verifica aquí.** Cada comando que se enseña se puede ejecutar en este teléfono (Termux/AntiGem), y cada consejo sale de un fallo real de la casa documentado con su número.

**Qué se aprende.** A escribir tu primer programa, a entender variables y funciones, a leer código ajeno, a guardar versiones con Git, a escribir una prueba que muerda y a depurar buscando la causa en vez del mensaje.

**A quién le sirve.** A quien quiere adentrarse en programación e ingeniería de sistemas, y a quien ya programa pero quiere métodos que se sostengan.

**Qué NO encontrarás.** Una lista de 500 enlaces, ni promesas de «dominar en 30 días», ni código que no se ejecute.

---

# La Bandita 116 · Primer programa en Python, línea a línea

*El primer programa no se copia: se entiende. Cada línea con su porqué.*

---

## 1 · El programa

Abre el terminal y escribe:

```bash
python -c 'print("hola, bandita")'
```

Sale: `hola, bandita`.

Y ahora el mismo programa en un fichero:

```bash
printf 'print("hola, bandita")\n' > hola.py
python hola.py
```

## 2 · Línea a línea

- `print(...)` es una **función**: una orden con nombre que hace algo (aquí, mostrar).
- `"hola, bandita"` es un **texto** (entre comillas): el argumento que le pasas.
- Los paréntesis son la llamada: sin ellos, `print` sería solo el nombre de la función.
- `python hola.py` significa: ejecuta el fichero `hola.py` con el programa `python`.

## 3 · Tu primer bug (a propósito)

```bash
python -c 'print(hola)'
```

Sale: `NameError: name 'hola' is not defined`.

Lee el error: "no está definido". ¿Por qué? Porque `hola` sin comillas es una **variable** (un nombre), y no existe. Las comillas convierten un nombre en un texto. Ese es el primer error entendido de la ruta, y vale más que veinte copiados.

## 4 · Un programa que hace algo

```python
nombre = "Bandita"
print("hola,", nombre)
veces = 3
for i in range(veces):
    print(i + 1, "vez")
```

- `nombre = "Bandita"`: guarda un valor en un nombre (variable).
- `print("hola,", nombre)`: muestra el texto y el valor de la variable.
- `for i in range(3):`: repite 3 veces (i = 0, 1, 2).
- La **indentación** (los espacios) es obligatoria en Python: marca qué está dentro del bucle.

Ejecútalo:
```bash
python hola.py
```

## 5 · Las trampas del primer día

- Copiar sin ejecutar: lo que no corre, no se entiende.
- El error es tu amigo: dice qué línea y qué palabra (léelo).
- La indentación no es estilo: en Python es sintaxis.
- Las comillas: `"texto"` no es `texto`.

## 6 · Ejercicio de hoy

Cambia el programa para que diga tu nombre y cuente hasta 5. Después rompe algo a propósito (quita los paréntesis de `print`) y lee el error. Eso último es lo que más enseña.

---

# La Bandita 117 · Variables, funciones y errores: el segundo día

*Con lo del primer día ya puedes hacer algo: guardar valores, repetir, mostrar. Hoy toca lo que lo hace útil: funciones, condiciones y los tres errores de siempre.*

---

## 1 · Variables y tipos

```python
edad = 26          # entero
nombre = "Can"     # texto
altura = 1.80      # decimal
vivo = False       # booleano
```

El **tipo** importa: `"26" + 1` falla; `26 + 1` da 27. Se convierte con `int("26")`.

## 2 · Condiciones

```python
if edad >= 18:
    print("adulto")
else:
    print("menor")
```

- `if` pregunta; `else` es el resto.
- `==` compara (¡no `=`!, que asigna).
- La indentación define el bloque.

## 3 · Funciones

```python
def saludo(nombre):
    return "hola, " + nombre

print(saludo("bandita"))
```

- `def` define, `return` devuelve.
- Una función hace **una** cosa y tiene nombre claro.
- Se prueba con valores raros: vacío, cero, negativo.

## 4 · Los tres errores de siempre

1. **SyntaxError**: algo mal escrito (falta `:`, paréntesis). Se lee la línea que dice.
2. **NameError**: usaste un nombre que no existe (variable sin crear o mal escrito).
3. **TypeError**: operaste tipos distintos (`"1" + 1`).

Los tres se leen abajo: el error dice la línea y el tipo.

## 5 · Las trampas

- `=` vs `==` (el más común).
- Comparar texto con número.
- Olvidar `return`.
- Funciones que hacen demasiado.

## 6 · En esta casa (medido)

- El validador del molde pasó por tres correcciones de su propio código antes de estar en verde (los errores propios, corregidos y declarados).
- La regla: un error no se esconde; se lee, se corrige y se prueba.

## 7 · Ejercicio de hoy

Escribe `maximo(a, b)` que devuelva el mayor. Pruébala con (1,2), (5,3), (2,2) y (-1,-9). Si falla con alguno, ya estás programando.

---

# La Bandita 118 · Git: guardar versiones sin perder nada

*Git es el cuaderno de versiones de tu trabajo: cada cambio guardado, y la posibilidad de volver. Es la herramienta que separa «lo perdí» de «lo tengo en la versión de ayer».*

---

## 1 · La idea, con Feynman

Git es como un álbum de fotos de tu proyecto: cada commit es una foto fechada, con un mensaje de qué cambió. Si hoy borras algo sin querer, vuelves a la foto de ayer.
Y las ramas son álbumes paralelos: pruebas algo sin tocar el álbum principal.

## 2 · Lo mínimo, en 6 comandos

```bash
git init                      # crear el cuaderno
git status                    # qué cambió
git add .                     # preparar los cambios
git commit -m "mensaje"        # guardar la foto
git log --oneline             # ver las fotos
git diff                      # qué hay distinto
```

## 3 · Con remoto (GitHub/GitLab)

```bash
git remote add origin https://github.com/OWNER/REPO.git
git push -u origin main
git clone <url>              # otra persona lo copia
git pull                     # traer lo nuevo
```

## 4 · Las trampas

- Commit sin mensaje útil («cambios»).
- Guardar tokens o contraseñas en un commit (queda para siempre en el historial).
- `git add .` sin mirar `git status` antes.
- Reescribir el historial de un repo compartido.
- Subir builds o cachés (un `.gitignore` bien puesto lo evita).

## 5 · El mensaje de commit que sirve

```
tipo(alcance): qué hace, en una frase

Por qué: la causa o el motivo.
Prueba: cómo se comprobó.
```

Tipos: `fix`, `feat`, `docs`, `test`, `chore`, `perf`.

## 6 · En esta casa (medido)

- Cada push se lee de vuelta por API (commit + tamaño) antes de decir «subido».
- Un repositorio quedó con un commit de «limpieza» tras un residuo: se corrigió en el mismo historial, no se ocultó.
- El espejo guarda cabeza de rama por repo con fecha: `21e75f80` (antigem), etc.

## 7 · Ejercicio de hoy

Crea un repo con un fichero `notas.md`, haz un commit con un mensaje útil, cambia algo, mira `git diff`, y vuelve al commit anterior con `git checkout -- notas.md`. Eso último es la magia: nada se perdió.

---

# La Bandita 119 · Una prueba que muerde

*Una prueba que nunca ha fallado no ha probado nada: puede estar siempre en verde aunque el código esté roto. La prueba buena se demuestra saboteándola.*

---

## 1 · La idea, con Feynman

Una prueba es un detector de humo: si no sabes si pita cuando hay humo, no sirve de nada. Se prueba el detector con humo de verdad (a propósito) antes de confiar en él.
Eso es «morder»: la prueba debe ponerse roja cuando el código se rompe.

## 2 · Python: unittest o pytest

```python
def suma(a, b):
    return a + b

def test_suma():
    assert suma(2, 3) == 5
    assert suma(-1, 1) == 0
```

Se ejecuta con `pytest -q` o `python -m unittest`.

## 3 · El sabotaje (la prueba de la prueba)

1. La prueba está en verde.
2. Rompe el código a propósito (`return a - b`).
3. La prueba debe ponerse **roja**.
4. Restaura el código.

Si sigue verde con el código roto, la prueba no muerde: se reescribe.

## 4 · Qué prueba una prueba

- El caso normal.
- El borde (vacío, cero, negativo, muy grande).
- El fallo que ya ocurrió (para que no vuelva).

## 5 · Las trampas

- Probar la función con la misma lógica que la función (no prueba nada).
- Pruebas que dependen de internet o de la hora.
- Probar solo el caso feliz.
- Un test que borra ficheros reales (usar `TMPDIR`).

## 6 · En esta casa (medido)

- El validador del molde: 13 pruebas; las primeras versiones tenían fallos propios (mapa, conjuntos, FAQ) que las pruebas cazaron antes de darlo por bueno.
- El kit del archivo: 10/10 en el banco `v2/fed4` con JUnit por consola.
- La regla: `NOCOMPILA` y `SIN DEPENDENCIAS` se distinguen de «no cazado».

## 7 · Ejercicio de hoy

Escribe una función `doble(x)` y su prueba. Después sabotea la función (`x + 1`) y comprueba que la prueba se pone roja. Restaura. Ese viaje de ida y vuelta es el día que aprendiste a probar.

---

# La Bandita 120 · Depurar: de síntoma a causa

*El error no es el problema: es la pista. Depurar es seguir la pista hasta la causa, y luego arreglar la causa, no el mensaje.*

---

## 1 · La idea, con Feynman

Depurar es como un detective: hay un síntoma (la app se cierra), sospechosos (las líneas de código), y una escena (el log). No se condena al primer sospechoso: se comprueba.

## 2 · El método en 5 pasos

1. **Reproduce**: si no puedes reproducirlo, no puedes arreglarlo (anota los pasos).
2. **Aísla**: ¿con qué dato falla? ¿con qué versión? ¿solo con esto?
3. **Lee el error**: la primera línea del stack, no la última.
4. **Hipótesis y una prueba**: propone una causa y compruébala con una medida (un print, una prueba, un log).
5. **Arregla y verifica**: corrige la causa, prueba el caso que fallaba y el resto.

## 3 · El ejemplo medido de la casa

Flutter «se colgaba»: 4 intentos sin pasar de «Building flutter tool».
- Aislar: ¿era la red? No (la caché estaba completa).
- Leer: el log no avanzaba, pero había procesos Java con CPU subiendo.
- Hipótesis: contención del candado (`lockfile`) por intentos previos.
- Prueba: sin otros procesos, `flutter --version` en **2,9 s**.
- Arreglo: no lanzar en paralelo; verificar con `time`.
- La causa no era el mensaje («colgado»): era el candado.

## 4 · Las trampas

- Arreglar el síntoma (quitar el mensaje de error, no la causa).
- Cambiar cinco cosas a la vez (no sabes qué funcionó).
- No anotar lo que se probó (se repite).
- Confiar en «debería funcionar» (se mide).
- Culpar al teléfono antes de mirar el código.

## 5 · El registro de depuración

```
Síntoma:   ...
Repro:     ...
Probé:     ... → resultado
Hipótesis: ...
Prueba:    ...
Causa:     ...
Arreglo:   ...
```

## 6 · En esta casa (medido)

- El «sin EXIT» de la toolchain: se relanzó 5 veces; al final EXIT=0. La causa no era el código: era el entorno que terminaba el proceso; el arreglo fue `setsid`.
- El 137 del build: OOM medido con `dmesg`, no supuesto.

## 7 · Ejercicio de hoy

Rompiste el `maximo(a,b)` del día anterior? Reproduce, aísla, lee, hipótesis, prueba, arregla, verifica. Rellena el registro de la sección 5.

---

# La Bandita 121 · Kotlin desde cero: el idioma de las apps de manga

*Las apps que usas (ShinKu, AniZen, Kototoro, AntiGem) están escritas en Kotlin. Este es el primer paso para leerlas (y cambiarlas algún día).*

---

## 1 · Lo mínimo

```kotlin
fun main() {
    val nombre = "Bandita"   // no cambia
    var veces = 3            // cambia
    println("hola, $nombre")
    for (i in 1..veces) println("vez $i")
}
```

- `val` = valor fijo; `var` = variable.
- `fun` define una función; `main` es la de entrada.
- `$nombre` interpola el valor dentro del texto.
- `1..veces` es un rango.

## 2 · Condiciones y tipos

```kotlin
val edad = 26
if (edad >= 18) println("adulto") else println("menor")

val texto: String = "26"
val numero: Int = texto.toInt()
```

Kotlin exige tipos coherentes (más que Python) y eso evita errores.

## 3 · Listas y funciones

```kotlin
fun doble(x: Int): Int = x * 2
val lista = listOf(1, 2, 3)
println(lista.map { doble(it) })   // [2, 4, 6]
```

- `map` transforma cada elemento.
- Las funciones cortas caben en una línea.

## 4 · Null: el error que Kotlin hace visible

```kotlin
var x: String? = null
println(x?.length)   // null, sin romper
```

El `?` dice «puede ser null»; el compilador te obliga a manejarlo. En Java, ese error se descubre al explotar.

## 5 · Las trampas

- `val` que intentas cambiar (error de compilación).
- `==` vs `===` (igualdad de valor vs identidad).
- Olvidar que todo es `val` por defecto: usa `var` solo si cambia.
- Comparar con null sin `?.`.

## 6 · En esta casa (medido)

- Al corte del 2026-12-31, los árboles upstream contienen 1.646 `.kt` en ShinKu y 1.603 en AniZen. Todo ese código usa estas cuatro ideas.
- Los nombres de paquetes importan para compatibilidad de extensiones (`eu.kanade.tachiyomi.source.*` congelado).

## 7 · Ejercicio de hoy

Escribe `fun maximo(a: Int, b: Int): Int` y pruébala desde `main` con (1,2), (5,3), (2,2). Compara con la versión de Python del día anterior: el mismo pensamiento en dos idiomas.

---

# La Bandita 122 · Compose: una pantalla simple

*Jetpack Compose es la forma moderna de dibujar pantallas en Android: en vez de decir «mueve este botón», describes «en esta posición hay un texto y un botón». Lee el estado, dibuja.*

---

## 1 · La idea, con Feynman

Compose es como un mueble modular: escribes funciones que devuelven piezas de interfaz (`Text`, `Button`, `Column`), y las combinas como bloques.
Como una receta: «columna: título arriba, botón abajo».

## 2 · La pantalla mínima

```kotlin
@Composable
fun Saludador() {
    var nombre by remember { mutableStateOf("") }
    Column(modifier = Modifier.padding(16.dp)) {
        Text("¿Cómo te llamas?")
        TextField(value = nombre, onValueChange = { nombre = it })
        Button(onClick = { /* acción */ }) {
            Text("Saludar a $nombre")
        }
    }
}
```

- `@Composable`: una función que dibuja.
- `remember { mutableStateOf(...) }`: guarda el valor entre redibujados.
- `Column`: apila en vertical.
- `onValueChange`: qué pasa al escribir.
- `onClick`: qué pasa al pulsar.

## 3 · El estado manda

En Compose, cuando el estado cambia, la pantalla se vuelve a dibujar sola. Se llama *recomposición*.
Regla de oro: la pantalla lee el estado, no lo modifica a mano en el dibujo.

## 4 · Las trampas

- Estado fuera del `remember` (se pierde al girar la pantalla).
- Trabajo pesado en el composable (debe ir a un hilo de fondo).
- Un `LazyColumn` dentro de otro (crash conocido).
- Recrear objetos en cada recomposición sin `remember`.

## 5 · En esta casa (medido)

- AniZen y ShinKu usan Compose (Material3) con el patrón «una pantalla = un composable de nivel superior que recibe datos y callbacks».
- La regla de la casa: la lógica va fuera del composable, en objetos puros que se pueden probar en JVM.
- `LazyColumn` anidado estuvo cerrando apps: está prohibido y vigilado por prueba.

## 6 · Ejercicio de hoy

Dibuja en papel (o en texto) una pantalla simple: título, campo, botón, lista. Después escribe su composable con las piezas de la sección 2. No hace falta que compile: el diseño primero.

---

# La Bandita 123 · Shell scripting: automatizar lo repetido

*El shell es el idioma del taller: un guion de 20 líneas ahorra horas. Estos son los patrones que no fallan.*

---

## 1 · Lo mínimo

```bash
#!/bin/bash
set -euo pipefail        # la regla de oro: falla rápido y no ocultes errores
for f in *.md; do
  echo "revisando $f"
done
```

- `set -euo pipefail`: si un comando falla, el guion para; si usas una variable vacía, avisa; si falla dentro de un pipe, se entera.
- Sin eso, un error silencioso pasa como éxito.

## 2 · Las piezas

```bash
echo "texto"                    # mostrar
VAR="valor"                     # variable (sin espacios en la asignación)
if [ -f "archivo" ]; then ... fi # si existe
while read -r l; do ...; done < fichero
$(comando)                      # salida de otro comando
comando > salida.txt 2>&1        # redirigir salida y errores
comando | grep texto            # encadenar
```

## 3 · Las trampas que cuestan horas

- `VAR = "x"` con espacios (error).
- Olvidar `"$VAR"` con comillas (rutas con espacios).
- `[ "$a" = "$b" ]` (comillas y espacios en el test).
- `cd` sin comprobar si falló.
- `rm -rf $DIR/` con DIR vacía: borra la raíz. Con `set -u` te salvas.
- Un `exit 0` fijo que oculta el fallo.

## 4 · Patrones útiles

```bash
# reintentar 3 veces
for i in 1 2 3; do comando && break || sleep 2; done

# candado (una sola ejecución)
mkdir lock 2>/dev/null || exit 1; trap 'rmdir lock' EXIT

# log con hora
echo "$(date -u +%FT%TZ) $msg" | tee -a log.txt
```

## 5 · En esta casa (medido)

- `sincronizar.sh`: con candado (dos a la vez no), `set -euo pipefail` y sha de cada fichero.
- `retomar.sh`: reanudar tras apagón con verificación en paralelo.
- `setsid` para que un proceso largo sobreviva la sesión: la toolchain terminó con EXIT=0 tras 5 intentos.

## 6 · Ejercicio de hoy

Escribe un guion de 10 líneas que cuente cuántos ficheros de una carpeta tienen más de 100 líneas:
```bash
#!/bin/bash
set -euo pipefail
n=0
for f in "$1"/*; do
  [ -f "$f" ] || continue
  [ "$(wc -l < "$f")" -gt 100 ] && n=$((n+1))
done
echo "$n ficheros largos"
```
Pruébalo con una carpeta y un fichero pequeño: debe decir 0. Luego añade uno largo: debe subir.

---

# La Bandita 124 · Expresiones regulares: buscar patrones sin morir

*Las «regex» son el idioma para decir «busca esto que sigue este patrón». Poderosas y peligrosas: un carácter mal puesto y no encuentra nada.*

---

## 1 · La idea, con Feynman

Una regex es un molde de galletas: describes la forma y solo encajan las que la tienen. `\d+` es el molde «uno o más dígitos»: encaja «42», no «cuarenta».

## 2 · Las piezas básicas

| Símbolo | Significa |
|---|---|
| `.` | cualquier carácter |
| `\d` | un dígito |
| `\w` | letra, número o _ |
| `\s` | espacio |
| `+` | uno o más |
| `*` | cero o más |
| `?` | opcional |
| `[abc]` | uno de esos |
| `[^abc]` | cualquiera menos esos |
| `^` `$` | inicio / fin de línea |
| `(...)` | grupo |
| `\|` | o |

Ejemplo: `^#\s+(.+)` = «una línea que empieza por #, espacio, y algo que se captura».

## 3 · En la práctica (Python)

```python
import re
texto = "Issue #75 abierto el 2026-12-13"
m = re.search(r"#(\d+)", texto)
print(m.group(1))                      # 75
print(re.findall(r"\d{4}-\d{2}-\d{2}", texto))   # ['2026-12-13']
```

Y en el terminal: `grep -E 'patron' fichero`.

## 4 · Las trampas

- Escapar: `\d` en Python dentro de `r"\d"` (raw string) se lee bien; `"\d"` avisa.
- `.` también casa con comillas y paréntesis que no querías.
- `+` es goloso: `a+` coge todo lo posible; con `?` (`a+?`) coge lo mínimo.
- Paréntesis mal cerrados: el error más común.
- Probar con un caso y creer que funciona con todos.

## 5 · El método

1. Escribe el patrón con un ejemplo.
2. Prueba con algo que **debe** casar.
3. Prueba con algo que **no debe** casar.
4. Si falla, recorta el patrón por partes.

## 6 · En esta casa (medido)

- El extractor de URLs: `https?://[^ )"<>]+` encontraba 82; al no quitar el backtick final, 34 «muertas» falsas. Corregido con `sed 's/[`.,;:]*$//'`: 41/41 vivas.
- Los validadores usan `re` con pruebas que muerden: cada patrón tiene su caso válido e inválido.

## 7 · Ejercicio de hoy

Escribe un patrón que encuentre fechas `2026-12-15` y pruébalo:
```python
re.findall(r"\d{4}-\d{2}-\d{2}", "hoy es 2026-12-15 y ayer 2026-12-14")
```
1. Qué devuelve: ______
2. Qué patrón escribirías para fechas `15/12/2026`: ______

---

# La Bandita 125 · Leer un stack trace (el error completo, de arriba abajo)

*Un «se ha detenido la app» con su trace es una carta con remitente: dice la línea exacta. Casi todo el mundo se queda en la primera línea; aquí se lee entera.*

---

## 1 · La idea, con Feynman

Un stack trace es la lista de llamadas que llevaron al fallo, como las muñecas rusas abiertas: la de fuera llamó a la de dentro, y así hasta la que se rompió.
Se lee de abajo arriba para la causa y de arriba abajo para el síntoma.

## 2 · La anatomía

```
FATAL EXCEPTION: main
Process: app.anizen, PID: 12345
java.lang.OutOfMemoryError: Failed to allocate...
    at a.b.c.ProtobufDecoder.populateCache(...)   ← donde explotó
    at a.b.c.BackupDecoder.decode(...)            ← quien la llamó
    at a.b.c.RestoreScreenModel.validate(...)     ← y quien a ese
Caused by: java.lang.X ...
    at ...
```

- **FATAL**: la app murió.
- **Process/PID**: quién.
- **El tipo de error**: `OutOfMemoryError`, `NullPointerException`, `FileNotFoundException`...
- **`at ...`**: la pila (el más interno arriba).
- **`Caused by`**: la causa real, a veces más abajo.

## 3 · Cómo se lee

1. La excepción (primera línea): qué tipo.
2. La primera `at` que sea TU código (o de la app), no del sistema.
3. ¿Qué había ahí? ¿null? ¿memoria? ¿fichero?
4. Busca `Caused by` si existe.
5. Anota: fichero, línea, causa probable.

## 4 · Los errores típicos y su causa

| Error | Suele significar |
|---|---|
| NullPointerException | algo no existía (null) |
| OutOfMemoryError | memoria (parte 55) |
| FileNotFoundException | ruta/permiso (parte 60) |
| NetworkOnMainThread | trabajo de red en el hilo principal |
| ANR | el hilo principal tardó >5 s |
| ClassNotFoundException | falta la clase/extension |

## 5 · Las trampas

- Leer solo la última línea (es la consecuencia).
- Copiar 500 líneas al issue (pega las 10 relevantes).
- Ocultar el trace (sin él, se adivina).
- Pegar datos personales del trace (rutas con tu nombre).

## 6 · En esta casa (medido)

- El OOM al restaurar: `populateCache` en el trace fue la pista que llevó a la carga completa en memoria.
- El 137 del build: sin trace, pero con `dmesg` (el OOM killer lo mató).

## 7 · Ejercicio de hoy

Busca un trace en un issue que leas y anota:
1. Tipo de error: ______
2. La primera línea de la app (no del sistema): ______
3. Causa probable: ______

---

# La Bandita 126 · Tu primer proyecto: la agenda de contactos

*Un proyecto pequeño y completo: guardar, listar, buscar y borrar contactos, con su prueba. Es el primer programa que sirve para algo.*

---

## 1 · Qué hace

```
$ python agenda.py añadir "Marea" "123"
añadido: Marea
$ python agenda.py lista
Marea · 123
$ python agenda.py buscar Marea
Marea · 123
$ python agenda.py borrar Marea
borrado: Marea
```

Guarda los contactos en `agenda.json` (para no perderlos al cerrar).

## 2 · El código, por partes

```python
import json, pathlib, sys
ARCHIVO = pathlib.Path("agenda.json")

def cargar():
    return json.loads(ARCHIVO.read_text()) if ARCHIVO.exists() else {}

def guardar(d):
    ARCHIVO.write_text(json.dumps(d, ensure_ascii=False, indent=1))

def main(argv):
    d = cargar()
    if not argv: print("uso: agenda.py añadir|lista|buscar|borrar"); return 2
    orden, *resto = argv
    if orden == "añadir" and len(resto) == 2:
        d[resto[0]] = resto[1]; guardar(d); print("añadido:", resto[0])
    elif orden == "lista":
        for n, t in sorted(d.items()): print(f"{n} · {t}")
    elif orden == "buscar":
        for n, t in d.items():
            if resto[0].lower() in n.lower(): print(f"{n} · {t}")
    elif orden == "borrar" and resto and resto[0] in d:
        d.pop(resto[0]); guardar(d); print("borrado:", resto[0])
    else:
        print("orden desconocida"); return 2
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## 3 · Por qué se hace así

- **Un fichero JSON**: simple, legible y portable (parte 74).
- **Funciones cortas**: cargar, guardar y main (no todo en un bloque).
- **`sys.exit` con código**: 0 si fue bien, 2 si hubo error.
- **Validación**: si falta un argumento, lo dice, no revienta.

## 4 · Su prueba

```python
def test_borrar(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    import agenda
    agenda.ARCHIVO = tmp_path/"agenda.json"
    agenda.ARCHIVO.write_text('{"Marea": "123"}')
    assert agenda.main(["borrar", "Marea"]) == 0
    assert not agenda.cargar()
```

- `tmp_path`: carpeta temporal (no ensucia tu árbol real).
- Comprueba el caso que importa: que borra de verdad.
- Se sabotea: si `main` no guarda, la prueba se pone roja.

## 5 · Las mejoras que lo hacen tuyo

1. Añadir teléfono con formato (validar).
2. Exportar a CSV.
3. Búsqueda por número.
4. Respaldo antes de borrar.

Cada mejora: una rama, una prueba, un commit (parte 118).

## 6 · Ejercicio de hoy

Escribe `agenda.py`, pruébala con tus datos de prueba y añade **una** mejora con su prueba. Cuando algo funcione, ya no eres principiante: eres alguien que ha publicado una herramienta.

---

# La Bandita 127 · Código limpio: el que se puede leer mañana

*Limpio no es bonito: es el que otro (o tú en un mes) entiende sin esfuerzo. Reglas cortas, con porqué.*

---

## 1 · La idea, con Feynman

El código se escribe una vez y se lee cien. Limpio es como una cocina ordenada: no por estética, para encontrar el cuchillo sin abrir todos los cajones.

## 2 · Las reglas que más pagan

1. **Nombres que dicen qué es**: `tiempo_espera`, no `t`.
2. **Funciones cortas**: una cosa cada una.
3. **Sin números mágicos**: `MAX_INTENTOS = 3`, no un 3 perdido.
4. **Sin duplicar**: si lo copiaste dos veces, es una función.
5. **Estructura antes que comentario**: si necesitas explicar el código, prueba a simplificarlo.
6. **Errores explícitos**: `try/except` que dice qué pasó, no uno vacío.
7. **Una sola indentación profunda**: si hay 4 niveles, algo se puede extraer.

## 3 · El antes / después

Antes:
```python
def f(l):
    r = []
    for x in l:
        if x > 0:
            r.append(x*2)
    return r
```

Después:
```python
def dobles_positivos(numeros):
    return [n * 2 for n in numeros if n > 0]
```

Mismo comportamiento, más claro. (La prueba decide: se ejecuta con [-1,0,2] → [4].)

## 4 · Las trampas

- Limpiar sin pruebas: rompes sin saber.
- Comentarios que mienten (dicen lo que el código ya no hace).
- Refactorizar y cambiar comportamiento a la vez.
- Nombres en spanglish mezclados.

## 5 · En esta casa (medido)

- La regla: cualquier cambio con su prueba, y el antes/después medido.
- El validador del molde: 13 pruebas y varias correcciones propias (nombres y lógica) antes de estar verde.

## 6 · Ejercicio de hoy

Toma una función que escribiste hoy y renómbrala:
1. Antes: ______
2. Ahora: ______
3. ¿Cambió alguna prueba? ______ (si no, el nombre solo era feo; si sí, el nombre mentía)

---

# La Bandita 128 · Refactor sin miedo: cambiar por dentro sin cambiar por fuera

*Refactorizar es ordenar la casa sin cambiar quién vive en ella: el comportamiento es el mismo, el código queda mejor. Sin miedo, con red.*

---

## 1 · La idea, con Feynman

Refactor es como reorganizar la cocina: los mismos ingredientes, el mismo plato, pero ahora encuentras la sal sin abrir cinco cajones.
La prueba de que es refactor y no cambio: **el plato sabe igual** (las pruebas pasan).

## 2 · La red de seguridad

1. Pruebas del comportamiento actual (las que ya hay o las que escribas).
2. Un cambio pequeño cada vez.
3. Ejecutar las pruebas tras cada cambio.
4. Commit por paso (se puede deshacer).

Sin pruebas, no es refactor: es reescritura a ciegas.

## 3 · Los refactors más seguros

- Renombrar (una variable, una función): el IDE o un sed con pruebas.
- Extraer función (un bloque con nombre).
- Eliminar duplicado (dos bloques iguales → una función).
- Mover a su módulo (una función a su sitio).
- Simplificar condición (`if a and not b` → nombre propio).

## 4 · Las trampas

- Refactor + funcionalidad nueva en el mismo commit.
- Cambiar varias cosas a la vez.
- Refactorizar lo que no se entiende (primero se entiende).
- Optimizar sin medir (el refactor no siempre es más rápido).

## 5 · En esta casa (medido)

- El validador: se cambió la comprobación de C8 (por línea en vez de ventana) y de C11 (encabezado) con sus pruebas en verde: refactor con red.
- La herramienta de conteo se creó para acabar el desfase 31/33: refactor de documentación con medida.

## 6 · Ejercicio de hoy

Elige una función larga y haz UN cambio: extrae un bloque con nombre. Ejecuta pruebas. Si no hay pruebas, primero escribe una que capture el comportamiento actual.

---

# La Bandita 129 · JSON y APIs en Python (tu primer cliente)

*Casi todos los datos del mundo viajan en JSON por una API. Con 10 líneas de Python puedes leerlos tú.*

---

## 1 · El cliente mínimo

```python
import json, urllib.request

url = "https://api.github.com/repos/antigem/antigem"
with urllib.request.urlopen(url, timeout=30) as r:
    datos = json.load(r)
print(datos["full_name"], "·", datos["stargazers_count"], "estrellas")
```

- `urlopen` hace la petición (GET).
- `json.load` convierte el texto en un diccionario de Python.
- `datos["campo"]` accede.

## 2 · Leer una lista

```python
with urllib.request.urlopen("https://api.github.com/users/Alex17273747576777/repos?per_page=100") as r:
    repos = json.load(r)
for x in repos[:5]:
    print(x["name"], x["pushed_at"][:10])
```

## 3 · Escribir JSON

```python
import json
json.dump({"app": "marea"}, open("estado.json", "w"), ensure_ascii=False, indent=1)
```

- `ensure_ascii=False`: guarda las tildes legibles.
- `indent=1`: legible para humanos.

## 4 · Los códigos HTTP

| Código | Significa |
|---|---|
| 200 | bien |
| 404 | no existe |
| 403 | prohibido (o límite) |
| 500 | el servidor falló |

Se comprueban con `r.status` antes de leer.

## 5 · Las trampas

- No poner timeout (se queda colgado).
- Suponer que el campo existe (`.get("campo")` es más seguro).
- Guardar tokens en el código.
- Abusar de una API sin clave (límite).
- Leer la respuesta como texto y no parsearla.

## 6 · En esta casa (medido)

- `espejo.py`: 13 repos leídos por API en ~20 s, guardando código HTTP y fecha.
- El verificador de enlaces: 141 URLs con HEAD/GET y su código.
- Un 404 se trata como «parcial», no como «borrar lo que sabía».

## 7 · Ejercicio de hoy

```python
import json, urllib.request
with urllib.request.urlopen("https://api.github.com/repos/krishna3163/OmniShizuku") as r:
    d = json.load(r)
print(d["stargazers_count"], d["license"]["spdx_id"], d["pushed_at"][:10])
```
1. Lo que te salió: ______
2. Compáralo con la tabla de la parte 87: ¿coincide? ______

---

# La Bandita 130 · Un CLI de verdad con argparse

*Tu agenda ya corre, pero `añadir "Marea" "123"` es frágil: si falta un argumento, revienta. `argparse` convierte eso en un programa que se explica solo.*

---

## 1 · La idea, con Feynman

`argparse` es el cartel de la puerta: dice qué se puede pedir, cómo, y contesta «no entendí» en vez de caerse.
Es la diferencia entre un menú impreso y un camarero que adivina.

## 2 · La agenda, con argparse

```python
import argparse

def main():
    ap = argparse.ArgumentParser(prog="agenda", description="Contactos simples")
    sub = ap.add_subparsers(dest="orden", required=True)
    a = sub.add_parser("añadir"); a.add_argument("nombre"); a.add_argument("telefono")
    sub.add_parser("lista")
    b = sub.add_parser("buscar"); b.add_argument("texto")
    d = sub.add_parser("borrar"); d.add_argument("nombre")
    args = ap.parse_args()
    print("orden:", args.orden, "·", vars(args))
```

- `subparsers`: cada orden con sus argumentos.
- `required=True`: no se puede ejecutar sin orden.
- Algo como `agenda añadir` sin teléfono imprime el uso y sale con código 2: sin crash.

## 3 · El `--help` gratis

```bash
python agenda.py --help
python agenda.py añadir --help
```

Ese texto lo genera argparse: documentación que no se desactualiza.

## 4 · Las trampas

- Validar a mano lo que argparse ya hace (faltan argumentos, tipos).
- Un `--flag` que cambia el comportamiento y no está documentado.
- `args` sin comprobar (el subcomando puede no venir).
- Códigos de salida todos en 0 (un error debe salir con ≠ 0).

## 5 · En esta casa (medido)

- `validar_publicacion.py --json --minimo N --maximo N`: opciones declaradas y probadas.
- `empujar_carpeta.py --autoprueba`: un modo seguro que se ejecuta sin efectos.
- La regla: si el uso está mal, se explica y se sale con código 2 (no traceback).

## 6 · Ejercicio de hoy

Migra tu agenda a argparse y comprueba:
1. `--help` muestra las órdenes: sí/no
2. Sin argumentos: ¿traceback o ayuda? ______
3. `añadir` sin teléfono: ______

---

# La Bandita 131 · Segundo proyecto: un descargador legal y honesto

*Un proyecto con red de verdad: bajar un recurso que tienes derecho a descargar, con control de tamaño, reintentos y registro. Es el puente entre «mi script» y «mi herramienta».*

---

## 1 · Qué hace

```
$ python bajar.py <url> --destino "$HOME/Downloads" --max 50
descargando: 12,3 MB / 50 MB (24 %)
guardado: $HOME/Downloads/archivo (12,3 MB)
```

Reglas: avisa si el recurso supera el máximo, guarda en una carpeta que elijas, y no sobrescribe sin decirlo.

## 2 · El código, por partes

```python
import argparse, pathlib, urllib.request, sys

def bajar(url, destino, max_mb):
    destino.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=30) as r:
        total = int(r.headers.get("Content-Length") or 0)
        if total and total > max_mb * 1024 * 1024:
            print(f"demasiado grande: {total/1024/1024:.1f} MB > {max_mb} MB"); return 3
        nombre = pathlib.Path(urllib.parse.urlparse(url).path).name or "archivo"
        salida = destino / nombre
        if salida.exists():
            print(f"ya existe: {salida} (no se sobrescribe)"); return 4
        datos = r.read()
    salida.write_bytes(datos)
    print(f"guardado: {salida} ({len(datos)/1024/1024:.1f} MB)")
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("--destino", default="Descargas")
    ap.add_argument("--max", type=int, default=50, help="MB máximos")
    a = ap.parse_args()
    return bajar(a.url, pathlib.Path(a.destino).expanduser(), a.max)

if __name__ == "__main__":
    sys.exit(main())
```

## 3 · Qué lo hace honesto

- Controla el tamaño **antes** de bajar (si el servidor lo declara).
- No sobrescribe: dice que existe.
- Códigos de salida: 0 bien, 3 demasiado grande, 4 ya existe.
- Con `timeout`: no se cuelga.
- Con `--max`: el usuario manda.

## 4 · Lo que le falta (y cómo sigue)

- Reanudar descargas interrumpidas (`Range`).
- Progreso real por bloques (no de golpe).
- Hash opcional para verificar la descarga (parte 101).

Cada una es una mejora con su prueba.

## 5 · Las trampas

- Guardar en `/tmp` (no existe aquí): `$TMPDIR`.
- Bajar sin límite: disco lleno.
- Sobrescribir sin avisar: datos perdidos.
- Sin reintento: la red falla una vez y pierdes todo.

## 6 · Ejercicio de hoy

Escribe `bajar.py`, pruébalo con un fichero público pequeño y comprueba:
1. Tamaño guardado: ______
2. Lo corres dos veces: ¿qué dice la segunda? ______
3. `--max 0`: ¿qué hace? ______

---

# La Bandita 132 · Publicar tu herramienta (sin que dé vergüenza)

*Ya tienes algo que funciona. Publicarla es ponerle puerta y dirección: README, licencia, explicación, y las reglas del proyecto donde va. Así se publica.*

---

## 1 · Antes de publicar: la lista de 8

1. Funciona (con prueba).
2. README: qué hace, cómo se instala, un ejemplo que funciona.
3. LICENSE (MIT es la más común para herramientas pequeñas).
4. Un `.gitignore` (no subir datos, cachés, claves).
5. Sin secretos en el código ni en el historial.
6. Un ejemplo reproducible en el README.
7. Una versión (v0.1.0).
8. Un `--help` que explica el uso.

Si falta uno, no está lista.

## 2 · Dónde publicarla

- **Tu repo en GitHub** con README y licencia.
- **Si es de un ecosistema**: en su repo (no copies la app).
- **Si es un parche**: en el issue del proyecto original, con la evidencia (nunca en tu clon).

## 3 · El primer issue: tuyo

Nada más publicar, abre un issue en tu propio repo con lo que sabes que falta («reanudar descargas»). Es tu lista de tareas pública y muestra que el proyecto es honesto: no finge estar terminado.

## 4 · Las trampas

- Publicar sin licencia (nadie puede usarla legalmente).
- Prometer en el README lo que no hace.
- Subir el APK en vez del código.
- Hacer un PR al original sin que lo pidan (Q4→B).
- No anotar la versión exacta.

## 5 · En esta casa (medido)

- Las herramientas del taller se publican en un repo propio con su README y su prueba (14 ficheros leídos de vuelta).
- Cada push se verifica leyendo el contenido remoto, no con la esperanza.
- Las reglas del proyecto ajeno se respetan: se mide, se sugiere, no se impone.

## 6 · Ejercicio de hoy

Prepara la publicación de tu `agenda.py`:
1. README en 5 líneas: ______
2. Licencia elegida: ______
3. El issue que abrirías: ______
4. Lo que no sabes si funciona: ______
Con eso tienes la primera versión lista para el mundo.

---

# La Bandita 133 · Tercer proyecto: un buscador de duplicados

*Un proyecto con un problema real (y que ya existe en las apps que usas): encontrar ficheros repetidos sin borrar nada por error.*

---

## 1 · Qué hace

```
$ python dupes.py "$HOME/Descargas"
2 grupos de duplicados (4 ficheros, 18,2 MB recuperables)
  a.jpg = b.jpg   (9,1 MB)
  c.pdf = d.pdf   (9,1 MB)
```

Solo informa: no borra. El borrado es decisión humana (esa es la lección de la casa).

## 2 · El código

```python
import hashlib, pathlib, sys
from collections import defaultdict

def huella(f, bloque=1 << 20):
    h = hashlib.sha256()
    with open(f, "rb") as fh:
        while trozo := fh.read(bloque):
            h.update(trozo)
    return h.hexdigest()

def grupos(carpeta):
    por_tam = defaultdict(list)
    for f in pathlib.Path(carpeta).rglob("*"):
        if f.is_file(): por_tam[f.stat().st_size].append(f)
    dup = defaultdict(list)
    for tam, fs in por_tam.items():
        if len(fs) < 2: continue
        for f in fs: dup[huella(f)].append(f)
    return {h: fs for h, fs in dup.items() if len(fs) > 1}

if __name__ == "__main__":
    g = grupos(sys.argv[1])
    total = sum(f.stat().st_size for fs in g.values() for f in fs[1:])
    print(f"{len(g)} grupos de duplicados ({sum(len(fs) for fs in g.values())} ficheros, {total/1e6:.1f} MB recuperables)")
    for h, fs in g.items(): print(" ", " = ".join(x.name for x in fs), f"({fs[0].stat().st_size/1e6:.1f} MB)")
```

## 3 · Por qué está bien hecho

- **Primero por tamaño**: comparar solo los del mismo tamaño ya quita casi todos.
- **Hash solo cuando hace falta**: caro pero exacto.
- **Streaming del hash**: no carga el fichero entero (los ficheros grandes).
- **No borra**: informa.

## 4 · Las tramas de este proyecto

- Comparar nombres (dos ficheros distintos pueden llamarse igual).
- Cargar ficheros enteros en memoria.
- Borrar automáticamente (nunca sin confirmar).
- Olvidar los enlaces simbólicos (puede contar dos veces).

## 5 · En esta casa (medido)

- La fusión de duplicados de las apps se reportó como issue: la detección por subcadena daba 5 falsos positivos y 1 falso negativo en 8 pares reales.
- En el taller: dos ficheros idénticos se detectan por su sha256 (mismo hash, mismo contenido).

## 6 · Ejercicio de hoy

Corre `dupes.py` en una carpeta con fotos repetidas:
1. Grupos: ______
2. MB recuperables: ______
3. ¿Qué harías con ellas? ______ (si dices «borrar», primero una copia)

---

# La Bandita 134 · Ejercicios con solución (el músculo)

*Diez ejercicios cortos, de menos a más, con su solución al final. Se hacen en el teléfono.*

---

## 1 · Los ejercicios

1. **Saludo**: función que reciba un nombre y devuelva «hola, X».
2. **Par o impar**: función que diga si un número es par.
3. **Mayor de tres**: el máximo de a, b, c.
4. **Cuenta de vocales**: cuántas vocales tiene un texto.
5. **Invertir**: un texto al revés.
6. **Lista de pares**: de una lista, los que son pares, en orden.
7. **Suma de lista**: sin usar `sum`.
8. **Palíndromo**: ¿se lee igual al revés? (ignorando mayúsculas y espacios)
9. **FizzBuzz**: del 1 al 15: múltiplo de 3 «Fizz», de 5 «Buzz», de ambos «FizzBuzz», si no el número.
10. **Fichero**: leer un fichero y contar sus líneas sin cargarlo entero.

## 2 · Soluciones (para comparar, no para copiar antes)

```python
def saludo(n): return f"hola, {n}"
def par(n): return n % 2 == 0
def mayor(a,b,c): return max(a,b,c)
def vocales(t): return sum(1 for c in t.lower() if c in "aeiou")
def invertir(t): return t[::-1]
def pares(l): return [x for x in l if x % 2 == 0]
def suma(l): return sum(l)
def palindromo(t):
    t = "".join(c.lower() for c in t if c.isalnum())
    return t == t[::-1]
def fizzbuzz(n):
    for i in range(1, n+1):
        print("FizzBuzz" if i%15==0 else "Fizz" if i%3==0 else "Buzz" if i%5==0 else i)
def lineas(f):
    with open(f, "rb") as fh:
        return sum(t.count(b"\n") for t in iter(lambda: fh.read(1<<20), b""))
```

La 10 es la interesante: lee por trozos en vez de cargar todo (como una app bien hecha).

## 3 · Cómo se corrigen

Para cada uno: prueba con el caso normal, con el vacío, con el borde. Si tu solución y la de arriba difieren, decide cuál es más clara (no cuál es más corta).

## 4 · En esta casa (medido)

- Ejercicio 10 = el mismo patrón que un backup en streaming: leer por bloques, no todo de golpe.
- Ejercicio 8 = el mismo patrón que el normalizado de títulos que hoy vive en un LIKE: por eso se reportó.

## 5 · Ejercicio de hoy

Haz los 10 (o los 5 que puedas), con sus pruebas. El 8 y el 10 valen doble.

---

# La Bandita 135 · Cómo seguir aprendiendo (sin perderse en el camino)

*Ya sabes lo mínimo: programas algo, lo pruebas, lo guardas. Lo que sigue es cómo crecer sin acumular cursos que no abres.*

---

## 1 · La regla del proyecto

No se aprende un lenguaje: se termina un proyecto con él. Uno por etapa, y cada etapa enseña lo que el anterior no necesitó.

## 2 · La rutina de 1 hora

- 10 min: leer (documentación del día).
- 40 min: escribir (proyecto real).
- 10 min: anotar (qué aprendí, qué falló, qué sigue).

Tres líneas de anotación valen más que tres horas sin registro.

## 3 · Qué estudiar después (en orden)

1. Estructuras de datos (listas, mapas, colas) y cuándo usar cada una.
2. Bases de datos (SQL) y persistencia.
3. Redes (HTTP, JSON, API) - ya empezado.
4. Concurrencia (dos cosas a la vez) y por qué es difícil.
5. Sistemas (procesos, memoria, permisos) - parte 59.
6. Pruebas y CI (que el trabajo se valide solo).

## 4 · De dónde sacar proyectos

- Un problema tuyo (una agenda, un descargador, un buscador de duplicados).
- Uno pequeño de un juego (adivinar número, piedra papel tijera).
- Arreglar un bug pequeño de un proyecto que uses (con su guía).
- Documentar algo que entendiste (enseñar es la mejor prueba).

## 5 · Las trampas del aprendizaje

- Ver 20 tutoriales y no ejecutar ninguno.
- Empezar 5 cursos y acabar 0.
- Copiar sin entender (funciona hoy, falla mañana).
- Compararte con quien lleva 10 años.
- Aburrirte del proyecto y culpar al lenguaje.

## 6 · En esta casa (medido)

- La ruta de aprendizaje de la casa está en `ruta-programacion-sistemas`, con laboratorios ejecutables y sus pruebas (13 en verde).
- Las guías de normas-de-diseno enseñan el oficio con errores reales, no con teoría.

## 7 · Ejercicio de hoy

Escribe tu plan de 7 días:
```
Día 1: proyecto ______
Día 2: proyecto ______
...
```
Siete días con un proyecto pequeño cada uno te enseña más que siete tutoriales.

---

# La Bandita 136 · Leer código ajeno sin miedo

*El código de otro parece un idioma extranjero la primera vez. No lo es: es el mismo idioma que ya hablas, en otra voz. Este es el método para entrar en cualquier proyecto.*

---

## 1 · La idea, con Feynman

Leer código ajeno es como llegar a una ciudad nueva: primero el mapa (README), luego las calles principales (el punto de entrada), luego las casas (los módulos), y solo después los callejones (los detalles).
Nadie entiende una ciudad entera el primer día, y no hace falta.

## 2 · El recorrido de 30 minutos

1. **README y docs**: qué hace, cómo se ejecuta.
2. **El punto de entrada**: busca `main`, `App`, `MainActivity`, `index`.
3. **Sigue un flujo completo**: abre una pantalla o un comando y sigue su camino.
4. **Anota el vocabulario**: nombres de clases que se repiten (Manga, Source, Chapter…).
5. **Busca con grep**, no leyendo todo: `rg "fun nombre"`, `rg "class X"`.
6. **No entiendas todo**: entiende un flujo.

## 3 · Las preguntas que abren puertas

- ¿Dónde entra el usuario? (botón → función)
- ¿De dónde salen los datos? (API, base)
- ¿Dónde se muestra? (pantalla, texto)
- ¿Qué se prueba? (tests)
- ¿Qué es lo más raro? (comentarios, TODO)

## 4 · Las trampas

- Leer fichero por fichero alfabéticamente (perdido en 10 minutos).
- Saltar a los detalles antes del flujo.
- Juzgar el código sin entender su contexto.
- Copiar y cambiar sin entender (llega el bug).
- Miedo a no entender: no hace falta entender todo.

## 5 · Un ejemplo, de la casa

En ShinKu: `App.kt` (entrada) → `SyncManager` (datos) → `SyncPreferences` (ajustes) → `SyncTriggerOptions` (cuándo). Siguiendo cuatro ficheros se entiende la sincronización, sin leer los 1.646 `.kt` del árbol de ShinKu al corte del 2026-12-31.

## 6 · En esta casa (medido)

- La lectura del decodificador de páginas (257 líneas) llevó a 9 hallazgos publicados en el #75.
- Cada propuesta cita el fichero y la línea reales: `grep -n` lo confirma.

## 7 · Ejercicio de hoy

Elige un proyecto open source pequeño y haz el recorrido de la sección 2. Escribe:
1. Punto de entrada: ______
2. Un flujo que seguiste: ______
3. Tres nombres del vocabulario: ______
4. Lo que no entendí: ______ (declararlo también es avanzar)

---

# La Bandita 137 · Los diez mensajes de error más comunes (y qué hacer)

*Casi todos los errores del primer año son diez. Reconocerlos ahorra horas.*

---

1. **`SyntaxError: invalid syntax`** (Python) / **`expecting ')'`** (Kotlin)
   Falta un paréntesis, dos puntos o coma. Mira la línea que dice (y la anterior).

2. **`IndentationError`**
   La sangría no es uniforme. En Python el bloque debe estar alineado.

3. **`NameError: name 'x' is not defined`**
   Usaste una variable sin crearla (o mal escrita).

4. **`TypeError: can only concatenate str (not "int") to str`**
   Mezclaste texto y número: `str(n)` o `int(t)`.

5. **`IndexError: list index out of range`**
   Pediste la posición 5 de una lista de 3.

6. **`KeyError: 'campo'`**
   La clave no existe: usa `.get("campo")`.

7. **`FileNotFoundError`**
   La ruta no existe (¿espacios? ¿$/TMPDIR?).

8. **`ModuleNotFoundError`**
   Falta el paquete (`pip install`) o el `sys.path` no incluye la carpeta.

9. **`NullPointerException` / `Null can not be a value`** (Kotlin)
   Algo valía null. Usa `?.`, `?:` o comprueba antes.

10. **`OutOfMemoryError` / killed 137**
    Memoria: reduce el tamaño, trocea, o mira el heap.

---

## La regla de oro

El mensaje no es un castigo: es la pista más concreta que tendrás.
1. Léelo entero.
2. Ve a la línea que dice (y a la anterior).
3. Comprueba la hipótesis con una prueba pequeña.
4. Solo después, busca en el buscador (con el mensaje exacto).

## En esta casa (medido)

- `NameError` del primer programa de la ruta: se corrigió leyendo, no copiando.
- `ModuleNotFoundError: sistema_experto`: se arregló con un `conftest.py` que añade la carpeta al path (13 pruebas en verde).
- El daemon de Gradle que no arranca: no es un error de código, es de memoria del entorno (límite medido).

## Ejercicio de hoy

Provoca tres errores a propósito (un `NameError`, un `TypeError` y un `IndexError`), lee cada mensaje y corrígelo. Tres errores entendidos valen más que treinta copiados.

Y un consejo de cierre: guarda una libreta con los errores que más te costaron. En un mes tendrás tu propio manual, con los diez errores que a TI te pasan, que vale más que cualquier lista genérica porque está medido en tu taller. Un error anotado es un error que no vuelves a pagar dos veces.

Y si un error no está en la lista, no pasa nada: anótalo con su mensaje exacto y su línea; en la próxima pasada será uno de los tuyos.

---

## ❓ Preguntas frecuentes

**1 · ¿Necesito una computadora?**
No para empezar: este teléfono con Termux/AntiGem alcanza para escribir, ejecutar y probar.

**2 · ¿En qué idioma empiezo?**
Python: sintaxis clara y sirve para todo. Kotlin después, si te llama el mundo Android.

**3 · ¿Cuánto tardo?**
Una hora al día con un proyecto pequeño enseña más que ocho horas sin proyecto.

**4 · ¿Tengo que memorizar?**
No: se aprende leyendo, escribiendo y cometiendo errores que se entienden.

**5 · ¿Qué es un bug?**
Un error en el comportamiento; se depura buscando la causa, no el mensaje.

**6 · ¿Qué es una prueba?**
Un programa que comprueba otro programa; si nunca ha fallado, no ha probado nada (se sabotea a propósito).

**7 · ¿Qué es Git?**
Un cuaderno de versiones: guarda cada cambio y te deja volver.

**8 · ¿Puedo aportar a proyectos sin saber mucho?**
Sí: documentación, pruebas manuales y reportes verificados (parte 18).

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-15, medida con `wc -m` en cada parte.
- Los comandos de las secciones existen en Termux (python, git, pytest).
- Se valida con `validar_publicacion.py` en cada pasada.

## ⚖️ Veredicto

- **Afirmable**: los comandos funcionan en este entorno.
- **Hipótesis**: que la ruta sirva a un principiante real.
- **No se sabe**: si los proyectos citados bastan; se mide con lectores reales.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan las partes de Git, pruebas y depuración.
- No se ha seguido la ruta completa en un dispositivo real.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte; cada añadido con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://python.org (documentación oficial)
- git-scm.com (documentación de Git)

---

—¿Y cómo sé que ya sé programar?
—Cuando algo que escribiste funciona y puedes explicar por qué.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el primer programa no enseña a programar; el primer error entendido sí.

---

**Nota del corte (15-dic):** novena publicación, abierta con las primeras partes; crece hasta el rango de la casa.

---

## 📇 Índice de emojis

Los emojis de esta pieza, en orden de aparición:

- 🗺️ **mapa o índice** · 1 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- ⚡ **resumen rápido** · 2 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 🐍 **Python** · 1 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 🧠 **memoria o razonamiento** · 1 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 📖 **lectura** · 1 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 🌿 **naturaleza o rama** · 1 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 🧪 **prueba o medición** · 1 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 🐞 **error o bicho** · 1 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- ❓ **pregunta** · 2 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 🔗 **enlace** · 2 vez/veces · primera vez en: Publicación 09 · Aprender a programar de verdad
- 🧾 **constancia o recibo** · 1 vez/veces · primera vez en: 🧾 Lo que se probó
- ⚖️ **veredicto** · 1 vez/veces · primera vez en: ⚖️ Veredicto
- 🕳️ **hueco declarado** · 1 vez/veces · primera vez en: 🕳️ Huecos declarados
- 🔁 **actualización o repetición** · 1 vez/veces · primera vez en: 🔁 Actualización

Este índice se genera del texto de la pieza (`anotar_emojis.py`): no se copia de otra lista.


**Nota de la versión privada (15-dic):** 1 enlace(s) se citan por nombre por no ser fuente oficial; la lista completa está en la versión pública.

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
