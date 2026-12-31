# Anexo Feynman retroactivo · trabajo previo de La Bandita

**Fecha:** 2026-12-31. **Lector y utilidad:** quien herede el trabajo editorial; esta guía permite entender qué se cotejó, dónde está el respaldo y qué límites siguen abiertos. Es ampliación en anexo: no reescribe registros validados.

## Bloque 1 · Fase 1: actualización de piezas completas

### En palabras simples

Se revisó la actualidad y coherencia del conjunto vigente, se corrigieron datos señalados para actualizar y se cerró el estado global VERDE. Los commits `770d135` y `f0b992a` recogen dos tandas de cambios; el primero incluye corrección en la variante META de la pieza 06. No significa que cada afirmación futura quede vigente para siempre.

### Ejemplo

Es como revisar una guía de viaje el día de publicarla: se corrigen horarios comprobables, pero el lector debe volver a mirar el horario antes de salir meses después.

### Principio universal y condiciones

Una validación vale para el alcance, reglas y fecha en que se ejecutó. Se aplica a documentos versionados si se conserva el resultado y se repite cuando cambian datos, herramientas o contexto. No equivale a garantía perpetua ni a una auditoría por frase si el informe no la desglosa.

### Lo que aún no sé / preguntas

Los informes visibles aquí no individualizan el resultado de cada validador para cada una de las 51 variantes. ¿Dónde está el registro íntegro por archivo y qué chequeos cubrió cada VERDE? Hasta localizarlo, el detalle individual queda sin afirmar.

### Verificado así

El informe de Fase 3 registra el alcance de 17 piezas/51 archivos y el corte remoto previo (`taller-informes/fusionadas-fase3-2026-12-31.md:5-8`); los briefs repiten el estado global y su límite de granularidad (`taller-informes/reuniones-fase4-completas-2026-12-31.md:6-11`). `git show --stat 770d135` y `git show --stat f0b992a` muestran qué rutas cambiaron. HEAD de este trabajo parte de `84ea0ccbe0fd081516c1030837e749c072088264`, verificado con `git rev-parse HEAD` el 2026-12-31.

## Bloque 2 · Fase 2: cotejo y restauración de material previo

### En palabras simples

Se compararon unidades antiguas con las publicaciones vigentes antes de decidir si algo merecía restaurarse. Los lotes 1–9 cubrieron las partes 01–120; el resultado documentado fue que no hacía falta duplicar material que ya tenía cobertura. El barrido adicional clasificó 1.086 ficheros de `archivo-viejo/` y cotejó 30 borradores, sin identificar una unidad editorial única que restaurar.

### Ejemplo

Antes de volver a imprimir una receta guardada en una caja, se compara con el recetario actual: si ya está incorporada, basta registrar dónde aparece; imprimirla otra vez crea copias, no conocimiento nuevo.

### Principio universal y condiciones

Antes de restaurar, buscar cobertura y comparar contenido, no solo nombres. Funciona si el inventario recorrido es completo y el criterio de equivalencia está explicado. No demuestra que cada dato histórico de cada archivo auxiliar esté actualizado: el barrido declara que varias familias se clasificaron por tipo y no por vigencia factual.

### Lo que aún no sé / preguntas

¿Qué elementos externos a los directorios incluidos o cambios posteriores al corte aparecieron después? ¿Qué datos perecederos de capturas históricas volverían a requerir revisión si se reutilizaran? No hay que interpretar “ya cubierto” como “actualizado para cualquier fecha”.

### Verificado así

El informe general registra método, conteos y la ausencia de restauraciones (`taller-informes/restauradas-fase2-2026-12-31.md:5-8`, `:70-78`, `:80-97`). Los lotes 2–9 están archivados en `taller-informes/restauradas-fase2-lote2-2026-12-31.md` hasta `...lote9-2026-12-31.md`; sus commits aparecen en el log local, entre ellos `a793e81`, `94a2fed`, `473947e`, `c1fdba1`, `2684cd4`, `1a5a64c`, `9f89766`, `5d759c0` y `d9434e6`. El barrido final afirma 1.086/1.086 en archivo viejo, 30/30 borradores y cero restaurables (`taller-informes/restauradas-fase2-archivo-viejo-2026-12-31.md:111-120`).

## Bloque 3 · Fase 3: mapa de solapes y decisiones de fusión

### En palabras simples

Se inventariaron encabezados públicos y se distinguió repetición literal de mera cercanía temática. Se documentaron dos solapes: unidades 210–217 entre biblioteca y extensiones, y 235–242 entre las dos piezas 14. La recomendación fue mantener separados los recorridos editoriales, sin fabricar un duplicado como borrador.

### Ejemplo

Dos cuadernos pueden repetir ocho páginas y aun así servir para cursos distintos. Primero se señala qué páginas coinciden y para qué sirve cada cuaderno; solo entonces se decide si conviene fusionarlos.

### Principio universal y condiciones

La coincidencia literal es evidencia de repetición, pero no decide por sí sola la arquitectura editorial. Para fusionar también hacen falta propósito, público y contexto. Si esos elementos difieren, registrar el solape y conservar ambos puede ser la decisión más clara.

### Lo que aún no sé / preguntas

La foto externa referenciada por el informe no estaba disponible en ese checkout y se dejó constancia; se usó el estado real de los encabezados locales. ¿Aparecerá esa foto o habrá otro corte que cambie las diferencias? Antes de una futura fusión hay que repetir el mapa en el checkout vigente.

### Verificado así

Método y límite de fuente: `taller-informes/fusionadas-fase3-2026-12-31.md:5-12`; mapa y conteos: `:29-49`; solapes: `:51-67`; cierre de verificación: `:90-98`. El informe registra 308 encabezados públicos, 280 IDs únicos y dos grupos de solape pertinentes a esta decisión. Su HEAD histórico es anterior al presente; no se reutiliza como HEAD actual.

## Bloque 4 · Fase 4: briefs para reuniones

### En palabras simples

Se prepararon agendas para revisar por separado piezas completas, material restaurado y fusiones. Los briefs reúnen contexto y opciones, pero no equivalen a una aprobación ni a una edición publicada. Proponen pertinencia temática y piden validar límites, licencias y coherencia entre variantes.

### Ejemplo

Una reunión de menú puede mostrar qué platos combinan y qué ingredientes revisar; el menú de trabajo no significa que la cocina ya haya cambiado la carta.

### Principio universal y condiciones

Una propuesta útil identifica evidencia, decisión pendiente y criterio de éxito. Solo se convierte en cambio cuando la decisión se registra y el texto se revisa con sus restricciones. La pertinencia de una herramienta en un tema no prueba disponibilidad, seguridad ni legalidad.

### Lo que aún no sé / preguntas

¿Se aprobaron las menciones propuestas y bajo qué texto final? ¿Se mantendría la coherencia pública/PRIVADA/META tras cualquier edición? Los briefs enlistan decisiones por resolver, por lo que este anexo no las trata como aprobadas.

### Verificado así

Brief general y estado: `taller-informes/reuniones-fase4-completas-2026-12-31.md:5-15`; agenda de restauradas: `taller-informes/reuniones-fase4-restauradas-2026-12-31.md:5-18`; agenda de fusionadas y solapes: `taller-informes/reuniones-fase4-fusionadas-2026-12-31.md:5-18`. Archivos “completas”, “restauradas” y “fusionadas” constan en disco; no se infiere una respuesta del dueño que esos briefs no registren.

## Bloque 5 · Verificación de contexto archivada

### En palabras simples

Se examinó un export grande de una conversación anterior y se anotaron su estructura, cronología, decisiones, contradicciones y límites de truncamiento. La verificación afirma reconstrucción del contexto en lo sustancial, pero explica que el export anidaba partes parciales y que el cierre del chat estaba cortado. Es evidencia sobre ese archivo, no prueba automática de todo el historial original.

### Ejemplo

Al recibir una caja de documentos, se hace inventario de páginas y se marca dónde faltan hojas. El inventario puede ser riguroso aunque no convierta las hojas ausentes en conocidas.

### Principio universal y condiciones

Un archivo grande puede verificarse de forma estructural y cruzarse con fuentes disponibles, siempre que se declare el alcance y las pérdidas. La reconstrucción deja de ser completa cuando la fuente misma omite, trunca o solo referencia contenido; no se rellena desde memoria.

### Lo que aún no sé / preguntas

¿Se conservarán en el futuro los exports previos completos y el cierre que faltaba? El informe declara límites inherentes al export y no permite resolverlos sin una fuente más íntegra.

### Verificado así

Fuente de solo lectura: `taller-informes/verificacion-contexto-chat-anterior-2026-12-31-135118.md` en el repositorio de entorno, referenciada por la tarea; el resumen documenta 926.571 bytes, 9.060 líneas, 108.342 palabras, SHA-256 y fecha/export (`...135118.md:1-8`), además de método y límites (`:17-34`). Este archivo de entorno se consultó solo en lectura. Las cifras se reproducen como constan en el informe archivado, no se midió de nuevo el adjunto original.

## Revisión y aprendizaje continuo

La próxima reutilización debe reabrir la fuente vigente, repetir conteos y anotar cambios fechados. Las conclusiones de estos bloques se condicionan al corte 2026-12-31, a los archivos citados y a los límites declarados; la trazabilidad permite corregirlas a la vista cuando aparezca evidencia nueva.
