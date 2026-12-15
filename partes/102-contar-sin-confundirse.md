# La Bandita 102 · Contar sin confundirse

*Contar parece lo más fácil del mundo y es donde más errores se cometen: contar ficheros, URLs, líneas, repos. Esta parte da el método.*

---

## 1 · La idea, con Feynman

Contar es como contar ovejas con la puerta abierta: si no defines qué es una oveja (¿los corderos cuentan?), el número no significa nada.

## 2 · Primero define qué cuentas

- Herramientas = ¿ficheros `.py`? ¿programas con `__main__`? ¿los 3 módulos?
- URLs = ¿las que están dentro de bloques de código cuentan?

Sin la definición antes, cada documento cuenta una cosa distinta (y pasó: 31, 33, 84).

## 3 · Luego el comando, no el ojo

```bash
find . -type f | wc -l                       # ficheros
find . -name '*.py' | wc -l                  # de un tipo
grep -c '^pattern' fichero                   # líneas que casan
grep -rl 'texto' . | wc -l                   # ficheros que lo contienen
grep -ohE 'https?://[^ )"<>]+' f.md | sed 's/[.,;:`]*$//' | sort -u | wc -l   # URLs únicas
```

El último es el que me enseñó la lección: sin `sort -u` se cuentan repetidas; sin el `sed`, la puntuación pegada rompe la URL y da 404 falsos.

## 4 · Las trampas medidas en esta casa

- 31 vs 33 vs 84: tres formas de contar lo mismo.
- 82 URLs contadas, 34 «muertas»: eran URLs con un backtick pegado. Corregido: 41/41 vivas.
- 90 issues al censar, 87 al volver a contar: cambian mientras trabajas; se fecha el conteo.
- «+26 llamadas» que eran 74.

## 5 · La regla del conteo

1. Define qué cuentas.
2. Usa el comando.
3. Fecha el número.
4. Si otro número discrepa, busca cuál es la diferencia antes de decidir cuál es el bueno.

## 6 · Ejercicio de hoy

Cuenta los enlaces de una web que te guste con el comando de la sección 3 y compáralo con lo que diga la página. La diferencia es la lección.
