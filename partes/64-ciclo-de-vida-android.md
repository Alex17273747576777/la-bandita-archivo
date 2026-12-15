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
