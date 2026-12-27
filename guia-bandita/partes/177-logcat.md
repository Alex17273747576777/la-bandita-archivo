# La Bandita 177 · Logcat para humanos: tres comandos y cuatro errores

*El registro del sistema es la caja negra del teléfono. No hay que ser programador para leer lo importante: hay que saber filtrar.*

---

## 1 · Tres comandos

```bash
adb logcat -d | tail -100                    # lo último, una vez
adb logcat -d *:E | tail -50                 # solo errores
adb logcat -d -s AndroidRuntime:E            # crashes de apps
```

- `-d`: volcar y salir (no quedarse en vivo).
- `*:E`: solo nivel Error.
- `-s TAG`: filtrar por etiqueta.

## 2 · Los cuatro errores que más verás

1. **FATAL EXCEPTION** (AndroidRuntime): la app murió. Debajo: el tipo y la línea.
2. **OutOfMemoryError**: memoria (parte 168).
3. **ANR** (Application Not Responding): el hilo principal tardó más de 5 s.
4. **Low Memory Killer / killed**: el sistema mató la app. Busca `kill` o el pid.

## 3 · Cómo leer un bloque

```
E/AndroidRuntime: FATAL EXCEPTION: main
  Process: app.anizen, PID: 12345
  java.lang.IllegalStateException: ...
    at eu.kanade.x.y(Z.kt:42)
```

- La primera línea: qué app y tipo.
- `Caused by`: la causa real.
- `at …`: la línea. La primera de TU app (no androidx.*) es la pista.

## 4 · Las trampas

- Buscar en 100.000 líneas sin filtro.
- Pegar todo el log en un issue (pega las 10 relevantes).
- Datos personales en el log (límpialo).
- Confundir warnings con errores.

## 5 · En esta casa (medido)

- El OOM del respaldo se vio en el trace: `ProtobufDecoder.populateCache`.
- El 137 del build no tiene trace: se vio en `dmesg` (oom-kill).
- El daemon de Gradle: 2 procesos java + CPU subiendo → trabajaba, no colgaba.

## 6 · Ejercicio de hoy

```bash
adb logcat -d *:E | tail -20
```
1. ¿Cuántos errores? ______ 2. ¿De qué app? ______ 3. ¿El primero o el último es la causa? ______

## 7 · Filtros que valen (y por qué)

- Por proceso: `adb logcat -d --pid=$(pidof app.anizen)` — todo lo de esa app y nada del resto.
- Por tiempo: `adb logcat -d -T '12-15 10:00:00.000'` — desde una hora, para un fallo de esa hora.
- Por crash: `adb logcat -d -b crash` — el búfer de crashes del sistema.
- Por gravedad: `*:E` errores · `*:W` avisos · `*:F` fatales.

La regla del filtro: empieza ancho (todo), luego estrecha (una app, una hora, un nivel). Al revés te pierdes justo la causa por no saber filtrar.

## 8 · El log sin adb (en el propio teléfono)

- Ajustes → Sistema → Informe de errores / Registro de depuración (cada fabricante lo llama distinto).
- En las apps: Ajustes → Diagnóstico → compartir logs (es lo que los issues piden).
- En Termux: `logcat` si el paquete lo permite, o `dumpsys` para ver el estado de un servicio.
- Y la regla que casi nadie cumple: **leer el log ANTES de reinstalar**. Reinstalar borra la pista y el fallo vuelve sin su causa.

Con esto ya sabes: filtrar, leer el bloque, encontrar la línea y distinguir el error del aviso. El log deja de dar miedo y empieza a dar respuestas.

## 9 · Resumen en una línea

Filtra por app, por hora o por nivel; lee el primer error y su «Caused by»; y no reinstales antes de leerlo, porque el log es la única caja negra que tienes y la tiras al reinstalar. Y si vas a reportar: pega el bloque (10 líneas), tu versión de la app y de Android, y los pasos exactos; con eso el mantenedor puede reproducirlo sin adivinar nada.

Y siempre con la fecha del corte al lado.
