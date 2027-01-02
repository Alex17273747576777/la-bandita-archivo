# La Bandita 168 · Memoria bajo presión: el OOM y el 137

*Por qué se cierran apps, por qué un build muere, y cómo leerlo sin culpar a la suerte.*

---

## 1 · Lo esencial, sin jerga

La RAM es la mesa de trabajo; el almacenamiento, la despensa. Cuando la mesa se llena, el camarero (Android) retira platos (apps en segundo plano). Si no cabe ni en la mesa vacía: OOM.

## 2 · Los números reales de este teléfono

- RAM total: 3,8 GB (3.871.724 kB medidos con /proc/meminfo).
- Disponible ahora: ~750 MB.
- Heap de una app: límite propio (a veces 256–512 MB).
- Código 137: proceso matado por el sistema (kill -9).

## 3 · Qué se mide

```bash
free -m
dumpsys meminfo <paquete> | head -12
grep -i oom /proc/self/status 2>/dev/null
```

## 4 · El caso medido

Un build Android con `-Xmx4096m` pidió 4 GB en un teléfono de 3,8 GB: el daemon murió. Reducido a 768 MB, el daemon de Gradle no completó igualmente (límite del sandbox). Se documenta como límite del entorno, no del proyecto.

## 5 · Cómo lo maneja un desarrollador

- Streamear en vez de cargar todo.
- Reciclar bitmaps.
- Medir el pico (meminfo) antes/después.
- Probar con el peor caso (respaldo grande).

## 6 · Las trampas

- «Tiene 8 GB, ¿por qué se cierra?» (heap por app aparte).
- Limpiadores de RAM milagro.
- Confundir almacenamiento con memoria.

## 7 · Ejercicio de hoy

```bash
free -m | head -2
```
1. Total: ______ MB 2. Disponible: ______ MB 3. ¿Cuál es tu app más pesada? ______
