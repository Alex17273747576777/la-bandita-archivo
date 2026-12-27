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
