# La Bandita 103 · Automatizar la verificación (un espejo de estado)

*Repetir a mano cada día lo mismo no es trabajo: es castigo. Un espejo de estado automatiza lo repetible y deja lo humano para lo humano.*

---

## 1 · La idea, con Feynman

Un espejo de estado es como un vigilante que cada día anota en la libreta: «estas casas siguen en pie, estas cambiaron, esta no la pude ver». No arregla nada: informa, con fecha.

## 2 · Qué hace un espejo

1. Lee el estado de cada recurso (por API).
2. Lo compara con la última lectura.
3. Apunta los cambios (JSONL).
4. Marca lo que falló como `parcial` (sin borrar lo bueno anterior).
5. Se puede relanzar sin duplicar ni inventar cambios.

## 3 · Lo que NO hace

- No descarga el código (dice cuándo merece la pena clonarlo).
- No arregla lo que encuentra.
- No decide por ti.

## 4 · Cómo se monta (en general)

```
estado.json      ← última lectura por recurso (con fecha)
cambios.jsonl    ← una línea por cambio
espejo.py        ← lee, compara, escribe
autentico.py     ← autoprueba: sabe fallar
```

## 5 · Las trampas

- Contar un fallo de red como «sin cambios».
- Perder la fecha de lectura.
- Espejar repos ajenos sin permiso.
- Guardar secretos en el estado.

## 6 · En esta casa (medido)

- El espejo: 13 repos, 12 leídos, 1 con 404 declarado `parcial`; autoprueba de 12 comprobaciones.
- La pasada diaria: dos pasadas seguidas dieron 0 cambios (no inventa ruido).
- El workflow diario en GitHub Actions está pensado para correr sin nadie.

## 7 · Ejercicio de hoy

Piensa en una tarea repetida tuya (mirar si una app saca versión nueva) y escribe cómo la automatizarías:
1. Qué se lee: ______
2. Dónde se guarda: ______
3. Qué harías al detectar un cambio: ______
