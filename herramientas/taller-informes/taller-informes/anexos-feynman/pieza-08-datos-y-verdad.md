# Anexo Feynman · 08-datos-y-verdad

**Fecha de lectura y verificación:** 2026-12-31. **Lector:** quien publique, revise o reutilice estas piezas; utilidad: entender el propósito y los límites sin alterar el texto validado.

## En palabras simples

Enseña a medir, comparar, citar y comunicar datos sin ocultar incertidumbre, sesgos, unidades o cambios temporales. Este anexo explica el conjunto de tres variantes: pública, `-PRIVADA` y `-META`; las diferencias de canal no convierten una afirmación en evidencia por sí solas.

## Ejemplo

Comparar dos compras requiere mismo tamaño y unidad; si una etiqueta usa gramos y otra porciones, la cifra sola engaña.

## Principio universal y condiciones

Primero se identifica la necesidad concreta y se comprueban fuente, contexto y límites; después se generaliza. Esto sirve cuando las evidencias están disponibles y la situación se parece al caso explicado. Deja de bastar si cambian las versiones, jurisdicción, población o condiciones relevantes: entonces se verifica de nuevo. **Problema convertido en lección:** no inferir más de lo que el texto y su fuente permiten.

## Lo que aún no sé / preguntas

Una medición solo responde a su método y población; correlación, promedio o cifra redondeada no prueban por sí mismos una causa. Pregunta siguiente: ¿Puede otra persona repetir el cálculo con los datos y el método citados? Ninguna duda aquí se presenta como hecho resuelto.

## Verificado así

- Fuente pública medida: `publicaciones/08-datos-y-verdad.md`. Conteo propio: **24** encabezados que coinciden con `^# La Bandita (\d+) · (.+)$`; ejemplos de IDs y líneas: 92 (L29), 93 (L84), 94 (L140), 95 (L191), 96 (L251), 97 (L313) y 18 más. Conteo reproducible el 2026-12-31 con `python3` leyendo cada `.md` público, excluyendo nombres terminados en `-PRIVADA.md` o `-META.md` y contando coincidencias multilinea con esa expresión regular.
- Variantes revisadas: `publicaciones/08-datos-y-verdad.md` = 24, `publicaciones/08-datos-y-verdad-PRIVADA.md` = 24, `publicaciones/08-datos-y-verdad-META.md` = 22 encabezados con el mismo patrón (conteo propio, 2026-12-31). Comando: `python3` + `re.findall(r'^# La Bandita (\d+) · (.+)$', texto, re.M)` por archivo; el resultado deja visible que algunas META son versiones resumidas y no se presume igualdad de contenido. El estado VERDE de Fase 1 está documentado globalmente para 17 piezas/51 archivos en `taller-informes/fusionadas-fase3-2026-12-31.md:5-8` y `taller-informes/reuniones-fase4-completas-2026-12-31.md:6-11`; esos registros advierten que no individualizan aquí cada resultado por validador. Fase 1: commits `770d135` y `f0b992a` (corte 2026-12-31; véase historial Git), con la corrección de `06-META` descrita en el commit `770d135`.
- Se contrastó el archivo y sus encabezados con la pieza/variantes del checkout actual; conteo no tomado de memoria. Relectura requerida si cambian los originales o antes de republicar datos temporales.

## Principio extraído

La claridad sirve cuando permite actuar con evidencia, no cuando borra incertidumbre. Aplicarlo exige conservar contexto, fecha y condiciones; si falta la fuente, declarar el hueco y no suplirlo con una analogía.
