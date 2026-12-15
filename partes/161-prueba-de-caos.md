# La Bandita 161 · La prueba de caos: matar el proceso a mitad

*Vigésima segunda herramienta. «Aguanta fallos» es una esperanza hasta que se prueba: se lanza el proceso y se mata con `kill -9` en mitad. Si el estado sigue válido, se puede declarar.*

---

## 1 · La idea, con Feynman

Es el simulacro de incendio: no esperas al incendio real para saber si las salidas funcionan; las pruebas con humo de mentira. La prueba de caos hace lo mismo con un proceso: lo mata a propósito y mira qué queda.

## 2 · Qué debe aguantar

- El JSON de estado sigue siendo válido (`jq` lo lee).
- No hay registros duplicados.
- Lo ya leído no se pierde.
- Al relanzar, continúa (no empieza de cero).

## 3 · Cómo se hace

```bash
python3 espejo.py actualizar &
PID=$!
sleep 3
kill -9 $PID
jq . estado.json && echo "estado válido tras la muerte"
```
Y se repite tres veces seguidas: la tercera es la que de verdad prueba.

## 4 · Las trampas

- Escribir el estado sin protegerlo (a medias → JSON roto).
- Matar antes de que escriba (no prueba nada).
- Matar después de que acabe (tampoco).

## 5 · En esta casa (medido)

- El estado se escribe al final de la pasada y las líneas del historial son JSONL: una línea corrupta no rompe el resto (comprobado en la sonda).
- Los procesos largos se relanzan idempotentes: la toolchain terminó EXIT=0 tras 5 intentos.

## 6 · Ejercicio de hoy

Haz tu prueba de caos con un comando que escriba un fichero: mata el proceso a mitad y comprueba si el fichero queda válido.
1. Comando: ______ 2. Quedó: válido / roto 3. Cómo lo arreglarías: ______
