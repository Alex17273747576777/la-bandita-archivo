# La Bandita 150 · El contador de herramientas: una cifra que sale de un archivo

*Undécima herramienta. El caso 31/33/84: tres números para lo mismo. La solución no fue discutir: fue un contador que define la regla y cuenta.*

---

## 1 · El problema

- `docs/CODIGO.md` decía 31 herramientas (3-nov).
- README/ARQUITECTURA decían 33.
- `tools/` tenía 84 ficheros `.py` (26.190 líneas).

Tres números reales de tres formas de contar.

## 2 · La regla declarada

> Una herramienta es un `.py` con bloque `if __name__ == "__main__"`. Lo demás son módulos que ella usa.

Medido: 81 programas + 3 módulos = 84 ficheros (82 con el contador).

## 3 · La herramienta

`contar_herramientas.py`: cuenta, lista y (con `--json`) exporta. La cifra publicada es la que devuelve el comando, no la de la memoria.

## 4 · Su prueba que muerde

Un árbol sintético: si un fichero pierde su `__main__`, deja de contarse. La prueba distingue el caso.

## 5 · La lección

Antes de corregir una cifra, define qué se cuenta. Y que lo cuente un programa, con su prueba: así el número de mañana no depende de la memoria de nadie.

## 6 · Ejercicio de hoy

Define y cuenta algo tuyo (por ejemplo, «cuántos libros he leído»):
1. Regla: ______
2. Comando o forma de contar: ______
3. Resultado: ______
