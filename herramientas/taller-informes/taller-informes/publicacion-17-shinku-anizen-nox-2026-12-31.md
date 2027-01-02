# Informe de publicación 17 · ShinKu, AniZen y Project Nox

**Fecha:** 31 de diciembre de 2026
**Repositorio:** `guia-bandita` · rama `fork/14-brujula`
**Lector previsto:** quien decide si evaluar un lector de manga, un cliente Android de video o un catálogo de extensiones.
**Prueba única:** la pieza reduce una mala elección al separar tareas, procedencia y derechos, y evita que una ficha de proyecto se lea como garantía de contenido, seguridad o disponibilidad.

## En palabras simples

ShinKu, AniZen y Project Nox no son tres aplicaciones que hagan lo mismo: uno se presenta como lector de manga e imagen, otro como cliente de anime en video, y el tercero es un catálogo que una app compatible puede consultar. La recomendación cambia con la tarea. Antes de instalar, hay que verificar quién publicó el archivo y qué permiso tiene el contenido; si eso no queda claro, se pausa.

## Ejemplo

Una persona quiere leer cómics propios y también ver un video autorizado. Prueba el lector con unas pocas imágenes y el cliente con un archivo local. No instala un catálogo porque todavía no necesita consultar extensiones. Si después lo necesita, comprueba el formato que acepta su cliente y revisa cada extensión aparte. Así averigua qué capa le sirve sin mezclar una prueba de lectura con una promesa sobre un sitio de video.

## Lo que aún no sé / preguntas

- ¿Cómo se comportan las versiones citadas en teléfonos y versiones de Android distintos? No se construyeron ni instalaron las apps en esta tarea.
- ¿Qué sitios, obras y componentes están autorizados en cada uso particular? No se inspeccionó ningún sitio o extensión individual y no se ofrece dictamen legal.
- ¿Qué cliente consume correctamente los tres índices de Project Nox y cuándo se sincroniza en la práctica? El README documenta formatos y actualización, pero no se probó un cliente.
- ¿Qué repo representa hoy al ShinKu que aparece en el dossier local anterior? El dossier nombra `Alex17273747576777/ShinKu`; la página pública consultada es `Harrys-HQ/ShinKu`. Se citaron por separado sin inferir continuidad.
- ¿La versión observada sigue siendo la actual después del corte? Las versiones y ramas son perecederas; hay que abrir la fuente antes de cada instalación o recomendación.

**Siguiente verificación:** antes de una recomendación concreta, volver a abrir cada ficha oficial, registrar release/branch, fecha y licencia; si se pretende afirmar funcionamiento, probar un escenario acotado en un dispositivo identificado y anotar sus límites.

## Verificado así

### Lecturas previas

- Leído `00-MOLDE-MEJORADO.md` completo: cabecera/fecha en palabras, mapa de 5–12 secciones, «En una página», fichas, FAQ, lista recíproca de URLs, meme-firma-remate, notas fechadas, lo que se probó, veredicto, huecos y actualización. Aplicadas C8, C9, C10 y C11 del validador.
- Leído `taller-informes/normas-de-diseno.md`: regla de no parecer plantilla genérica, prioridad de evidencia y límites entre diseño, documentación y pruebas. Para esta pieza se trasladó como estructura de lectura clara, sin convertirla en diseño de interfaz.
- Leídos los dossiers locales `taller-informes/ShinKu.md` y `taller-informes/AniZen.md`, el brief `taller-informes/reuniones-fase4-completas-2026-12-31.md`, y dossiers de solo lectura del entorno de herramientas sobre ShinKu, incluidos `shinku-cimientos-por-funcionalidad-2026-12-31.md`, baseline, forks y propuestas relacionadas. Los hallazgos estáticos antiguos quedaron ligados a su contexto y no se atribuyeron como pruebas de los releases actuales.
- Leída la regla Feynman completa en `/data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/reglas/REGLA-APRENDIZAJE-UNIVERSAL-FEYNMAN-2026-12-31.md`: leer, anotar, reinterpretar, analizar, verificar y universalizar, más plantilla con palabras simples, ejemplo, huecos y evidencia.
- Leídas las tres variantes de la pieza 16. La pública conserva URLs explícitas y el cuerpo más amplio; la privada contiene el desarrollo íntegro y notas de trabajo/fuentes; META compacta para compartir, convierte fuentes a referencias por nombre y omite enlaces. Se aplicó esa separación: pública con fichas y URLs, privada con cuaderno editorial ampliado, META con resumen sin enlaces y recorte justificado.

### Fuentes públicas revisadas el 2026-12-31

- ShinKu, repo público, releases y licencia (además de la cabecera pública que mostraba 64 stars); https://github.com/Harrys-HQ/ShinKu ; https://github.com/Harrys-HQ/ShinKu/releases ; https://github.com/Harrys-HQ/ShinKu/blob/main/LICENSE . La página de releases mostraba 2.8.12 (21-dic-2026) y 2.8.13-preview.1 (22-dic-2026, preliminar). El README presenta el proyecto como fork para lectura de manga. La ficha registra el estado observado, no una prueba instalada.
- AniZen, repo, releases y licencia (cabecera de repo: 215 stars); https://github.com/salmanbappi/AniZen ; https://github.com/salmanbappi/AniZen/releases ; https://github.com/salmanbappi/AniZen/blob/master/LICENSE . Releases mostraba v1.2.1 publicada el 26-dic-2026. README lo describe como cliente personal Android de anime y películas. No se probó reproducción.
- Project Nox, repo, README de branch `repo` y licencia (cabecera: 12 stars; GitHub Topics reflejaba actualización 21-dic-2026): https://github.com/ProjectNox-org/anime-extensoes ; https://github.com/ProjectNox-org/anime-extensoes/blob/repo/README.md ; https://github.com/ProjectNox-org/anime-extensoes/blob/repo/LICENSE . README/árbol mostraban `index.pb`, `index.json`, `index.min.json`; licencia AGPL-3.0 del repo. El README describe sincronización al actualizar la lista en una app compatible. No se atribuyó estado a extensiones individuales.
- La comprobación fue documental, no un test HTTP automatizado ni comprobación de firma del APK. Las páginas oficiales citadas se abrieron el 31-dic-2026; el estado puede cambiar después.

### Evidencia local de forma y estado de Git

- Antes de redactar se verificó que no existían archivos `publicaciones/17-*` en el repo.
- HEAD inicial: `06e920791f6758f5de4e07265bb1c6484af119d5`, rama `fork/14-brujula`. `git ls-remote --heads origin fork/14-brujula` devolvió ese mismo hash. El log también señalaba `origin/fork/14-brujula` y `gitlab/fork/14-brujula` en ese commit.
- Validador de solo lectura: `/data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py`.
- Las fichas incluyen los contadores ★ visibles en GitHub al corte (ShinKu 64, AniZen 215, Project Nox 12), versión/estado con fecha y licencia. En ShinKu y AniZen la página abierta no expuso la fecha de último commit; no se confundió con la fecha de release. Para Project Nox se halló en GitHub Topics «Updated Dec 21, 2026», pero no se recuperó el commit exacto de la branch `repo`. El hueco queda declarado en las fichas; la ficha no simula una fecha de push.
- URLs del cuerpo aparecen también en la sección de enlaces y las URLs de esa sección se citan en el cuerpo. META no trae enlaces ni tokens de dominio; la procedencia se conserva por nombre de proyecto y fecha.

## Tabla de variantes

Conteo `wc -m` del archivo UTF-8. Comandos de validación exactos (desde la raíz del repo):

| Variante / fichero | `wc -m` | Comando | Resultado |
|---|---:|---|---|
| Pública · `publicaciones/17-shinku-anizen-y-nox.md` | 80.588 | `python /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/17-shinku-anizen-y-nox.md archivo` | VERDE, todas las comprobaciones pasan |
| Privada · `publicaciones/17-shinku-anizen-y-nox-PRIVADA.md` | 78.637 | `python /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/17-shinku-anizen-y-nox-PRIVADA.md archivo` | VERDE, todas las comprobaciones pasan |
| META · `publicaciones/17-shinku-anizen-y-nox-META.md` | 61.622 | `python /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/17-shinku-anizen-y-nox-META.md archivo --minimo 0` | VERDE, todas las comprobaciones pasan |

Las dos primeras cumplen 50.000–84.000 caracteres. META queda bajo el mínimo de casa porque su función es el recorte compartible sin URLs; se usa `--minimo 0`, igual que el patrón de las variantes META existentes. El validador no mide calidad editorial ni verdad de una función: esas se limitaron en las secciones de método y huecos.

## Decisiones editoriales

- Se escribió una publicación autónoma 17, no una nota en piezas 12/13. El brief de Sesión A se usó como antecedente de límites por proyecto, sin editar ni añadir contenido a publicaciones anteriores.
- ShinKu se restringe a manga, cómic e imagen; AniZen, a anime/video; Project Nox, solo al catálogo publicado `anime-extensoes`.
- Se explican función, problema de hobby, fortalezas documentadas, límites, riesgos, primeros pasos, reseña/criterio condicionado y comparación sobre cuándo elegir uno, combinar capas o no usar ninguno.
- ShinKu: la discrepancia entre el dossier local anterior y el repo público consultado se declara; no se deduce identidad/transferencia entre ambos.
- AniZen: los cambios del release reciente se atribuyen a su changelog, no a una prueba de streaming.
- Project Nox: se describen los tres índices y la actualización según README, sin inventar compatibilidad universal ni estado de paquetes individuales. AGPL-3.0 se atribuye al repo cubierto por el archivo LICENSE, no a las obras o sitios externos.
- Privada: conserva la versión completa y suma un cuaderno de lectura sobre hechos/inferencias, procedencia, matriz para interpretar resultados y moderación de recomendaciones.
- META: resume las decisiones, omite URLs/dominios para compartirse sin enlaces y no carga la ficha completa; las fuentes quedan en pública y privada.
- Se dejaron fuera instrucciones para conseguir obras no autorizadas, APKs de terceros, mirrors, enlaces directos a extensiones, permisos no verificados, recomendaciones de extensiones individuales y promesas de seguridad/disponibilidad. No aportaban evidencia comprobada y podían confundir herramienta con permiso de contenido.
- El meme es original; la firma conserva literalmente el texto exigido; el remate es propio. La nota de verificación lleva fecha.

## Erratas

### Variantes de la pieza 17

Se revisaron ortografía, tildes, palabras adyacentes duplicadas y nombres propios en pública, privada y META. Búsquedas ejecutadas:

```sh
aspell --lang=es list < publicaciones/17-shinku-anizen-y-nox.md
aspell --lang=es list < publicaciones/17-shinku-anizen-y-nox-PRIVADA.md
aspell --lang=es list < publicaciones/17-shinku-anizen-y-nox-META.md
rg -n -i -P "\b(\w+)\s+\1\b" publicaciones/17-shinku-anizen-y-nox.md publicaciones/17-shinku-anizen-y-nox-PRIVADA.md publicaciones/17-shinku-anizen-y-nox-META.md
rg -n -i 'ShinKu|Shin Ku|AniZen|Ani Zen|Project Nox|ProjectNox|La Bandita' publicaciones/17-shinku-anizen-y-nox.md publicaciones/17-shinku-anizen-y-nox-PRIVADA.md publicaciones/17-shinku-anizen-y-nox-META.md
```

**Resultado:** sin erratas verificables. Aspell señaló principalmente marcas, nombres propios, vocabulario técnico y términos en inglés/portugués; se revisaron como casos de diccionario, no se cambiaron por conjetura. La búsqueda de palabras repetidas no halló duplicaciones adyacentes.

### Líneas exactas agregadas en Sesión A y armonización Nox

Se inspeccionaron los añadidos de `a020c91` (inserciones en las seis variantes 12/13) y `06e9207` (armonización de las dos líneas Nox de las tres variantes 13). Comandos:

```sh
git show --format= --unified=0 a020c91 -- publicaciones/12-tu-biblioteca.md publicaciones/12-tu-biblioteca-PRIVADA.md publicaciones/12-tu-biblioteca-META.md publicaciones/13-extensiones-y-fuentes.md publicaciones/13-extensiones-y-fuentes-PRIVADA.md publicaciones/13-extensiones-y-fuentes-META.md | rg '^\+[^+]'
git show --format= --unified=0 06e9207 -- publicaciones/13-extensiones-y-fuentes.md publicaciones/13-extensiones-y-fuentes-PRIVADA.md publicaciones/13-extensiones-y-fuentes-META.md | rg '^\+[^+]'
```

**Resultado:** sin erratas en esas líneas; no se editaron publicaciones 12/13 y no se creó un segundo commit de erratas. La primera búsqueda contiene la redacción de manga/cómic y referencias de cliente; la segunda confirma los nombres `index.pb`, `index.json`, `index.min.json`, la precisión de catálogo de anime y la referencia a AGPL-3.0.

### Adaptación META y alcance de la pública

La META mantiene las secciones y el contenido sustantivo de la pública, retira URLs y transforma el cuaderno práctico repetido en una tabla de diez situaciones con su decisión comprobable. El recorte se declara en la nota final de META; 61.622 caracteres representan alrededor de 76% de la pública. El patrón 16-META también conserva el cierre completo, usa «Compartir sin enlaces» y declara la unidad omitida; el recorte de la 17 se aplica a material repetido, no a sus secciones centrales.

La pública no cambió su alcance: sigue tratando ShinKu como lector de manga/cómic/imagen, AniZen como cliente de anime/video y Project Nox solo como catálogo. Sí se corrigió el orden estructural del cuaderno que antes quedaba después del cierre: se colocó dentro de «Tutorial de evaluación en casa» (encabezado de nivel 3; casos y lentes bajaron a nivel 4) para que meme, firma y remate vuelvan a cerrar la variante. La privada conserva el mismo orden. No se eliminó ninguna de esas diez situaciones ni ninguno de los ocho lentes en las variantes completas.

## Verificación final y estado de entrega

La tarea se limita a cuatro archivos nuevos: tres variantes de la publicación y este informe. Se ejecutaron en la raíz las tres validaciones de arriba y `wc -m`; después del commit se volvió a ejecutar `git diff --check` y `git show --stat --oneline HEAD`.

```sh
git diff --check
wc -m publicaciones/17-shinku-anizen-y-nox.md publicaciones/17-shinku-anizen-y-nox-PRIVADA.md publicaciones/17-shinku-anizen-y-nox-META.md
python /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/17-shinku-anizen-y-nox.md archivo
python /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/17-shinku-anizen-y-nox-PRIVADA.md archivo
python /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/17-shinku-anizen-y-nox-META.md archivo --minimo 0
git show --stat --oneline HEAD
```

**Estado del validador:** VERDE en las tres variantes. **Límite documental:** las fechas exactas del último commit de ShinKu/AniZen y el commit exacto de la rama `repo` de Nox no se recuperaron de las vistas consultadas; están declaradas, no sustituidas por fecha de release. **Estado de prueba:** documental/estático; no equivale a uso de aplicación en dispositivo. `git diff --check` quedó limpio. `git show --stat --oneline HEAD` informó 4 archivos, 1.850 inserciones y solo los tres archivos de `publicaciones/17-*` más este informe. Commit local único, sin push; el hash vigente se reporta en la entrega final.
