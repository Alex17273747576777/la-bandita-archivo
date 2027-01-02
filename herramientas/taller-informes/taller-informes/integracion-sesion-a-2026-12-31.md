# Integración de la sesión A · 2026-12-31

**Rama:** `fork/14-brujula` · **HEAD inicial:** `d60155c9e9d0fe8c0e270541f4abd26ebc16d2d8` · **Ámbito:** decisiones A1–A4 aprobadas. Este informe sirve a quien edita o valida las publicaciones; no presenta los repositorios como recomendación universal.

## Método Feynman

- **En palabras simples:** se añadieron referencias cortas donde ayudan a comparar lectores y extensiones por formato y compatibilidad. Se distingue el lector que abre archivos, el cliente de anime y el catálogo que enumera extensiones. Una lista no demuestra que cada extensión funcione o sea segura.
- **Ejemplo:** para leer un CBZ, primero se comprueba que el lector soporte CBZ e imágenes y que permita exportar; por separado se conserva el respaldo de la colección. La app y el respaldo resuelven problemas distintos.
- **Lo que aún no sé / preguntas:** no se verificó en un dispositivo cada formato, cada permiso ni el funcionamiento de las extensiones listadas. La siguiente comprobación, si se quiere recomendar una combinación concreta, es probarla con un archivo de muestra y una extensión identificada, en la versión vigente de la app.
- **Verificado así:** brief y encabezados cotejados en este checkout; repositorios oficiales abiertos el 2026-12-31; licencia AGPL-3.0 de Project Nox constatada en la ficha del repositorio; validador `validar_publicacion.py` ejecutado sobre cada variante tocada; `git diff --check` y conteos de diff medidos localmente.

## Tabla de integraciones

Las líneas indicadas son los encabezados objetivo y, tras la flecha, la línea de la nota añadida en pública / PRIVADA / META. Las variantes META conservan su recorte: no se añadió URL visible allí, de acuerdo con «Compartir sin enlaces».

| Decisión | Encabezado y líneas pública / PRIVADA / META | Ficheros por variante | Resumen añadido | Enlace y verificación | Validador |
|---|---|---|---|---|---|
| A1 | 196 «Reproducir en cualquier dispositivo (codecs)»: 279→337 / 279→337 / 284→342 | `12-tu-biblioteca.md`, `12-tu-biblioteca-PRIVADA.md`, `12-tu-biblioteca-META.md` | Caso de páginas de manga/cómic en imagen o CBZ, elección por formato/exportación y separación respecto al códec de vídeo. | ShinKu: https://github.com/Harrys-HQ/ShinKu · 2026-12-31; repo público oficial, carga y página de licencia Apache-2.0 visibles. META omite URL por recorte. | Pieza 12: tres variantes VERDE (META con `--minimo 0`). |
| A1 | 206 «CBZ y compresión de capítulos»: 808→863 / 808→863 / 813→868 | `12-tu-biblioteca.md`, `12-tu-biblioteca-PRIVADA.md`, `12-tu-biblioteca-META.md` | ShinKu como lector a evaluar por CBZ, imágenes, exportación y permisos; no duplica el procedimiento de respaldo. | ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URL por recorte. | Pieza 12: tres variantes VERDE (META con `--minimo 0`). |
| A1 | 218 «Una extensión por dentro»: 403→462 / 403→462 / 410→469 | `13-extensiones-y-fuentes.md`, `13-extensiones-y-fuentes-PRIVADA.md`, `13-extensiones-y-fuentes-META.md` | Distingue lector ShinKu de extensión y evita inferir estado de una fuente. | ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URL por recorte. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |
| A1 | 219 «Tu primera extensión mínima»: 463→533 / 463→533 / 470→540 | Las tres variantes de `13-extensiones-y-fuentes`. | Añade criterios de formatos, compatibilidad y exportación para manga/cómic; no recomienda instalar una extensión por compatibilidad nominal. | ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URL por recorte. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |
| A1 | 220 «Depurar una extensión»: 534→594 / 534→594 / 541→601 | Las tres variantes de `13-extensiones-y-fuentes`. | Separa compatibilidad del lector del estado real de la fuente. | ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URL por recorte. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |
| A3 | 221 «El repositorio de extensiones por dentro»: 595→656 / 595→656 / 602→663 | Las tres variantes de `13-extensiones-y-fuentes`. | Limita la mención a `ProjectNox-org/anime-extensoes` como catálogo descrito de extensiones compiladas de anime; quita aseveraciones no verificadas sobre índices adicionales y su URL de ejercicio. | Project Nox: https://github.com/ProjectNox-org/anime-extensoes · repo, README, enlace y licencia AGPL-3.0 revisados 2026-12-31. La ficha enlaza al repositorio oficial y a su licencia. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |
| A1 | 222 «Firmas y actualizaciones de extensiones»: 657→708 / 657→708 / 664→715 | Las tres variantes de `13-extensiones-y-fuentes`. | Diferencia la compatibilidad del lector de la identidad, versión y firma de la extensión. | ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URL por recorte. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |
| A1 + A2 | 223 «Extensiones de novela y de anime»: 709→762 / 709→762 / 716→769 | Las tres variantes de `13-extensiones-y-fuentes`. | Ejemplos acotados: AniZen para el caso anime y ShinKu para manga/cómic; sin promesa de disponibilidad de fuentes. Fecha expresa 2026-12-31. | AniZen: https://github.com/salmanbappi/AniZen · repo y README revisados 2026-12-31; el README lo describe como cliente Android de anime/películas. ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URLs por recorte. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |
| A1 | 224 «Seguridad: qué puede hacer una extensión maliciosa»: 763→820 / 763→820 / 770→827 | Las tres variantes de `13-extensiones-y-fuentes`. | Aclara que repositorio y lector no avalan el código ni la seguridad de extensiones de terceros. | ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URL por recorte. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |
| A1 | 225 «Cómo se reporta una extensión rota»: 821→882 / 821→882 / 828→889 | Las tres variantes de `13-extensiones-y-fuentes`. | Sugiere separar lector, formato, extensión y procedencia al reportar; recuerda revisar permisos sin avalar terceros. | ShinKu: https://github.com/Harrys-HQ/ShinKu · verificado 2026-12-31. META omite URL por recorte. | Pieza 13: tres variantes VERDE (META con `--minimo 0`). |

## Resultado por pieza y variante

Se ejecutó el validador externo del repo con plataforma `archivo`. En META se pasó `--minimo 0` porque sus recortes declarados dejan la publicación por debajo del mínimo de 50.000 caracteres; los demás controles y el tope siguen activos.

| Pieza / archivo | Resultado |
|---|---|
| 12 · pública (`publicaciones/12-tu-biblioteca.md`) | VERDE · 51.843 caracteres |
| 12 · PRIVADA (`publicaciones/12-tu-biblioteca-PRIVADA.md`) | VERDE · 51.895 caracteres |
| 12 · META (`publicaciones/12-tu-biblioteca-META.md`) | VERDE · 48.063 caracteres · `--minimo 0` por recorte META |
| 13 · pública (`publicaciones/13-extensiones-y-fuentes.md`) | VERDE · 52.299 caracteres |
| 13 · PRIVADA (`publicaciones/13-extensiones-y-fuentes-PRIVADA.md`) | VERDE · 52.423 caracteres |
| 13 · META (`publicaciones/13-extensiones-y-fuentes-META.md`) | VERDE · 49.021 caracteres · `--minimo 0` por recorte META |

## No aplicado

- **A3, normalización global de toda mención a Project Nox:** quedó aplicada la integración nueva solo en 221 y se retiraron afirmaciones antiguas de Nox dentro de 218 y 223. Permanecen menciones históricas en unidades posteriores fuera del alcance autorizado (por ejemplo, los bloques que comienzan en las líneas 1080 y 1235 de pública/PRIVADA, y 1087 y 1242 de META). No las edité porque la instrucción prohíbe tocar unidades fuera de 196, 206 y 218–225. Por eso el cambio sí limita el contenido nuevo de esta sesión, pero no deja toda la pieza libre de menciones antiguas; hace falta una autorización separada para armonizar esos bloques.
- **Enlaces visibles en META:** no se añadieron URLs nuevas a esas variantes porque su recorte dice «Compartir sin enlaces». El nombre y la fecha se conservan sin hipervínculo, y las URLs completas están en las listas de enlaces pública/PRIVADA.

## Verificación final

- **Repositorios y enlaces:** las tres URLs oficiales resuelven al repositorio correspondiente en GitHub al 2026-12-31. ShinKu aparece como repositorio público de Harrys-HQ y enlaza Apache-2.0; AniZen aparece como repositorio público de salmanbappi y su README describe un cliente Android de anime/películas; Project Nox aparece bajo `ProjectNox-org`, su README describe el catálogo y GitHub muestra AGPL-3.0.
- **Moldes usados:** `00-MOLDE-MEJORADO.md` del checkout y `/data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py`.
- `git diff --check`: limpio.
- `wc -m taller-informes/integracion-sesion-a-2026-12-31.md`: 9.202 caracteres.
- Commit: pendiente de registrar; no se hará push.

La pregunta de edición que queda abierta para una revisión futura es práctica: ¿qué combinaciones concretas de lector, formato y extensión se probarán en dispositivo antes de describir compatibilidad observada?
