# Paso 12 · Fase B — Pieza 25 cerrada · 2027-01-01

> Acta de taller (no publicación del molde). Cierra la Fase B del paso 12
> («Mejores extensiones en español de manga, anime y novela»), cuyo alcance
> y fuentes quedaron fijados en el acta de la Fase A
> (`PASO-12-ALCANCE-FUENTES-2027-01-01.md`, §3: plan de la Fase B).
> Responsable personal del build: Jarvis, por la norma del dueño del
> 2027-01-01 07:50 (los subagentes solo para escaneo/investigación menor;
> todo build —piezas, actas y commits— es responsabilidad personal de
> Jarvis). La variante PRIVADA se creó antes de esa norma y fue verificada
> personalmente por Jarvis; la META se detuvo en su tarea delegada y fue
> completada personalmente por Jarvis (recorte de prosa medido abajo).

## 1 · Variantes entregadas

| Variante | Fichero | Líneas | Caracteres (`wc -m`) | Bytes | SHA-256 |
|---|---|---:|---:|---:|---|
| Pública | `publicaciones/25-extensiones-en-espanol-manga-anime-novela.md` | 450 | 71571 | 72957 | `3155fd93974ab6c299c13951690d48c458a8ce68058b4de25ee01d000b6d21c5` |
| META | `publicaciones/25-extensiones-en-espanol-manga-anime-novela-META.md` | 368 | 47805 | 48743 | `70ce637db29a40ddb6bd230fa097037af9bd02df0c6a2a170a0dcd600e171856` |
| PRIVADA | `publicaciones/25-extensiones-en-espanol-manga-anime-novela-PRIVADA.md` | 480 | 76801 | 78273 | `a37d4b7c3b57793e41cdb88594970c91be81d455f37b8d5e24f1eeaad71a2b04` |

- La pública es el borrador de la corrida de Fase B anterior, preservado
  intacto (mismo hash con el que quedó sin commitear tras morir aquella
  corrida por cuota): no se sobrescribió ni se recortó.
- La META es la adaptación para Meta de ese borrador: nota de adaptación
  con lo conservado y lo abreviado por nombre; fuentes nombradas por
  propietario y repositorio **sin dominios ni direcciones** (conteo propio
  de `github.com` y de `http` en el fichero: 0 y 0); ninguna ficha, fecha
  ni licencia retirada. Jarvis la completó en persona recortando solo
  párrafos de análisis: 48790 → **47805 caracteres**, con el validador
  oficial en verde (salida de Jarvis: `VERDE: todas las comprobaciones del
  molde pasan`, con `--minimo 0 --maximo 48000`).
- La PRIVADA es la variante de archivo de la pieza, con título de archivo
  privado, apéndice de trazabilidad y las dos listas de fuentes
  completadas el día del reconteo (tabla de los nueve paquetes de alcance
  general: Lector Hentai suma hoy sus fuentes `fr` y `ru`; Lezhin, su
  fuente `th`; versiones y conteos sin cambio), visibles en su propio
  apéndice fechado.

## 2 · Reconteo del día de escritura (2027-01-01)

- Borrador público: barrido 07:10–07:15 AST. META: reconteo 07:45 AST con
  **delta cero** en cada conteo por sede (declarado en su §«En una página»
  y en «Lo que se probó»). PRIVADA: reconteo 07:47–07:48 AST, también con
  delta cero en los conteos titulares.
- Muestreo propio de Jarvis hoy, sin delegar: Project Nox manga
  (`index.min.json` en su rama `repo`) = **1922 paquetes · 152 con
  `lang == "es"` · 223 con alguna fuente en español · 228 fuentes `es`**;
  LNReader oficial (`plugins/v3.0.0/.dist/plugins.min.json`) =
  **394 plugins · 25 con `lang == "Español"`**. Ambos coinciden al número
  con las fichas de las tres variantes.
- Matriz de siete reglas aplicada tal como la fijó la Fase A (§3): marca
  comprobada el día del barrido; paquete dedicado preferente declarado;
  catálogo vivo; duplicados contados una vez citando sedes; espejos como
  un upstream con dos sedes; agregador `amrkmn/x` fuera del ranking por
  derivado; contenido y procedencia declarados por ficha.

## 3 · Compuertas (ejecutadas y leídas por Jarvis)

- **META — validador oficial** (`../entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py <META> archivo --minimo 0 --maximo 48000`):
  **VERDE** (47805 caracteres).
- **Pública y PRIVADA — compuerta de la casa** (`tools/manual_gate.py --pieza`):
  **ROJO declarado con un único fallo: M11, banda de longitud** (71571 y
  76801 caracteres; banda máxima 70000). Ningún otro criterio falla en
  ninguna de las dos. Es la vía «ROJO declarado, nunca silenciado» que
  prevé el acta de la Fase A (§3, criterio iii): recortar la pública
  rompería su integridad preservada y recortar la PRIVADA exigiría
  retirar fichas que el plan manda conservar íntegras. La serie ya tiene
  piezas largas con esta misma banda excedida (p. ej. la 22).
- La META no se juzga con la compuerta manual: su contrato en la serie es
  el validador oficial de arriba (en verde), como en las META 01–24.

## 4 · Incidencias y cierre de la convención sin dominios

- La corrida de Fase B anterior murió por cuota **tras escribir el
  borrador público** (que quedó sin commitear): la afirmación de que murió
  «antes de escribir nada» quedó corregida en la verificación del export
  de las 07:31:59. Esta Fase B parte de ese borrador, no de cero.
- Norma del dueño de las 07:50: nada de builds delegados. La tarea de la
  META quedó detenida a mitad de camino (fichero en 48790 caracteres, aún
  en rojo por C12) y Jarvis la cerró en persona hasta el verde medido.
- **META 21 alineada sin dominios** en esta misma pasada: su ficha de
  Syncthing-Fork nombraba la antigua ruta con el dominio
  `github.com/Catfriend1/syncthing-android`; ahora se nombra solo la ruta
  por propietario y repositorio (`Catfriend1/syncthing-android` →
  `researchxxl/syncthing-android`), convención ya aplicada en la META 16
  corregida y en la nueva META 25. Medida tras el cambio: 47943
  caracteres, SHA-256
  `30a2904b80664bb2e62e36cb85c88c7cb2987537754974f53eca32f995aa20bd`,
  validador oficial **VERDE** (ejecutado por Jarvis antes y después).
  Ningún otro contenido de la pieza 21 cambia.

## 5 · Docs vivos

Añadida la línea fechada del cierre del paso 12 al addendum del 2027-01-01
del `README.md` y los dos bullets correspondientes (pieza 25 y META 21
sin dominios) a la sección `[3.1.1]` del `CHANGELOG.md`, sin reescribir
ninguna línea anterior.

---

*Acta de taller (no publicación del molde). Ninguna fila recomienda
instalar nada. Cada conteo caduca con el primer push posterior de su
sede: reabre el índice de cada sede el día que vayas a citarlo.*
