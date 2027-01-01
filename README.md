# La Bandita — casa de reglas y archivo medido

*Una casa que verifica antes de recomendar. Todo dato que aparece aquí tiene fecha, método y evidencia; lo que no se pudo medir se declara hueco, nunca se rellena.*

*Corte de estas cifras: **1 de diciembre de 2026, 02:15 UTC** (22:15 AST del 30-nov). El bloque del 30-nov que sigue se conserva como lo que fue; las cifras de este corte van marcadas.*

**TL;DR —** desde el **15 de noviembre de 2026** este repositorio es una **casa de reglas y un archivo medido**; desde el **29 de noviembre de 2026** la serie de publicaciones está **reabierta con un canal vivo** (`es-dominicano`) y dos piezas escritas y en verde (02 y 03), la 02 publicada y la 03 lista. Las series viejas siguen retiradas y su ausencia está declarada. Todo lo que se declara aquí se comprueba con un comando: **21 compuertas, `fallos: NINGUNO`, 110 pruebas** y la integración continua en verde (`make verificar`). Con prisa: `make doctor`. A leer: `guia-maestra/`. A auditar: `ARQUITECTURA.md` y `REGLAS/INDICE-DE-REGLAS.md`.

**Addendum del 2027-01-01 (cierres verificados; no reescribe el corte del 1-dic) —** el repositorio remoto `guia-bandita` ya no existe: GitHub lo borró el dueño el **2027-01-01** y GitLab lo tiene en `deletion_scheduled-90889230` (purga en curso), con su copia local retirada. Su contenido publicado vive en este repositorio, `la-bandita-archivo` (la carpeta `guia-bandita/` de aquí es la copia importada y conservada, no un repo vivo); el historial viejo quedó en la rama `guia-bandita-historial-2026-12-31`. La **META 16** quedó corregida y en verde: **47650 caracteres** en `cd9e94dfa` (partes 303-311 restauradas). La **auditoría del bloque B** quedó sincronizada en `cd7f51f4b` (`taller-informes/AUDITORIA-META-2027-01-01-bloque-B.md`), ya no solo en local. El **2027-01-01** se cerró la **auditoría META por pieza** de las 38 variantes (`583dede8e`): 32 VERDE sin tocar y 6 corregidas solo en la declaración de su nota de recorte (01 en ambas ubicaciones, 03 en ambas, 18 y 20), todas ≤48000 caracteres y con el validador oficial en verde; acta en `taller-informes/AUDITORIA-META-POR-PIEZA-2027-01-01.md`. El **2027-01-01** se cerró el **paso 12 (Fase B)** con la **pieza 25** de extensiones en español de manga, anime y novela: tres variantes (pública; META de 47805 caracteres, validador oficial en verde y sin dominios; PRIVADA de archivo, compuerta de la casa en ROJO declarado solo por banda de longitud), con recontado de índices el mismo día y acta en `taller-informes/PASO-12-FASE-B-PIEZA-25-2027-01-01.md`. En la misma pasada, la META 21 se alineó a la convención sin dominios y quedó en verde. El **2027-01-01** se cerró además la **verificación de publicaciones y organización** (118/118 ficheros en verde con el validador oficial; informe en `taller-informes/VERIFICACION-PUBLICACIONES-2027-01-01.md`) y la **reconstrucción del bloque 5** con la **pieza 26** de biblioteca propia fuera del teléfono (tres variantes en verde con el validador oficial y la compuerta de la casa; acta en `taller-informes/reconstruccion-bloque5-pieza26-2027-01-01.md`). El **2027-01-01** se cerró además la **limpieza Nox** (retiro de la sección «Cobertura de formatos» anexada en 70 publicaciones, `5a7140591`, y del bloque «Censo del Proyecto Nox» anexado en 55 no relacionadas, `1b07685ca`; conservados los 19 archivos relacionados y las secciones legítimas de la 25 pública y la 27), el **enriquecimiento de la pieza 27** de Hikari (`825f14292`: fichas por ecosistema y por generación, conteos propios de los repos oficiales de extensiones —205 `.hiki` y 34 `.cs3`— y huecos declarados; sus variantes META/PRIVADA quedan pendientes declaradas dentro de la propia pieza), y se abrió el **Mega-Censo Unificado** (esquema v1.0 `7845a5a81` y mega-documento en consolidación `de10337d5` en `docs/`; auditoría Paso 1 de este repo en curso en segundo plano).

---

## El retiro del 15 de noviembre y la reapertura del 29

El **15 de noviembre de 2026** se borraron por orden del dueño las 458 publicaciones de
`Arena-Reimagined/01-PUBLICACIONES/`; el **29 de noviembre** la serie se reabrió con **un solo canal
vivo** (`es-dominicano`) y **dos piezas medidas**: la 02, sobre la auditoría de una tienda ajena, y la
03, sobre treinta programas nacidos en los últimos cuatro meses. Las piezas retiradas siguen
retiradas: `docs/bandas.json` lo declara canal por canal (`_vivo`, `_retirada`) y **G19** cierra si lo
declarado no coincide con el árbol. La constancia está en el CORAZON («ADDENDUM DE RETIRO» y «NOTA DE
REAPERTURA») y las actas del 29 y del 30 de noviembre.

Lo que se retira se conserva en el historial git y en los envíos congelados (`docs/envios/`); lo que
se publica, no se retoca.

La casa quedó en **tres capas vivas y un archivo**:

| Capa | Dónde | Qué contiene |
|---|---|---|
| **1 · Ley** | `CORAZON-LA-BANDITA.md` · `CIMIENTOS/` · `PROCESOS/` | Principios, precedencia, criterios obligatorios, manual de estilo; §14 sincronizado con las bandas |
| **2 · Medida operativa** | `REGLAS/INDICE-DE-REGLAS.md` · `docs/bandas.json` · `Makefile` · `tools/vara.py` · `tools/vara_idiomas.py` | Índice de reglas fechado, presupuesto y paquete mínimo por canal, **21 compuertas** (G0–G19, G24) y G20–G23, ritual de sellado |
| **3 · Habilidades** | `SKILLS/` · `Arena-Reimagined/HABILIDADES/` · `ENTORNO-DE-TRABAJO/` | Habilidades ejecutables, entorno con su LEEME de supervivencia, registro de fallas y contraparches, moldes por idioma |
| **Archivo** | `guia-maestra/` · `registry/` · `ARCHIVO-HISTORICO/` · `attestations/` | 70 fichas medidas en 12 capítulos, 6.864 fichas con payload crudo, la memoria por meses, sellos SHA-256 encadenados |

**Cambiar una regla cuesta cuatro pasos** (consta en `REGLAS/INDICE-DE-REGLAS.md`): nota fechada en CORAZON, `docs/bandas.json` sincronizado el mismo día, acta y resello si se toca material sellado, y entrada en el índice. No hay atajo.

---

## Estado hoy (corte del 1 de diciembre de 2026, 02:15 UTC)

| Qué | Valor del corte | Cómo se comprueba |
|---|---|---|
| Compuertas de la casa | 21 compuertas · `fallos: NINGUNO` · **110 pruebas** · CI en verde (24 pasos) | `make verificar` |
| Banditas por idioma | Canal vivo `es-dominicano`; `vara_idiomas` sin rojos | `python3 tools/vara_idiomas.py` |
| Norma Richard Feynman | 12 capítulos + 6 documentos normativos (4/4 pasos) | `python3 tools/feynman_verificar.py` |
| Fichas del registro | 6.864 válidas (con huella lógica SQL) | `python3 tools/registro_construir.py --verificar` |
| Sello | lote del día · **14.523 archivos** · huella encadenada a la anterior | `python3 tools/atestar.py --verificar` |
| Guía maestra | `guia-maestra/` · 12 capítulos · 70 fichas | `make medir-guia` |
| Piezas vivas | 02 (**18.491 car.**, publicada) y 03 (**17.974 car.**, lista), VERDE en `manual_gate`, con envío congelado | `python3 tools/manual_gate.py --verificar` |

Las cifras del lote vigente (fecha, archivos, huella y huella anterior) se leen de su JSON en `attestations/`: ningún número se escribe a mano donde un archivo puede decirlo.

---

## Arranque en tres comandos

```bash
make doctor      # ¿está todo en su sitio?
make verificar   # registro + sello + vara (G0-G17) + autoprueba → «fallos: NINGUNO»
make ayuda       # los destinos del Makefile, con una línea cada uno
```

No hace falta nada más que Python 3.11 o superior. Quien abre un turno de trabajo tiene seis reglas de supervivencia en `ENTORNO-DE-TRABAJO/LEEME-DEL-ENTORNO.md` —leer el checkpoint antes de empezar, `/var/tmp` no es persistencia, espejar ediciones el mismo turno, invocar los guiones con `bash`, overlay de sellos con glob completo, y sello local sólo con acta—. Las fallas y sus contraparches tienen registro propio y fechado: `ENTORNO-DE-TRABAJO/FALLAS-Y-CONTRAPARCHES.md`.

Las llaves viven **fuera del repositorio**, con permisos `600`. Ninguna herramienta las imprime ni las escribe en el árbol.

---

## Documentación, para quien llega

| Quiero… | Voy a |
|---|---|
| Entender cómo está hecho y por qué | [`ARQUITECTURA.md`](ARQUITECTURA.md) |
| Ver el índice de reglas y cómo se cambian | [`REGLAS/INDICE-DE-REGLAS.md`](REGLAS/INDICE-DE-REGLAS.md) |
| Ver las reglas vigentes de publicación y archivo | [`docs/REGLAS-DE-PUBLICACION-Y-ARCHIVO.md`](docs/REGLAS-DE-PUBLICACION-Y-ARCHIVO.md) |
| Aplicar el método Feynman (norma obligatoria) | [`docs/METODO-FEYNMAN-OBLIGATORIO.md`](docs/METODO-FEYNMAN-OBLIGATORIO.md) |
| Saber qué hace cada herramienta | [`docs/CODIGO.md`](docs/CODIGO.md) |
| Encontrar la traducción de rutas antiguas | [`MAPA-DEL-ARCHIVO.md`](MAPA-DEL-ARCHIVO.md) |
| Ver qué falta y qué está declarado | [`docs/TAREAS.md`](docs/TAREAS.md) |
| Encontrar un documento | [`docs/INDICE.md`](docs/INDICE.md) |
| Aportar algo | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Reportar un fallo de seguridad | [`SECURITY.md`](SECURITY.md) — en privado, 48 h |
| Saber qué cambió y cuándo | [`CHANGELOG.md`](CHANGELOG.md) |
| Convivir sin fricción | [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) |
| Pedir ayuda sin perder tiempo | [`SUPPORT.md`](SUPPORT.md) |

Los archivos de salud comunitaria siguen la práctica estándar de GitHub, las confirmaciones siguen [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/), el registro de cambios sigue [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) y la licencia por archivo sigue las prácticas de [REUSE](https://reuse.software/) de la FSFE. Adoptar la convención no es moda: es que otro pueda auditar sin preguntarnos nada.

---

## Procedencia, sin adornos

El historial git de una etapa anterior se perdió truncado por límites del entorno. El contenido se restauró **verificado por SHA-256** contra el catálogo sellado —cero fallos— y no como clon de la historia. Esa etapa está citada en `Arena-Reimagined/02-ARCHIVO/` y su manifiesto en `ARCHIVO-HISTORICO/MANIFIESTO-2026-10.md`. El historial posterior sí está completo en este repositorio, confirmación por confirmación.

---

## Licencias

| Qué | Licencia | Archivo |
|---|---|---|
| Código (`tools/`, flujos) | MIT | [`LICENSE`](LICENSE) |
| Contenido editorial (guía, docs) | CC BY-SA 4.0 | [`LICENSE-CONTENIDO`](LICENSE-CONTENIDO) |
| Datos y registro (fichas, censos) | CC BY 4.0 | [`LICENSE-DATOS`](LICENSE-DATOS) |
| Marca, nombre y sello de verificación | Reservados | [`NOTICE`](NOTICE) |

Los metadatos de proyectos de terceros se citan con fines de verificación y conservan la licencia de su origen. **Este archivo no relicencia código ajeno ni aloja paquetes de nadie.**

*La Bandita informa a partir de fuentes fechadas.*
