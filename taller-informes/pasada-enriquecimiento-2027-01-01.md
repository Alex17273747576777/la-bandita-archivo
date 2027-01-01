# Pasada de medición para el enriquecimiento lista por lista (2027-01-01)

> Paso 9 de la misión del dueño: enriquecimiento verdadero pieza a pieza
> (pasada individual), sin notas universales. Esta acta es la **medición
> de partida** de las versiones públicas 01–27, ejecutada personalmente
> el 2027-01-01 con shell (`wc -m` + grep de encabezados `##`), sin Python
> y sin subagentes. «Faltan» significa que la subcadena buscada no aparece
> en ningún encabezado `##`: **no** afirma ausencia sin leer la pieza — en
> la pasada individual de cada una se leerá entera antes de editarla,
> porque varias usan nombres de sección distintos.

## Medición (versiones públicas)

| Pieza | Caracteres | Secciones por verificar en su pasada |
|---|---:|---|
| 01-empezar-aqui | 52.914 | Tutorial · Actualización y vigencia · Notas al pie |
| 02-aprender-y-construir | 52.688 | Tutorial · Actualización y vigencia · Notas al pie |
| 03-ecosistema-open-source | 51.322 | Tutorial · Actualización y vigencia · Notas al pie |
| 04-ayudar-y-entender | 51.459 | Tutorial · Actualización y vigencia · Notas al pie |
| 05-fundamentos | 52.363 | Tutorial · Actualización y vigencia · Notas al pie |
| 06-canserbero | 78.825 | Tutorial · Actualización y vigencia · Notas al pie |
| 07-shizuku-omnishizuku | 50.764 | Tutorial · Actualización y vigencia · Notas al pie |
| 08-datos-y-verdad | 51.596 | Tutorial · Actualización y vigencia · Notas al pie |
| 09-aprender-a-programar | 51.729 | Tutorial · Actualización y vigencia · Notas al pie |
| 10-el-taller-de-la-casa | 51.773 | Tutorial · Actualización y vigencia · Notas al pie |
| 11-sistemas-y-hardware | 51.752 | Tutorial · Actualización y vigencia · Notas al pie |
| 12-tu-biblioteca | 51.844 | Tutorial · Actualización y vigencia · Notas al pie |
| 13-extensiones-y-fuentes | 53.381 | Tutorial · Actualización y vigencia · Notas al pie |
| 15-grabar-llamadas | 50.343 | Tutorial · Actualización y vigencia · Notas al pie |
| 16-verificacion-de-desarrolladores | 50.296 | Tutorial · Actualización y vigencia · Notas al pie |
| 17-shinku-anizen-y-nox | 81.448 | Notas al pie |
| 18-computadora-de-bolsillo-… | 53.893 | Tutorial · Notas al pie |
| 19-audio-personal-android | 53.972 | Tutorial · Notas al pie |
| 20-procedencia-paquetes-android | 54.976 | Tutorial · Notas al pie |
| 21-respaldo-bovedas-y-archivos-android | 76.406 | Tutorial |
| 22-genealogia-lectores-… | 78.858 | Tutorial |
| 23-anizen-video-cadena-forks-mihon | 76.780 | Notas al pie |
| 24-shinku-tachiyomisy-komikku-… | 80.618 | Notas al pie |
| 25-censo-project-nox-espanol | 26.785 | Anexo de censo (no pieza con molde; excepción declarada) |
| 25-extensiones-… (pública) | 79.840 | Ninguna |
| 26-biblioteca-propia-… (pública) | 51.620 | Ninguna |
| 27-hikari-… (pública, tras enriquecer) | 33.223 | Ninguna de molde; bajo banda declarado en su PRIVADA |

Todas las piezas públicas están dentro de la banda 50k–84k salvo la 27
(33.223, declarada) y el anexo de censo de la 25 (26.785, no es pieza).

## Orden de trabajo (pasada individual, sin masa)

1. **P0 — Pieza 27 cerrada** en sus tres variantes (pública enriquecida;
   META sin enlaces ≤48k; PRIVADA con apéndice de trazabilidad), commits
   `825f14292`, `f6ae5dfae` y el de esta pasada.
2. **P1 — Nombres de sección en 01–16 y 18–22:** leer cada pieza y
   comprobar si su tutorial/actualización existen con otro nombre antes
   de tocar nada; donde falten de verdad, añadirlos con contenido propio
   del tema de esa pieza (su procedimiento real, su vigencia fechada).
3. **P2 — Notas al pie donde falten:** escribirlas desde el método ya
   declarado en cada pieza (su «lo que se probó» y sus huecos), fechadas;
   nunca una nota genérica copiada de otra pieza.
4. **P3 — Variantes:** al tocar una pieza, revisar también sus variantes
   META/PRIVADA con su convención (META sin enlaces; PRIVADA con
   trazabilidad), en el mismo commit individual de la pieza.

Regla de ejecución de esta pasada (la contraria al desastre anterior):
una pieza por vez, medición antes/después en la propia pieza, **grep de
verificación después de editar**, commit individual y push verificado.
Si una pieza ya cumple, se deja constancia en su acta y no se toca.
