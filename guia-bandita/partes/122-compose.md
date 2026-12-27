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
