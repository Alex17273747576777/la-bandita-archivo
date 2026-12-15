# La Bandita 191 · Antes y después de un apagón (checklist)

*Los apagones son frecuentes en esta casa. El trabajo no se pierde si se prepara antes y se reanuda después, en tres minutos.*

---

## 1 · Antes (30 segundos)

- Guarda lo abierto (los editores pierden lo no guardado).
- Los trabajos largos: dejarlos en ficheros, no en memoria (logs, salidas).
- Si un proceso debe sobrevivir: `setsid nohup ... &` y que escriba en disco.

## 2 · Después (3 minutos)

1. Comprobar carga: `uptime` (¿se reinició?).
2. Comprobar procesos: `ps -ef | grep ...` (lo que corriendo quedó).
3. Comprobar temporales: `ls $TMPDIR` y `/var/tmp` (a veces se borran).
4. `bash herramientas/retomar.sh` (entorno + publicaciones en paralelo + checkpoint).
5. Relanzar lo pendiente (idempotente: apt, espejo, descargas).
6. Leer el log del último trabajo: ¿terminó? ¿EXIT?

## 3 · La regla de oro

Si no está en disco, no existe. Todo lo importante: fichero, commit o push.

## 4 · En esta casa (medido)

- La toolchain apt se interrumpió 5 veces sin EXIT; al final, con `setsid`, EXIT=0.
- `retomar.sh` valida el entorno y las publicaciones en paralelo y deja `~/.taller-checkpoint.json`.
- Un clon de la-bandita se truncó por timeout y se detectó por tamaño: el apagón de la red también cuenta.

## 5 · Ejercicio de hoy

Escribe tu propio checklist de apagón en tres líneas:
1. Antes: ______
2. Al volver: ______
3. Lo que nunca se hace: ______

## 6 · El apagón largo (horas)

Si vuelves después de horas, el orden cambia un poco:

1. **No relances todo a la vez**: primero el entorno (`retomar.sh`), después una tarea.
2. **Comprueba la caché**: las descargas a medias se reanudan con `-C -` (curl) o se rehacen (si no lo soportan).
3. **Lee el log del último trabajo** antes de relanzarlo: puede haber terminado justo antes del corte.
4. **Borra lo que quedó a medias** si no es reanudable (un zip truncado es peor que ninguno).
5. **Anota en la bitácora** qué se interrumpió y qué se relanzó: la próxima sesión lo agradecerá.

La regla que resume todo: idempotente siempre que se pueda; y si no se puede, verificar antes de repetir.

## 7 · El apagón de la red (no de la luz)

No es solo la electricidad: la red también se cae. Cuando `git`, `gh` o una descarga fallen con «reset», «timeout» o «busy», aplica lo mismo: no es tu culpa, se reintenta con calma, se declara el intento y se comprueba con una llamada pequeña (`gh api rate_limit`) antes de relanzar lo grande. La paciencia con reintento medido es la que acabó con la toolchain en EXIT=0 tras cinco intentos; la que se rinde al primero no llega nunca.

Y una última: si al volver algo no cuadra y no sabes por qué, no toques nada todavía. Mide primero (parte 172), y el apagón dejará de dar miedo: será solo otra cosa que se comprueba.

Con eso, un apagón se vuelve un trámite: guardar, volver, medir, relanzar.

Ese es el método, y el resto es práctica.
