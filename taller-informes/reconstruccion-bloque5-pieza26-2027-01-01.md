# Reconstrucción del bloque 5 · pieza 26 · 2027-01-01

> Bloque 5 del mapa de publicaciones viejas
> (`reconstruccion-viejas-mapa-2026-12-31.md`), propuesto al cierre del
> bloque 4: biblioteca propia fuera del teléfono —lectores de escritorio,
> servidores de libros y mesa de trabajo—. Build personal de Jarvis, por
> la norma del dueño del 2027-01-01 07:50 (subagentes solo para escaneo o
> investigación menor). Ningún repositorio se instaló, levantó ni ejecutó:
> la verificación es documental, por la API pública de cada casa, el
> mismo día del corte.

## 1 · Ficheros y medidas

| Archivo | Líneas | Caracteres (`wc -m`) | Bytes | SHA-256 |
|---|---:|---:|---:|---|
| `publicaciones/26-biblioteca-propia-fuera-del-telefono-lectores-servidores-y-mesa-de-trabajo.md` | 353 | 51619 | 52716 | `374d20fa247b814267e47e5eb413426581032db1b030a6897b4a0ca38c8de0e8` |
| `publicaciones/26-biblioteca-propia-fuera-del-telefono-lectores-servidores-y-mesa-de-trabajo-META.md` | 314 | 46366 | 47354 | `e8387615fa10f88f62f444c2a6ac11289f506b2f984c7f21d14fb1ac776e2ada` |
| `publicaciones/26-biblioteca-propia-fuera-del-telefono-lectores-servidores-y-mesa-de-trabajo-PRIVADA.md` | 386 | 56751 | 57947 | `00d770a5116922d930e227aedd79cd9463bd339e9707a89818c1ffadbcf44a37` |

## 2 · Puertas ejecutadas por Jarvis el 2027-01-01

- **Pública:** validador oficial `archivo` (defecto 50000–84000) =
  **VERDE** (51619 caracteres); compuerta de la casa
  (`tools/manual_gate.py --pieza`) = **VERDE**, los 17 criterios en verde
  (M01–M16 y M23), con 24 fichas con licencia o declaración de ausencia y
  24 enlaces al pie de 48 URLs del cuerpo.
- **PRIVADA:** validador oficial = **VERDE** (56751); compuerta = **VERDE**
  en los mismos 17 criterios. Es la copia completa con apéndice privado
  de trazabilidad; no introduce ningún repositorio ni URL nuevos.
- **META:** validador oficial `archivo --minimo 0 --maximo 48000` =
  **VERDE** (46366 caracteres). Sin dominios ni direcciones: conteos
  propios de `github.com` y de `http` en el fichero = 0/0, y ningún
  símbolo de estrella (las cifras van como «N estrellas»). Su contrato
  en la serie es el validador oficial, como en las META 01–25. La
  adaptación declara por nombre lo abreviado y la subsección omitida
  («cadenas completas» de ejemplo), sin retirar ninguna ficha.

## 3 · Filas viejas del mapa representadas (8)

Leídas en `guia-bandita/archivo-viejo/contenido/piezas/` (367 ficheros) y
contrastadas con el mapa:

| Pieza nueva trata | Fila vieja (clase en el mapa) | Qué cubre la ficha nueva |
|---|---|---|
| Lectores de escritorio | «El estudio: lectores de escritorio» (L195, SIN) | Anx Reader, Thorium, YACReader, OpenComic, Yomikiru y Koharu en sus secciones |
| Servidores | «La bodega: servidores y bibliotecas» (L260, SIN) | Kavita y Komga; Jellyfin, Suwayomi-Server y Tachidesk quedan fuera por ya tratados en las piezas 19/21/22 |
| Tres pantallas | «La lectura en tres pantallas: Epigraph, Kodex y Bokumi» (L302, SIN) | Los tres fichados en la familia Apple y tres pantallas; Kodex además en servidores |
| Mesa de trabajo | «La mesa de trabajo: traducir con FrankYomik y bajar con FMD2» (L306, SIN) | FrankYomik y FMD2, con Koharu añadido de la fila anterior |
| Libros, catálogo | «Libros: el catálogo de metadatos, los seis servidores nuevos y la raya legal» (L344, SIN) | Koodo, BookLore, Tome y OpenlibExtended con su raya legal declarada |
| Libros, bolsillo | «Los libros: la biblioteca de bolsillo» (L351, SIN) | Calibre y Readest; KOReader queda fuera por tratado en la pieza 22 |
| Última puerta | «La última puerta del catálogo: Venera y los veredictos» (L327, SIN) | Venera (archivado) y Suwatte con su actividad fechada |
| Puertas del lector | «Las puertas del lector y las bibliotecas» (L338, SIN) | OpenReads como cuaderno de lectura; el resto del censo amplio queda para bloques futuros |

**Contabilidad honesta del saldo:** son 8 rutas del mapa representadas
temáticamente, pero varias filas conservan repos sin fichar en este bloque
(variantes de plataforma, Stremio/Miru y afines de la 47, los proyectos de
las hornadas de foto y servidores generales de L296/L298). Por tanto **no
se descuentan del saldo SIN EQUIVALENTE** (150 tras el bloque 4) hasta que
una revisión fila a fila confirme cobertura completa; descontarlas inflaría
el progreso sin evidencia, que es justo el fallo que esta cadena de bloques
vino a evitar.

## 4 · Verificación fresca de repositorios (2027-01-01)

24 repositorios consultados por la API pública (`full_name`,
`description`, `stargazers_count`, `pushed_at`, `archived`,
`license.spdx_id` y última release). Resultado que sostienen las fichas:
23 no archivados y 1 archivado (`venera-app/venera`, push 2026-04-05);
2 sin licencia declarada en su casa (`Paperback-iOS/app`, repositorio de
lanzamientos, y `devCaspian-hash/Bokumi-App`); 2 sin release pública al
corte (Bokumi y Suwatte); 1 sin descripción (`dazedcat19/FMD2`). Ningún
dato de ficha procede de la lista vieja sin reverificar.

Control de solape contra las piezas 01–25 ejecutado por Jarvis: los
nombres de este bloque aparecen citados en la pública 22 (genealogía y
huecos declarados) y Aidoku también en la 24, pero **ninguno tenía ficha
completa** de servidor, gestor o lector de escritorio en la serie vigente;
las citas previas quedan como referencia cruzada, no como duplicado.

## 5 · Ajustes de construcción (transparencia)

- La primera pasada de la pública quedó en 42360 caracteres: el validador
  oficial la marcó roja solo por mínimo de la casa (C14) y la compuerta
  contó 14 fichas sin acrónimo de licencia («GNU General Public License»
  sin la sigla GPL/AGPL en la misma línea). Se corrigieron ambas cosas
  añadiendo análisis sustantivo (servidor por dentro, del archivo a la
  pantalla, carpeta, tres pantallas, mesa y tres cadenas) y las siglas de
  licencia en las 15 líneas afectadas, sin tocar ningún dato verificado.
  Resultado final: 51619 caracteres y ambas puertas en verde.
- La META se derivó de la pública suprimiendo URLs y símbolos de estrella
  y sustituyendo la sección de enlaces por «Compartir sin enlaces»; tras
  los recortes declarados (análisis abreviado y subsección de cadenas
  omitida) quedó en 46366 caracteres y en verde.

## 6 · Límites y siguiente bloque

Análisis documental y estático sobre metadatos públicos consultados el
2027-01-01. No se instaló, levantó, convirtió, tradujo ni descargó nada;
el funcionamiento en cada máquina, la red de cada casa y los derechos
sobre cada obra quedan como huecos declarados en la propia pieza.

Siguiente paso eficaz según lo acordado: la segunda opción ya propuesta en
el bloque 3 —descarga, torrents y red/privacidad en Android (pieza 27)— o,
si el dueño prefiere cerrar antes la familia de foto y servidores generales
de las hornadas (mapa L296/L298), su bloque propio con el mismo control de
solape contra las piezas 19 y 21. En ambos casos, primero la acta de
alcance con filas exactas y verificación fresca; después la pieza.
