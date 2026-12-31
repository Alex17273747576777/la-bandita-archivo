# Cotejo de restauraciones · Fase 2, lote 3

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`. HEAD inicial `94a2fed74d444e05aa57de7c01c7c40273c776f6`; `git ls-remote` de `origin` (GitHub) y `gitlab` confirma el mismo hash para `refs/heads/fork/14-brujula`. El commit de esta tarea es local, sin push.

## Método y alcance

Se enumeraron los ficheros existentes `partes/37-*.md` a `partes/48-*.md` y se leyó cada fuente completa. Para cada una se cotejó el encabezado literal y el texto/estructura con el bloque correspondiente en las variantes pública, privada y META de `publicaciones/04-ayudar-y-entender`. Un cotejo por líneas no vacías arroja cobertura exacta del 100 % en diez unidades; las unidades 41 y 44 tienen una sola línea modificada cada una y el resto del bloque está presente. También se revisó la pieza pública completa y se confirmó que `publicaciones/` no tiene cambios.

Hay un desajuste entre el plan y el estado real del archivo: `00-LISTA-01-120.md` aún etiqueta el bloque planeado 37–48 como juegos y entretenimiento, pero los doce ficheros actuales `partes/37–48` son de comunidad, ayuda y contribución, y corresponden uno a uno con las secciones ya publicadas en la pieza 04. El contenido de juegos y medios planeado sí se encuentra en vigentes: emulación y ROMs en `publicaciones/01-empezar-aqui.md`, formatos y biblioteca local en `publicaciones/12-tu-biblioteca.md`, entre otras secciones. No se interpretó el número del plan como prueba de identidad con los ficheros reales.

Como las doce unidades tienen cobertura vigente verificable, no se redactaron restauraciones ni se incorporaron datos perecederos nuevos. Por ello no se hizo una búsqueda web de versiones/compatibilidad ni se ejecutó `validar_publicacion.py`: no hay borradores a validar. No se cita ni se enlaza ninguna fuente de ROMs o descargas. El enfoque legal vigente de uso de emuladores y ROMs libres o propias permanece intacto.

## Clasificación unidad por unidad

| Unidad fuente | Clasificación | Evidencia en publicación vigente |
|---|---|---|
| `partes/37-ayudar-sin-condescendencia.md` | YA CUBIERTO | `publicaciones/04-ayudar-y-entender.md`, encabezado literal «La Bandita 37 · Ayudar a otros sin ser condescendiente»; texto de la unidad coincidente. |
| `partes/38-no-lo-reproduzco.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 38 · Cuando te dicen “no lo reproduzco”»; texto coincidente. |
| `partes/39-cerrar-con-evidencia.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 39 · Cómo se cierra un issue con evidencia»; texto coincidente. |
| `partes/40-que-es-un-pr.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 40 · Qué es un PR y cuándo NO enviarlo»; texto coincidente. |
| `partes/41-ensenar-con-guias.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 41 · Enseñar a la comunidad con guías»; todas las secciones están presentes. La regla de longitud fue actualizada al corte vigente y se añadió separador final. |
| `partes/42-documentar-un-arreglo.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 42 · Cómo se documenta un arreglo»; texto coincidente. |
| `partes/43-tono-con-mantenedores.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 43 · El tono correcto con un mantenedor ocupado»; texto coincidente. |
| `partes/44-mantenedor-no-responde.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 44 · Cuando el mantenedor no responde: qué hacer y qué no»; las secciones están presentes. El conteo de 87 issues se conserva como censo del 14-dic y se declara que no fue repetido el 31-dic; se añadió separador final. |
| `partes/45-donde-va-cada-pregunta.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 45 · ¿Discord, GitHub o foro? Dónde va cada pregunta»; texto coincidente. |
| `partes/46-responder-a-revision.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 46 · Cómo responder a una revisión de código»; texto coincidente. |
| `partes/47-estudiar-sin-copiar.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 47 · Aprender de un proyecto ajeno sin copiarlo»; texto coincidente. |
| `partes/48-reputacion-tecnica.md` | YA CUBIERTO | Pieza 04, encabezado «La Bandita 48 · Construir una reputación técnica sin prisa»; texto coincidente. |

**Totales:** 12 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO/NO VERIFICABLE. No se clasifica como fusionable un bloque que ya está incorporado.

## Restauraciones, verificación y retiros

No se creó ningún fichero en `borradores/restauradas-2026-12-31/`: no hay unidad única que restaurar. Validador `validar_publicacion.py`: no aplica, cero ficheros. Caracteres por borrador: no aplica. No hay estado VERDE/VENTANA/ROJO de borrador que declarar.

No se retiraron datos legales o no verificables de un borrador porque no se produjo ninguno. El único dato con antigüedad explícitamente señalado es el censo de issues de la unidad 44: la vigente lo fecha al 14-dic-2026 y no lo afirma como cifra actual al corte. La unidad 41 actualiza en la vigente la referencia de longitud que quedó antigua en el archivo fuente. Estos cambios ya están publicados; no se modificaron en esta fase.

## Candidatas a fusión para Fase 3

Ninguna de las doce. Las secciones ya están en `publicaciones/04-ayudar-y-entender` y proponer fusionarlas otra vez duplicaría contenido. Para corregir el inventario, queda como observación editorial que el título de bloque 37–48 en `00-LISTA-01-120.md` no coincide con la numeración y los contenidos actuales de `partes/37–48`; las vigentes no se editaron.

## Siguiente lote sugerido

Cotejar `partes/49–60` (aprendizaje y fundamentos), según el orden temático previo y los títulos reales encontrados: documentación, algoritmos, API, base de datos, servidor, segundo plano, RAM, logs, hash y llaves. Mantener la comprobación unidad por unidad antes de restaurar, ya que el desajuste de numeración observado aconseja verificar contenido y no inferirlo del plan.

## Cierre de control

- Filas de clasificación: 12; unidades cubiertas: 12.
- Restauraciones y borradores: 0; validador: no aplica.
- `publicaciones/` intacta: confirmado con `git diff --quiet -- publicaciones`.
- Web actual y legalidad: no se añadieron afirmaciones de vigencia ni enlaces de contenido; el marco legal de las piezas vigentes no se tocó.
- El commit de este informe es local, sin push.
