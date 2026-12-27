# La Bandita 94 · Fechas y zonas horarias (y por qué se pierde la medianoche)

*Toda cifra tiene fecha y toda fecha tiene hora. Sin hora y sin zona, «hoy» es un dato que se rompe a medianoche.*

---

## 1 · La idea, con Feynman

Una fecha es una dirección: día, mes, año… y dónde estabas cuando lo dijiste. «El 15 a las 23:00» en Santo Domingo es «el 16 a las 04:00» en Madrid: el mismo momento, dos días distintos.

## 2 · Los tres formatos que se confunden

- **2026-12-15** (ISO): año-mes-día. Sin ambigüedad: el mejor.
- **15/12/2026** (día/mes): en EE. UU. sería 12/15/2026: misma cosa escrita al revés.
- **15-dic** (corto): sin año, sirve en notas recientes.

Regla: en un documento serio, ISO o fecha larga («15 de diciembre de 2026»). Nunca «12/15» a secas.

## 3 · Las zonas horarias

- UTC: referencia mundial.
- AST (Santo Domingo): UTC-4.
- Un commit a las 23:30 AST es del día siguiente en UTC (03:30Z).

Por eso los logs y los commits usan UTC, y las notas humanas usan la hora local con su nombre.

## 4 · Las trampas reales

- Un sello de archivo que dice «13-dic» cuando el trabajo se hizo el «14-dic» porque se guardó en UTC.
- Un reporte «de hoy» que es de ayer en otra zona.
- Un deadline «el 15» sin hora: ¿antes de cenar de quién?
- Un commit a medianoche que cae en otro día.

## 5 · En esta casa (medido)

- El archivo usa `fecha_casa` (Santo Domingo) para fechar sus documentos, y UTC para los logs de procesos.
- La verificación de hoy: `date -u` dio 2026-12-15T10:30Z (martes 15, 06:30 en Santo Domingo) cuando el dueño escribió «ya amaneció»: la diferencia de 4 horas es exactamente la zona.
- Un dato con dos fechas de muerte (la 06): se declaran las dos, no se elige una.

## 6 · Regla de la casa

Toda nota lleva fecha: `(14-dic)` o `2026-12-15`. Toda medición lleva hora si la fecha puede cambiar a medianoche: `2026-12-15T10:30Z`.

## 7 · Ejercicio de hoy

1. La hora de tu teléfono ahora: ______
2. En UTC: ______ (resta 4 si es AST)
3. Si un commit dice 2026-12-16T02:00Z, ¿qué día fue en tu casa? ______
