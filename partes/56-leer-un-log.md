# La Bandita 56 · Cómo leer un log sin ser programador

*Un log es el diario de la app: lo que hizo, lo que falló y por qué. No hace falta programar para leer lo importante.*

---

## 1 · La idea, con Feynman

Un log es como la caja negra de un avión: no explica el accidente, pero dice lo que pasó justo antes.
Tú buscas: la hora, el último error antes del fallo y la palabra clave (exception, error, failed).

---

## 2 · Dónde están los logs

- En la app: Ajustes → Diagnóstico / Acerca de → enviar logs.
- En Android: `adb logcat`.
- En el taller: ficheros `*.log` (los de la toolchain, de Gradle…).

## 3 · Lo que se lee (y lo que no)

Primero el **primer** error, no el último: los demás suelen ser consecuencias.

Palabras que importan:
- `Exception` / `Error` / `FATAL`: algo se rompió.
- `Caused by`: la causa real, debajo.
- `OutOfMemoryError`: memoria (parte 55).
- `timeout` / `refused`: red.
- `404` / `403` / `500`: HTTP (parte 51).
- `W/`: aviso, no siempre grave.
- `I/`: información.

## 4 · Un log leído, de verdad

```
E/AndroidRuntime: FATAL EXCEPTION: main
  Process: app.anizen, PID: 12345
  java.lang.OutOfMemoryError: Failed to allocate ...
    at ProtobufDecoder.populateCache(...)
Caused by: ... tamaño del archivo ...
```

Lectura:
1. `FATAL` → la app murió.
2. `OutOfMemoryError` → por memoria.
3. `populateCache` → dónde.
4. La línea `Caused by`/el tamaño → con qué (un respaldo grande).
Conclusión sin ser programador: «se cerró por memoria al cargar un respaldo grande, en la función que lo mete en caché».

## 5 · Las trampas

- **Copiar 2.000 líneas al issue**: se pega el trozo relevante, con la primera y la última línea del error.
- **Ocultar el log**: sin él, el mantenedor adivina.
- **Pegar datos personales en el log**: se limpian (rutas, correos, tokens).
- **Creer el último error**: casi siempre es la consecuencia del primero.

## 6 · En esta casa (medido)

- El «sin EXIT» de la toolchain: el log sin cambios desde las 15:24 fue la evidencia de que el proceso había muerto.
- El build de Gradle: «Not enough memory to run compilation» en `:app:compileDevDebugKotlin` fue el muro medido.
- El 137 del proceso java: el OOM killer lo mató (dmesg lo confirma 4 veces).

## 7 · Ejercicio de hoy

Abre el log más reciente de cualquier app del taller y busca:
1. La palabra `error` más antigua: ______
2. `Caused by` debajo: ______
3. Qué conclusión sacas en una frase: ______

Con esas tres líneas ya haces lo que hace un programador experto: no adivinar, leer.
