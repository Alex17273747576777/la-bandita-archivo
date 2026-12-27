# La Bandita 203 · Probar la restauración (el paso que casi nadie hace)

*Un respaldo que nunca se restauró no es un respaldo: es una esperanza. Probarlo es lo que lo convierte en seguro.*

---

## 1 · La idea, con Feynman

Comprar un extintor y no probarlo es confiar en la suerte. Restaurar el respaldo una vez (en otro sitio, con otro teléfono o carpeta) es apretar el gatillo de prueba: si sale, funciona.

## 2 · El protocolo

1. Elige el respaldo más reciente.
2. Restáuralo en un lugar distinto (otra carpeta, otro teléfono, una instalación limpia).
3. Verifica por números:
   - series: antes ______ / después ______
   - capítulos leídos de una serie al azar: antes ______ / después ______
   - categorías y marcadores
4. Si algo no cuadra: anota qué se perdió y por qué (versión, formato, campo).
5. Repite el respaldo bueno, no el que falló.

## 3 · Las trampas

- Restaurar sobre la app con datos (no prueba nada: se mezcla).
- Probar solo el archivo (no la importación).
- Confiar en el tamaño (un zip válido puede estar incompleto).
- No anotar lo que se perdió.

## 4 · En esta casa (medido)

- El respaldo del archivo se verificó con `unzip -t` (integridad de las 19.289 entradas) y sha256 guardado.
- Un clon de repo se truncó (78 MB de 267) y se detectó comparando con la API: el tamaño solo no basta.
- El push se lee de vuelta: no se declara subido nada sin leerlo.

## 5 · La regla

Respaldo **verificado** = copia + restauración probada + números que cuadran. Las tres.

## 6 · Ejercicio de hoy

Hazlo una vez hoy con lo que sea (una nota, un JSON, una biblioteca):
1. Respaldo: ______
2. Restauración: ______
3. Cuadra: sí/no
4. Si no: qué faltó ______
