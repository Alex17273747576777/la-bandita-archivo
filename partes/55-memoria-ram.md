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
