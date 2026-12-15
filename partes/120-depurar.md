# La Bandita 120 · Depurar: de síntoma a causa

*El error no es el problema: es la pista. Depurar es seguir la pista hasta la causa, y luego arreglar la causa, no el mensaje.*

---

## 1 · La idea, con Feynman

Depurar es como un detective: hay un síntoma (la app se cierra), sospechosos (las líneas de código), y una escena (el log). No se condena al primer sospechoso: se comprueba.

## 2 · El método en 5 pasos

1. **Reproduce**: si no puedes reproducirlo, no puedes arreglarlo (anota los pasos).
2. **Aísla**: ¿con qué dato falla? ¿con qué versión? ¿solo con esto?
3. **Lee el error**: la primera línea del stack, no la última.
4. **Hipótesis y una prueba**: propone una causa y compruébala con una medida (un print, una prueba, un log).
5. **Arregla y verifica**: corrige la causa, prueba el caso que fallaba y el resto.

## 3 · El ejemplo medido de la casa

Flutter «se colgaba»: 4 intentos sin pasar de «Building flutter tool».
- Aislar: ¿era la red? No (la caché estaba completa).
- Leer: el log no avanzaba, pero había procesos Java con CPU subiendo.
- Hipótesis: contención del candado (`lockfile`) por intentos previos.
- Prueba: sin otros procesos, `flutter --version` en **2,9 s**.
- Arreglo: no lanzar en paralelo; verificar con `time`.
- La causa no era el mensaje («colgado»): era el candado.

## 4 · Las trampas

- Arreglar el síntoma (quitar el mensaje de error, no la causa).
- Cambiar cinco cosas a la vez (no sabes qué funcionó).
- No anotar lo que se probó (se repite).
- Confiar en «debería funcionar» (se mide).
- Culpar al teléfono antes de mirar el código.

## 5 · El registro de depuración

```
Síntoma:   ...
Repro:     ...
Probé:     ... → resultado
Hipótesis: ...
Prueba:    ...
Causa:     ...
Arreglo:   ...
```

## 6 · En esta casa (medido)

- El «sin EXIT» de la toolchain: se relanzó 5 veces; al final EXIT=0. La causa no era el código: era el entorno que terminaba el proceso; el arreglo fue `setsid`.
- El 137 del build: OOM medido con `dmesg`, no supuesto.

## 7 · Ejercicio de hoy

Rompiste el `maximo(a,b)` del día anterior? Reproduce, aísla, lee, hipótesis, prueba, arregla, verifica. Rellena el registro de la sección 5.
