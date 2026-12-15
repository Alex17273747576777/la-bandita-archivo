# La Bandita 180 · SoC, CPU, GPU, NPU: el hardware en palabras

*Cuando lees «Snapdragon», «Helio», «Tensor»: qué es cada sigla y por qué importa para lo que haces (no para lo que te venden).

---

## 1 · Las piezas

- **SoC** (System on Chip): el cerebro completo en un chip: CPU + GPU + memoria + módem + cámara… Casi todo.
- **CPU**: los núcleos que ejecutan el código (4, 6, 8…), unos potentes y otros económicos.
- **GPU**: dibuja la pantalla y procesa imágenes en paralelo.
- **NPU**: acelerador de IA (si lo tiene).
- **RAM**: la memoria de trabajo (aparte o dentro del SoC, según).
- **UFS/eMMC**: el almacenamiento.

## 2 · Lo que se lee en Ajustes

`getprop ro.soc.manufacturer`, `ro.soc.model`, `ro.product.cpu.abi` (`arm64-v8a`), `ro.board.platform`.

Eso dice qué hay de verdad, mejor que la caja del teléfono.

## 3 · Qué importa para ti

- **Compatibilidad**: arm64-v8a (casi todo), x86_64 (emuladores).
- **Memoria**: el límite del heap por app importa más que los GB totales.
- **GPU**: para juegos pesados y shaders (Anime4K).
- **CPU**: para compilar y emular.

## 4 · Las trampas

- Comparar por número de núcleos (no dice la velocidad).
- GHz como única medida.
- «IA» en la caja sin NPU real.
- Creer que más RAM = más rápido si el sistema no la gestiona.

## 5 · En esta casa (medido)

- `uname -m` → aarch64; `getprop ro.product.cpu.abi` → arm64-v8a.
- Los binarios oficiales del SDK son x86-64 y no ejecutan aquí (medido con `file`).

## 6 · Ejercicio de hoy

```bash
getprop ro.soc.manufacturer; getprop ro.soc.model; getprop ro.product.cpu.abi; uname -m
```
1. SoC: ______ 2. ABI: ______ 3. Arquitectura: ______
