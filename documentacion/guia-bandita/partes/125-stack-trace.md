# La Bandita 125 · Leer un stack trace (el error completo, de arriba abajo)

*Un «se ha detenido la app» con su trace es una carta con remitente: dice la línea exacta. Casi todo el mundo se queda en la primera línea; aquí se lee entera.*

---

## 1 · La idea, con Feynman

Un stack trace es la lista de llamadas que llevaron al fallo, como las muñecas rusas abiertas: la de fuera llamó a la de dentro, y así hasta la que se rompió.
Se lee de abajo arriba para la causa y de arriba abajo para el síntoma.

## 2 · La anatomía

```
FATAL EXCEPTION: main
Process: app.anizen, PID: 12345
java.lang.OutOfMemoryError: Failed to allocate...
    at a.b.c.ProtobufDecoder.populateCache(...)   ← donde explotó
    at a.b.c.BackupDecoder.decode(...)            ← quien la llamó
    at a.b.c.RestoreScreenModel.validate(...)     ← y quien a ese
Caused by: java.lang.X ...
    at ...
```

- **FATAL**: la app murió.
- **Process/PID**: quién.
- **El tipo de error**: `OutOfMemoryError`, `NullPointerException`, `FileNotFoundException`...
- **`at ...`**: la pila (el más interno arriba).
- **`Caused by`**: la causa real, a veces más abajo.

## 3 · Cómo se lee

1. La excepción (primera línea): qué tipo.
2. La primera `at` que sea TU código (o de la app), no del sistema.
3. ¿Qué había ahí? ¿null? ¿memoria? ¿fichero?
4. Busca `Caused by` si existe.
5. Anota: fichero, línea, causa probable.

## 4 · Los errores típicos y su causa

| Error | Suele significar |
|---|---|
| NullPointerException | algo no existía (null) |
| OutOfMemoryError | memoria (parte 55) |
| FileNotFoundException | ruta/permiso (parte 60) |
| NetworkOnMainThread | trabajo de red en el hilo principal |
| ANR | el hilo principal tardó >5 s |
| ClassNotFoundException | falta la clase/extension |

## 5 · Las trampas

- Leer solo la última línea (es la consecuencia).
- Copiar 500 líneas al issue (pega las 10 relevantes).
- Ocultar el trace (sin él, se adivina).
- Pegar datos personales del trace (rutas con tu nombre).

## 6 · En esta casa (medido)

- El OOM al restaurar: `populateCache` en el trace fue la pista que llevó a la carga completa en memoria.
- El 137 del build: sin trace, pero con `dmesg` (el OOM killer lo mató).

## 7 · Ejercicio de hoy

Busca un trace en un issue que leas y anota:
1. Tipo de error: ______
2. La primera línea de la app (no del sistema): ______
3. Causa probable: ______
