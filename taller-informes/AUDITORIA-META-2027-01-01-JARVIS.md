# Auditoría META completa 2027-01-01 — censo de Jarvis (respaldo ante fallos de subagentes)

> Alcance: todas las variantes `*-META.md` de las piezas 01–24 (incluida la doble 14), en `publicaciones/` (vigentes) y en `guia-bandita/publicaciones/` (copia importada). Solo lectura en esta auditoría; las correcciones van en tarea separada (pieza 19 y 16).
> Método: `wc -m` (caracteres) y `wc -c` (bytes) por fichero, conteo de encabezados `grep -c '^#'`, y diferencia de encabezados (`comm`) pública→META en las piezas cortas. Solo shell/coreutils.

## 1. Métrica oficial: caracteres, no bytes

- La vara del repo mide longitudes con `len(contenido)` en Python (`tools/vara.py`, G8, L552): eso son **caracteres Unicode**, no bytes.
- La evidencia histórica cuadra al carácter con `wc -m`: la corrección META del 31-dic citó `12:47805, 13:47968, 17:46379, 20:47780` y este censo mide exactamente eso en las vigentes.
- El tope de trabajo es el del dueño (19:36/20:32 del 31-dic, export L11087): legal <49.200, **seguro ≤48.000 caracteres**.
- Encontrar el script viejo con `--maximo` dentro de este repo: no localizado (`grep --maximo` en `tools/`, `docs/`, molde: 0 resultados); el criterio 48.000 caracteres se aplica con `wc -m`, que reproduce sus números históricos al carácter.

## 2. Censo — vigentes en `publicaciones/` (caracteres)

| Pieza | META car. | META bytes | Pública car. | Ratio | Encabezados pub/meta |
|---|---:|---:|---:|---:|---|
| 01 | 47956 | 49163 | 52913 | 90% | 100/87 |
| 02 | 47929 | 49256 | 52687 | 90% | 163/144 |
| 03 | 45900 | 47128 | 51321 | 89% | 133/116 |
| 04 | 47772 | 49352 | 51458 | 92% | 156/141 |
| 05 | 47950 | 49304 | 52362 | 91% | 146/137 |
| 06 | 47375 | 48802 | 78824 | 60% | 56/35 |
| 07 | 47755 | 48917 | 50763 | 94% | 145/135 |
| 08 | 47017 | 48458 | 51595 | 91% | 197/180 |
| 09 | 47808 | 48886 | 51728 | 92% | 174/163 |
| 10 | 47223 | 48510 | 51772 | 91% | 211/198 |
| 11 | 47550 | 48925 | 51751 | 91% | 208/192 |
| 12 | 47805 | 48904 | 51843 | 92% | 209/193 |
| 13 | 47968 | 49193 | 52521 | 91% | 199/196 |
| 15 | **47926** | 49271 | 50342 | 95% | 205/196 |
| 17 | 46379 | 47344 | 80588 | 57% | 69/51 |
| 18 | 45332 | 46386 | 53892 | 84% | 60/48 |
| 19 | **38254** | 39080 | 53971 | 70% | 39/29 |
| 20 | 47780 | 48832 | 54975 | 86% | 43/36 |
| 21 | 47953 | 48939 | 76405 | 62% | 46/37 |
| 22 | 47854 | 49217 | 77998 | 61% | 32/31 |
| 23 | 45017 | 46077 | 75920 | 59% | 53/53 |
| 24 | 47290 | 48423 | 79758 | 59% | 56/56 |

Nota: no existen META 14 ni 16 en `publicaciones/` (viven solo en la copia importada, §3).

## 3. Censo — copia importada en `guia-bandita/publicaciones/` (caracteres)

| Pieza | META car. | META bytes | Pública car. | Ratio |
|---|---:|---:|---:|---:|
| 01 | 47793 | 48995 | 52596 | 90% |
| 02 | 44814 | 46066 | 52508 | 85% |
| 03 | 45813 | 47039 | 51234 | 89% |
| 04 | 45086 | 46591 | 51262 | 87% |
| 05 | 45719 | 47020 | 51857 | 88% |
| 07 | 45682 | 46786 | 50738 | 90% |
| 08 | 46516 | 47950 | 51094 | 91% |
| 09 | 45888 | 46920 | 51626 | 88% |
| 10 | 46844 | 48128 | 51393 | 91% |
| 11 | 45989 | 47324 | 51631 | 89% |
| 12 | 47444 | 48533 | 51136 | 92% |
| 13 | 47090 | 48305 | 50082 | 94% |
| **14-la-brujula-tranquila** | 47341 | 48718 | 50648 | 93% |
| **14-lista-literaria** | 46803 | 48164 | 50062 | 93% |
| 15 | 46559 | 47866 | 50037 | 93% |
| 16-verificacion-de-desarrolladores | **36195** | 37063 | 50008 | 72% |

## 4. Veredictos

- **SOBRE por caracteres: ninguna** (ni en vigentes ni en la importada; máximo vigente: pieza 13 con 47.968).
- **Pieza 15 (señalada por el dueño): NO sobrepasa en caracteres** —vigente 47.926 ≤48.000, importada 46.559—. En **bytes** sí supera (49.271 la vigente), como hacen 18 de las 22 vigentes (todas menos 03, 17, 18 y 23). Si el tope se aplicara en bytes, casi todas las META estarían fuera: por la métrica histórica del validador (caracteres, §1) la 15 está **BIEN** y no se toca salvo decisión expresa del dueño.
- **CORTA (confirmada): pieza 19 vigente.** 38.254 caracteres, la única vigente por debajo de 45.000 (las demás ≥45.017). Le faltan frente a su pública estos encabezados/secciones: *Diagnóstico por síntomas sin saltar a conclusiones; Lectura del estado de un proyecto; Licencias: una lista de comprobación breve; Lista de salida antes de confiar una biblioteca; Podcast: seguir, bajar y recuperar suscripciones; Prueba de un servidor propio sin abrirlo de más; Prueba doméstica de una biblioteca local; Qué significa una lista guardada; Radio: reconocer una dirección temporal; Tabla para registrar una prueba reversible* (además difieren título y sección de enlaces, formato propio de META).
- **CORTA (confirmada): pieza 16 importada.** 36.195 caracteres frente a 50.008 de su pública; le faltan numerosas secciones (entre otras, las numeradas «La 304»–«La 311» y los epígrafes 1–3 de cada parte). Es la única 16 existente: vive solo en la copia importada.
- **BIEN con nota:** 18 (45.332 car., 84%, 48/60 encabezados) y 23 (45.017 car., 53/53 encabezados pese al ratio 59% por su pública grande): dentro del tope y sin huecos estructurales graves a nivel de encabezados.
- **BIEN (resto):** todas las demás vigentes e importadas ≤48.000 caracteres, con ratios y encabezados coherentes con el estilo de la casa.

## 5. Correcciones (tarea separada, individual y secuencial)

1. **Pieza 19 (`publicaciones/19-audio-personal-android-META.md`)**: restaurar condensadas las secciones ausentes (§4) al estilo de las hermanas, hasta quedar completa y en banda (objetivo ≤48.000 caracteres, idealmente 46.000–47.900 como las corregidas el 31-dic), verificando con `wc -m` y con la diferencia de encabezados.
2. **Pieza 16 (`guia-bandita/publicaciones/16-verificacion-de-desarrolladores-META.md`)**: igual —completar frente a su pública de la misma carpeta— sin crear copia vigente en `publicaciones/` (eso sería una mudanza/decisión aparte).
3. **Pieza 15: sin edición** por caracteres (§4); pendiente solo de la confirmación de métrica del dueño.

> Incidencia de proceso: los subagentes de auditoría por bloques fallaron por red del proveedor/«done» vacíos; este censo lo hizo Jarvis directamente. El bloque B de subagente, si entrega su fichero, se cruzará con este censo sin sustituirlo.
