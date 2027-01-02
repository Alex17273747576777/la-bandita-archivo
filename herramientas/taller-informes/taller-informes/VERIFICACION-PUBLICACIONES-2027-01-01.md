# Verificación de publicaciones y organización — 2027-01-01

> Verificación personal de Jarvis (sin builds delegados, por la norma del
> 2027-01-01 07:50), ejecutada sobre el estado ya sincronizado de ambos
> repos tras el cierre de pendientes (`2aae03296` en este repo y
> `c03bb08` en `entorno-de-herramientas-de-trabajo`). Método: ejecución
> propia del validador oficial y de la compuerta de la casa sobre cada
> fichero, conteos por script y `git status`/`ls-remote` de ambos repos.
> Ningún fichero de publicación se ha modificado en esta verificación.

## 1 · Publicaciones verificadas: 118 ficheros, 118 en verde oficial

Ámbito: todos los `.md` de `publicaciones/` y de
`guia-bandita/publicaciones/` (la copia importada), **118 ficheros**.

- **Validador oficial de la casa** (`entorno…/taller-herramientas/validar_publicacion.py`):
  - 39 variantes META con `archivo --minimo 0 --maximo 48000`: **39/39 VERDE**, ninguna supera 48000 caracteres.
  - 79 variantes pública/PRIVADA con los valores por defecto `archivo`: **79/79 VERDE**.
  - Ninguna pública/PRIVADA fuera del rango de la casa (50000–84000 caracteres).
- **Firma textual exacta** («La Bandita informa a partir de fuentes fechadas.»):
  **1 aparición en los 118 ficheros**, sin excepciones.
- **Nombres:** los 118 cumplen el patrón `NN-slug(-META|-PRIVADA).md`; **0 hashes duplicados** entre ficheros.
- **Inventario por número** (PUB/META/PRIVADA, sumando ambas ubicaciones):
  01–05, 07–15: tres variantes en cada ubicación (6 por número);
  06: solo una ubicación completa (3); 14: doble ubicación (6, la copia
  importada conocida); 16: excepción histórica ya asentada (2 PUB, 1 META,
  1 PRIVADA); 17–25: tres variantes en `publicaciones/` (3 por número).
  Ninguna anomalía nueva de nomenclatura.

### La compuerta actual (`tools/manual_gate.py`) diverge en formato, no en fondo

Ejecutada sobre las 79 pública/PRIVADA da ROJO en las 79, con fallos por
criterio: M10 77, M13 77, M08 73, M01 65, M03 65, M07 64, M02 57, M11 14,
M15 4, M06 4, M04 2. Leído con evidencia, esto no significa «79 piezas mal
hechas»: las piezas 01–24 se escribieron y validaron con el validador
oficial (así validó los bloques 18–22 su propia acta), y varios criterios
de la compuerta actual —formato del bloque de firma, notas fechadas,
cabecera con fecha larga— se endurecieron después, como muestra la
pieza 25, que sí los cumple todos salvo la banda de longitud (M11).
Armonizar las 79 a la compuerta actual no estaba acordado en ninguna
acta y equivaldría a reescribir la serie: **no se toca sin acuerdo
expreso**. Las piezas nuevas (26 en adelante) se construirán cumpliendo
ambas puertas desde su primera línea.

**Conclusión de la verificación:** cada publicación vigente está bien
hecha según el contrato de validación de la serie (validador oficial en
verde 118/118, medidas en rango, firma exacta, nomenclatura limpia).

## 2 · Organización de los repositorios

- `la-bandita-archivo`: árbol limpio; HEAD local
  `2aae0329686169cccfab4fa1c63f5c4a7886968a` = `github` = `gitlab`
  (comprobado por `ls-remote` en esta verificación). 20390 ficheros
  versionados; `publicaciones/` con 71 entradas,
  `guia-bandita/publicaciones/` con 49, `docs/envios/` con 268 ficheros.
- `entorno-de-herramientas-de-trabajo`: árbol limpio; HEAD local
  `c03bb08492599cad9d24c8788f14b7e2bfbf6bd4` = `origin` = `gitlab`.
- Docs vivos de este repo: el addendum del `README.md` y la sección
  `[3.1.1]` del `CHANGELOG.md` recogen los cierres hasta el paso 12 sin
  contradecir lo verificado hoy (la única discrepancia viva sigue siendo
  la purga de GitLab de `guia-bandita`, ya constatada como impedimento
  exacto en el informe de cierre del entorno, §5).

## 3 · Contexto de las reconstrucciones de piezas viejas (sin accionar a ciegas)

Fuente única del acuerdo: `reconstruccion-viejas-mapa-2026-12-31.md`
(corpus de 367 temas: 5 CON EQUIVALENTE, 157 PARCIALES, 205 SIN
EQUIVALENTE) y los informes de reconstrucción ya cerrados.

Ya reconstruidos y descontados con evidencia en sus actas: piloto →
pieza 18 (1 SIN), bloque 1 → pieza 19 (12), bloque 2 → pieza 20 (15),
bloque 3 → pieza 21 (12), bloque 4 → pieza 22 (15). **Saldo verificado:
150 SIN EQUIVALENTE, 157 PARCIALES, 5 CON EQUIVALENTE.**

### Lista priorizada acordada (bloque 5 = pieza 26)

Propuesta cerrada en el informe del bloque 4 (§«Propuesta del siguiente
bloque»), verificada hoy fila a fila contra el mapa:

1. **Previa de bajo coste:** reclasificar las variantes de plataforma
   genealógicas enumeradas en la reconciliación del bloque 4 (variantes
   Facebook/WhatsApp de títulos ya representados), para descontarlas
   solo con cobertura fila a fila.
2. **Bloque 5 — biblioteca propia fuera del teléfono** (lectores de
   escritorio, servidores de libros y mesa de trabajo), filas
   `SIN EQUIVALENTE` confirmadas hoy en el mapa, p. ej.: «El estudio:
   lectores de escritorio» (L195), «La bodega: servidores y bibliotecas»
   (L260), «La hornada de las bibliotecas» (L296), «La hornada de los
   servidores» (L298), «La lectura en tres pantallas» (L302), «La mesa
   de trabajo» (L306), «Las puertas del lector y las bibliotecas»
   (L338), «Libros: el catálogo de metadatos…» (L344), «La última puerta
   del catálogo: Venera» (L327); más los proyectos secundarios declarados
   hueco en la pieza 22 (Calibre, Kavita, Komga, Aidoku, Suwatte,
   Paperback, YACReader, Thorium, Venera y afines), fichados con
   verificación fresca el día del build. Antes de construir se
   comprobará en disco que ninguna fila solape con las piezas 01–25 ni
   con los tratados en la 22 (Suwayomi-Server/LANraragi) ni con
   Jellyfin/Immich (piezas 19 y 21), descartando lo que solape.
3. **Segunda opción** si la familia anterior no reúne 10–15 filas
   limpias: el bloque de descarga, torrents y red/privacidad en Android
   ya propuesto en el bloque 3.

La pieza 26 se construirá personalmente por Jarvis con el molde y las
dobles puertas actuales desde la primera línea: validador oficial
(≤48000 en META) y compuerta de la casa en pública/PRIVADA, acta de
bloque propia y commit sincronizado a GitHub y GitLab solo tras la
verificación pieza a pieza.

---

*Verificación documental y estática sobre los ficheros en disco y las
salidas literales de ambas puertas, ejecutadas por Jarvis el
2027-01-01. Ninguna publicación fue modificada por esta verificación.*
