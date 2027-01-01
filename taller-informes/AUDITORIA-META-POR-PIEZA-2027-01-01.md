# Auditoría META por pieza · 2027-01-01

Proceso pieza a pieza sobre **todas** las variantes META vigentes e importadas
(38 ficheros): `publicaciones/*-META.md` (01-13, 15, 17-24) y
`guia-bandita/publicaciones/*-META.md` (01-16, con la doble 14 y la 16 ya
corregida el 2027-01-01 en `cd9e94dfa`), cada una contra su pública hermana
del mismo slug en la misma carpeta. Ediciones secuenciales, una pieza cada
vez, sin subagentes en paralelo sobre este repo. Punto de partida:
`29a1b9c51`, árbol limpio, remotos `github` y `gitlab`.

## Método (por pieza, en orden)

1. `wc -m` (caracteres, métrica oficial) y `wc -c` (bytes) de META y pública;
   ratio = 100 × META(car.) / pública(car.).
2. `comm` de encabezados pública→META (`^#{1,6}`) para saber qué secciones
   faltan en la META.
3. Validador oficial del repo vecino (solo lectura, sin modificarlo):
   `../entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py <META> archivo --minimo 0 --maximo 48000`.
4. Veredicto «bien» = caracteres ≤ 48000 **y** validador VERDE **y** ninguna
   sección ausente sin declarar en la nota de adaptación/recorte de la propia
   META (excepciones asentadas: el título `Publicación NN …`, que en las META
   19-24 lleva el sufijo «· adaptación para Meta», y `## 🔗 Enlaces`,
   sustituida por `## 📤 Compartir sin enlaces` o por la sección de fuentes
   por nombre). Nombrar la parte omitida entera (`# La Bandita NN …`) declara
   también sus subapartados, que es el diseño de la casa (así lo aplicó ya la
   auditoría del bloque B). Si está bien: no se toca. Si está fuera de
   criterio: se edita solo esa pieza (declarar/condensar conservando
   encabezados y datos; fuentes por nombre, sin dominios ni URLs), se
   re-mide, se re-valida y se commitea solo ese fichero, con push a GitHub y
   GitLab y `ls-remote` = HEAD tras cada pieza.

Los bytes (`wc -c`) no mandan: que superen 48000 no es SOBRE. El
validador cuenta `len(texto)` en caracteres Unicode, y su cifra coincidió
pieza a pieza con `wc -m`.

## Resultado: 32 VERDE sin tocar, 6 EDITADA y VERDE tras la edición

Ninguna META supera 48000 caracteres ni sale ROJA en el validador oficial.
Las 6 editadas fallaban solo en el tercer criterio (secciones ausentes sin
declarar por nombre en la nota): la edición consistió en **declararlas** en
esa nota, sin quitar contenidos ni encabezados ni datos (en la 01 vigente
además se acortó la frase de oficio de la propia nota para caber, conservando
la cifra de ~49.166 y retirando un fragmento truncado sin sentido:
«…un fork documentó que en su ve.»).

| Pieza (slug) | Ubicación | META car. | META bytes | Ratio | Enc. pub/meta | Veredicto |
|---|---|---:|---:|---:|---|---|
| 01-empezar-aqui | publicaciones/ | 47973 | 49178 | 90,7% | 100/87 | **EDITADA** `d5cdbaeee` (47956→47973) |
| 02-aprender-y-construir | publicaciones/ | 47929 | 49256 | 91,0% | 163/144 | VERDE |
| 03-ecosistema-open-source | publicaciones/ | 45946 | 47181 | 89,5% | 133/116 | **EDITADA** `580fb9f59` (45900→45946) |
| 04-ayudar-y-entender | publicaciones/ | 47772 | 49352 | 92,8% | 156/141 | VERDE |
| 05-fundamentos | publicaciones/ | 47950 | 49304 | 91,6% | 146/137 | VERDE |
| 06-canserbero | publicaciones/ | 47375 | 48802 | 60,1% | 56/35 | VERDE |
| 07-shizuku-omnishizuku | publicaciones/ | 47755 | 48917 | 94,1% | 145/135 | VERDE |
| 08-datos-y-verdad | publicaciones/ | 47017 | 48458 | 91,1% | 197/180 | VERDE |
| 09-aprender-a-programar | publicaciones/ | 47808 | 48886 | 92,4% | 174/163 | VERDE |
| 10-el-taller-de-la-casa | publicaciones/ | 47223 | 48510 | 91,2% | 211/198 | VERDE |
| 11-sistemas-y-hardware | publicaciones/ | 47550 | 48925 | 91,9% | 208/192 | VERDE |
| 12-tu-biblioteca | publicaciones/ | 47805 | 48904 | 92,2% | 209/193 | VERDE |
| 13-extensiones-y-fuentes | publicaciones/ | 47968 | 49193 | 91,3% | 199/196 | VERDE |
| 15-grabar-llamadas | publicaciones/ | 47926 | 49271 | 95,2% | 205/196 | VERDE |
| 17-shinku-anizen-y-nox | publicaciones/ | 46379 | 47344 | 57,6% | 69/51 | VERDE |
| 18-computadora-de-bolsillo… | publicaciones/ | 45822 | 46916 | 85,0% | 60/48 | **EDITADA** `2abd068d5` (45332→45822) |
| 19-audio-personal-android | publicaciones/ | 47452 | 48470 | 87,9% | 39/39 | VERDE (corregida antes, `de0d79f00`; no tocada hoy) |
| 20-procedencia-paquetes-android | publicaciones/ | 47953 | 49020 | 87,2% | 43/36 | **EDITADA** `5a353823d` (47780→47953) |
| 21-respaldo-bovedas-y-archivos-android | publicaciones/ | 47953 | 48939 | 62,8% | 46/37 | VERDE |
| 22-genealogia-lectores… | publicaciones/ | 47854 | 49217 | 61,4% | 32/31 | VERDE |
| 23-anizen-video-cadena-forks-mihon | publicaciones/ | 45017 | 46077 | 59,3% | 53/53 | VERDE |
| 24-shinku-tachiyomisy-komikku-cadena-lectura | publicaciones/ | 47290 | 48423 | 59,3% | 56/56 | VERDE |
| 01-empezar-aqui | guia-bandita/publicaciones/ | 47810 | 49010 | 90,9% | 100/87 | **EDITADA** `654de30d0` (47793→47810) |
| 02-aprender-y-construir | guia-bandita/publicaciones/ | 44814 | 46066 | 85,3% | 163/136 | VERDE |
| 03-ecosistema-open-source | guia-bandita/publicaciones/ | 45859 | 47092 | 89,5% | 133/116 | **EDITADA** `f0eb8ecf7` (45813→45859) |
| 04-ayudar-y-entender | guia-bandita/publicaciones/ | 45086 | 46591 | 88,0% | 156/133 | VERDE |
| 05-fundamentos | guia-bandita/publicaciones/ | 45719 | 47020 | 88,2% | 146/129 | VERDE |
| 07-shizuku-omnishizuku | guia-bandita/publicaciones/ | 45682 | 46786 | 90,0% | 145/127 | VERDE |
| 08-datos-y-verdad | guia-bandita/publicaciones/ | 46516 | 47950 | 91,0% | 197/180 | VERDE |
| 09-aprender-a-programar | guia-bandita/publicaciones/ | 45888 | 46920 | 88,9% | 174/155 | VERDE |
| 10-el-taller-de-la-casa | guia-bandita/publicaciones/ | 46844 | 48128 | 91,1% | 211/198 | VERDE |
| 11-sistemas-y-hardware | guia-bandita/publicaciones/ | 45989 | 47324 | 89,1% | 208/186 | VERDE |
| 12-tu-biblioteca | guia-bandita/publicaciones/ | 47444 | 48533 | 92,8% | 209/193 | VERDE |
| 13-extensiones-y-fuentes | guia-bandita/publicaciones/ | 47090 | 48305 | 94,0% | 198/195 | VERDE |
| 14-la-brujula-tranquila | guia-bandita/publicaciones/ | 47341 | 48718 | 93,5% | 123/116 | VERDE |
| 14-lista-literaria | guia-bandita/publicaciones/ | 46803 | 48164 | 93,5% | 147/139 | VERDE |
| 15-grabar-llamadas | guia-bandita/publicaciones/ | 46559 | 47866 | 93,0% | 205/188 | VERDE |
| 16-verificacion-de-desarrolladores | guia-bandita/publicaciones/ | 47650 | 48768 | 95,3% | 175/176 | VERDE (corregida antes, `cd9e94dfa`; no tocada hoy) |

Verificación final de la pasada: las 38 META miden ≤ 48000 caracteres y las
38 dan VERDE en el validador oficial (`archivo --minimo 0 --maximo 48000`,
salida 0 en todas). Cada commit por pieza se pusheó a `github` y `gitlab` y
se comprobó `git ls-remote <remoto> HEAD` = HEAD local tras cada pieza.

## Qué fallaba en las 6 editadas (y qué se hizo)

- **01 (ambas ubicaciones):** la nota de recorte enumeraba §§ 2-7 de la parte
  14 pero no declaraba `## 8 · Las tres cosas que siempre puedes hacer tú`
  (cierre de la guía anterior), ni el encabezado `# La Bandita 14`, ni su
  `## 1 · La idea, con Feynman` ni los Impostor 1-5; y la nota traía un
  fragmento truncado («…un fork documentó que en su ve.»). Se reescribió la
  nota declarando todo eso; en la vigente se acortó la frase de oficio de la
  misma nota para no pasar de 48000 (47956→47973). Sin URLs ni dominios.
- **03 (ambas ubicaciones):** la nota declaraba las partes 67 y 68, pero no
  el `## 📎 Apéndice · cómo se verifica esta pieza` que sigue a la sección de
  enlaces en la pública. Se añadió esa mención a la nota (45900→45946 y
  45813→45859).
- **18:** la «Declaración del recorte META» retiraba «una selección de casos
  ampliados» sin nombrarlos. Se nombraron los 13 casos retirados
  (máquina entre teléfonos, sin conexión, batería, APK por mensajería,
  compartir la máquina, jugar, montar un servidor, descarga cortada, app que
  desaparece, tarea más compleja que el aprendizaje, teléfono compartido,
  decisión para un aula y «cuál es la mejor») (45332→45822).
- **20:** la adaptación decía «se acortan ejemplos» y que doce notas del
  apéndice se conservan, sin nombrar lo ausente. Se nombraron los casos B-E
  y las tres notas del apéndice omitidas («El índice que describe
  versiones», «El propietario que cambia», «La URL acortada»)
  (47780→47953).

En las demás, todo encabezado ausente pertenece a una parte entera nombrada
en su nota de recorte (01-15 y guia 01-15), o está condensado y así declarado
(17: los casos de evaluación y las lentes de decisión quedan como párrafo
propio, declarado en su adaptación), o solo faltan título/Enlaces (19, 23,
24, 16), o la omisión se nombra expresamente (21: apéndice de escenarios,
tabla duplicada y sección de formatos; 22: tabla rápida de estado y
licencias). La 06 enumera una a una sus 22 secciones omitidas.

## Incidencias y observaciones (sin editar)

- **21 (publicaciones/):** la META trae dos tokens con forma de dominio entre
  backticks (`github.com/Catfriend1/syncthing-android` y
  `raw.githubusercontent.com`), sin URLs completas. Cumple el veredicto del
  paso 4 (≤48000, validador VERDE —su C22 solo aplica a versiones con
  «Compartir sin enlaces» y esta usa «Enlaces»—, omisiones declaradas), así
  que no se ha tocado; queda anotado por si el dueño quiere la convención
  estricta «sin dominios» también aquí. Es la única META con dominios.
- **13 (publicaciones/):** el encabezado «ausente» `Inspecciona una copia…`
  es en la pública un comentario dentro de un bloque de código; en la META
  queda reescrito sin URL («Usa el comando file con una copia local…»). No es
  una sección perdida.
- Las notas de recorte viejas (15-dic) truncan los nombres de las partes
  omitidas («…cómo una app organiza tu biblio», «…por qué una app se ci»):
  estilo de la casa, reconocibles; solo se corrigieron donde faltaba una
  pieza entera por declarar.
- Ratios bajos con pública muy larga (06, 17, 21, 22, 23, 24: 57-63%) no son
  «cortas»: quedan en la banda 45k-48k de hermanas con molde, fichas,
  veredicto, huecos y FAQ conservados y omisiones declaradas.
- Las copias de `guia-bandita/` no son idénticas a las vigentes (predatan la
  re-medición del 31-dic en varias piezas); por eso cada ratio y cada `comm`
  se calculó contra la pública de su misma carpeta. Sincronizarlas es otro
  trabajo, fuera de esta pasada.
- No se ha tocado `entorno-de-herramientas-de-trabajo` (solo lectura del
  validador) ni ningún fichero de `guia-bandita/` fuera de las META 01 y 03.

## Plantilla Feynman (mini)

- **Qué:** medir cada META en caracteres, pasar el validador oficial y
  comprobar que lo que falta está declarado; corregir solo la nota donde no
  lo estaba.
- **Por qué:** una META recortada sin declarar parece completa y miente; el
  tope y el validador solo ven forma, la declaración es la honestidad.
- **Para qué:** que quien lee en Meta sepa qué no está y dónde está la íntegra,
  sin perder datos, fechas ni licencias por el camino.
- **Ejemplo:** la 20 callaba los casos B-E; ahora su adaptación los nombra, la
  pieza sigue en 47953 caracteres y el validador da VERDE.

Verificación de esta auditoría: `wc -m`/`wc -c` y validador oficial sobre las
38 META antes y después, `comm` de encabezados por pieza y `git status`
limpio al cierre salvo esta acta y la línea de docs vivos que la acompaña.
