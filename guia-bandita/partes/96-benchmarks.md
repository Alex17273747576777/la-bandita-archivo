# La Bandita 96 · Benchmarks: cuándo un número no vale nada

*«X es 3× más rápido»: la frase más repetida y la más difícil de comprobar. Esta parte enseña qué tiene que declarar un benchmark para valer.*

---

## 1 · La idea, con Feynman

Un benchmark es una báscula para comparar: pesa dos cosas con la misma balanza. Si una se pesa en la de la farmacia y otra en la del mercado, la comparación es un cuento.

## 2 · Lo que todo benchmark honesto declara

1. **Qué se mide** (tiempo de arranque, memoria, latencia de página…).
2. **El aparato** (modelo, RAM, versión de Android).
3. **La versión de cada app** (la misma que se compara).
4. **El escenario** (con biblioteca vacía o con 40.000 entradas; en frío o en caliente).
5. **El método** (cuántas repeticiones, cómo se toma el tiempo).
6. **Los números en bruto**, no solo el porcentaje.
7. **Qué no cubre**.

Con los siete, se puede repetir. Con cinco, es publicidad.

## 3 · Las trampas clásicas

- **Primera ejecución** (JIT, caché fría): siempre más lenta; se descarta o se declara.
- **Teléfono caliente**: el rendimiento baja; el thermal throttling existe.
- **Otra app en segundo plano**: contamina la medida.
- **Un solo intento**: la varianza manda; mínimo 3, mejor 5.
- **Escenario elegido a favor**: medir con 10 entradas cuando la queja es con 40.000.
- **El X20 prometido sin escenario**: sin aparato, versión y escenario, no es un dato.

## 4 · Los tres estados de una medida

- **Medido**: salió un número con el método declarado.
- **Estimado**: se razona pero no se ejecutó → se dice.
- **No medido**: no se probó → no se afirma.

La casa no publica X6–X20 del motor de ShinKu: está abierto el issue #75 con 9 puntos y cómo medirlos, porque aquí no se puede compilar (daemon de Gradle sin arrancar por RAM). Esa es la respuesta honesta.

## 5 · Cómo leer un benchmark ajeno

1. Busca el aparato y la versión.
2. Mira qué se midió exactamente.
3. ¿El escenario es el tuyo?
4. ¿El número bruto está o solo el porcentaje?
5. ¿Lo repitió alguien?

## 6 · En esta casa (medido)

- Gradle: `gradlew --version` funciona; el daemon no arranca con 3,8 GB de RAM. Medido varias veces, declarado como límite.
- El espejo: 13 repos en ~20 s con la cuota calculada (no estimada) en el COMO-SE-PROGRAMA.
- Flutter: 2,9 s medidos con `time` cuando se dejó de competir por el candado.

## 7 · Ejercicio de hoy

Coge un «X es más rápido» de un video:
1. Aparato: ______ 2. Versión: ______ 3. Escenario: ______
4. Número bruto: ______ 5. ¿Lo repetirías? ______
Veredicto: dato / adorno.
