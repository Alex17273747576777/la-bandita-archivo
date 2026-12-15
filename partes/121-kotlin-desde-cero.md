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

- ShinKu tiene 1.541 ficheros `.kt`; AniZen 1.306. Todo ese código usa estas cuatro ideas.
- Los nombres de paquetes importan para compatibilidad de extensiones (`eu.kanade.tachiyomi.source.*` congelado).

## 7 · Ejercicio de hoy

Escribe `fun maximo(a: Int, b: Int): Int` y pruébala desde `main` con (1,2), (5,3), (2,2). Compara con la versión de Python del día anterior: el mismo pensamiento en dos idiomas.
