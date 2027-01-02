# Reconstrucción del bloque 2 · pieza 20 · 31 de diciembre de 2026

## Feynman · plantilla completa

### En palabras simples

Una app puede llegar al teléfono por varias manos: quien escribe el código, quien lo compila, quien lo firma, quien mantiene la lista donde aparece y quien lo instala. Una tienda, un repositorio y una forja no hacen el mismo trabajo. Para decidir si confiar, hay que seguir el paquete hasta su origen y anotar qué prueba tenemos en cada paso.

### Ejemplo

Es como comprar una botella: el letrero del puesto dice quién la vende, la etiqueta quién dice haberla embotellado y el sello si alguien la abrió. Ninguna de esas cosas, por sí sola, prueba que el agua sea potable. En una app, la URL, el tag, el checksum y la firma ayudan con preguntas distintas; ninguna demuestra que el programa sea seguro en todo teléfono.

### Lo que aún no sé / preguntas abiertas

- No se inspeccionaron ni ejecutaron APK, ZIP, plugins o módulos; falta comprobar un artefacto concreto contra su firma y origen.
- No se hicieron builds reproducibles ni se observó el tráfico de red. La relación entre source, build y archivo instalado queda pendiente cuando el proyecto no la documenta.
- Algunos repositorios de extensiones no declaran licencia propia en la ficha consultada; no se puede heredar la licencia del host por asociación.
- No se verificó que un complemento funcione con una versión específica de app, sitio remoto, teléfono o ROM.
- Pregunta siguiente: ¿qué familia restante de temas SIN EQUIVALENTE permite volver a separar la fuente, el artefacto y el estado actual sin entrar en temas PARCIALES?

### Verificado así

Se confirmó el HEAD y las ramas remotas, se extrajo el corpus histórico fuera del repositorio con `git archive`, se contrastó cada fila elegida con el mapa y se leyeron títulos y contenido visible de los candidatos. El 31-dic-2026 se consultaron páginas oficiales de repositorios, tags, releases, README, manifests, licencias y documentación. El validador externo se ejecutó contra las tres variantes; también se midieron caracteres y se ejecutó el barrido de erratas. El corte describe páginas y anuncios oficiales, no pruebas de binarios.

### Ciclo de aprendizaje aplicado

1. **Leer:** mapa completo, informe del bloque 1, pieza 19 en pública/PRIVADA/META, molde raíz, regla Feynman y páginas históricas seleccionadas desde el temporal.
2. **Anotar:** separar tienda, repo de paquetes, forja, catálogo de extensiones, manifest, gestor y artefacto; asociar a cada afirmación su URL y tipo de fuente.
3. **Reinterpretar:** el asunto común no es “una lista de APK”, sino qué persona o sistema responde por cada tramo desde descubrimiento hasta instalación.
4. **Analizar:** hechos (versión, fecha, licencia y avisos del autor) separados de inferencias (qué conviene comprobar) y de huecos (firma, build o ejecución no probadas).
5. **Verificar:** reabrir páginas oficiales el 31-dic-2026, corregir datos históricos que ya cambiaron y validar el texto final en disco.
6. **Universalizar:** antes de instalar algo, identifica su origen, quién lo empaquetó, cómo se reconoce el firmante y cómo se revierte. Sirve para apps, plugins y módulos; no reemplaza auditoría de seguridad ni asesoría legal.
7. **Explicar con Feynman:** explicación simple y ejemplo cotidiano arriba; las preguntas que la explicación no resuelve quedan escritas como huecos.
8. **Archivar:** commit local trazable en `main`, solo con los cuatro archivos pedidos y sin push, según instrucción expresa de esta tarea.

### Regla universal aprendida

No se confía en un paquete por el nombre que muestra una tienda. Se sigue su procedencia hasta el proyecto, se identifica quién produjo y firmó el artefacto, y se registra qué parte no se pudo verificar. La regla deja de bastar cuando se necesita análisis de seguridad, compatibilidad real o conclusión legal: esas preguntas exigen pruebas específicas.

## Elección del cluster

El cluster fijado es **distribución, repositorios y procedencia de paquetes Android**. Las filas elegidas recorren el mismo arco: descubrir una app o extensión, llegar al repositorio que la describe, distinguir código de artefacto, revisar versión/licencia/firma y decidir qué hueco queda antes de instalar. Las tiendas, los repositorios de plugins y las listas de módulos se incluyen porque todos median el paso de descubrir a descargar, aunque sus funciones y niveles de riesgo no sean iguales.

La selección se hizo desde las filas marcadas SIN EQUIVALENTE y se cotejó el título y contenido de los ficheros históricos; no se heredaron cifras, URLs de paquetes, rankings, diagnósticos ni estados antiguos. Servicios de casa se dejó fuera porque el mapa los marca PARCIAL. Los dos pares de versiones viejas (tiendas de APK y almacenes de extensiones) son filas distintas del mapa; la pieza las trata como variantes históricas del mismo subtema sin contar dos veces una recomendación actual.

## Tabla de cobertura y evidencia

Las líneas corresponden a `publicaciones/20-procedencia-paquetes-android.md`, con numeración de la versión entregada.

| Tema viejo SIN EQUIVALENTE (fichero completo) | Tratamiento en pieza 20 (sección/línea) | Dato verificado el 31-dic-2026 | Fuente oficial |
|---|---|---|---|
| Tiendas de APK: la tienda legal, el letrero de mods y el reloj de 2027 — `archivo-viejo/contenido/piezas/01-tiendas-apk-legales-mods-reloj-2027-facebook-la-bandita-2026-09-15-dominicano-es.html` | “Tiendas, repositorios y forjas” y “Señales que no alcanzan”, líneas 41–51 y 141–151 | No se reusan advertencias/censos viejos. Se distingue curación, cliente de repos y forja; se dice que HTTPS, popularidad o un nombre no prueban autoría. | F-Droid Client, tags: `https://gitlab.com/fdroid/fdroidclient/-/tags`; documentación de firma Android: `https://source.android.com/docs/security/features/apksigning` |
| Tiendas de APK: la tienda con dueño, el letrero de mods y el reloj que ya está corriendo — `archivo-viejo/contenido/piezas/01-tiendas-apk-legales-mods-reloj-2027-whatsapp-la-bandita-2026-10-31-dominicano-es.html` | Capas de tienda y decisión reversible, líneas 41–65 y 153–166 | Se omiten listas o comparativas de mods. La fuente oficial de tags de F-Droid muestra v1.21.1 (21-oct-2024) como mayor etiqueta visible; metadatos F-Droid declaran GPL-3.0-or-later. | `https://gitlab.com/fdroid/fdroidclient/-/tags`; `https://gitlab.com/fdroid/fdroiddata/-/blob/master/metadata/org.fdroid.fdroid.yml` |
| Tiendas y repositorios medidos — `archivo-viejo/contenido/piezas/10-Las-tiendas-cincuenta-y-seis-repositorios-vivos-doce-mil-cuatrocientos-ochenta-y-siete-archivos-y-diez-sumas-de-comprobacion-Facebook-La-Bandita-2026-11-04-dominicano-ES.html` | F-Droid y repos configurables, líneas 53–65; capas, 29–39 | Se descartan 56 repositorios, 12.487 archivos y diez checksums del corte histórico. Se explica que contar paquetes no autentica uno concreto. | `https://gitlab.com/fdroid/fdroidclient/-/tags`; `https://gitlab.com/fdroid/fdroiddata/-/blob/master/metadata/org.fdroid.fdroid.yml` |
| La tienda que le sirve a tu app: repositorios clonados y leídos — `archivo-viejo/contenido/piezas/19-La-tienda-que-le-sirve-a-tu-app-quince-repositorios-clonados-y-leidos-hoy-ocho-que-sirven-y-siete-que-no-con-su-motivo-Facebook-La-Bandita-2026-11-05-dominicano-ES.html` | “F-Droid y repositorios añadidos”, “Comprobar identidad”, líneas 53–65 y 129–139 | No se transfieren los resultados históricos de 15 repos. Una fuente añadida tiene operador y política propios; hay que seguir índice, asset y firma por separado. | F-Droid Client y metadatos: `https://gitlab.com/fdroid/fdroidclient`; `https://gitlab.com/fdroid/fdroiddata/-/blob/master/metadata/org.fdroid.fdroid.yml` |
| Almacenes de extensiones: KeiSource y Abisource — `archivo-viejo/contenido/piezas/04-almacenes-de-extensiones-keisource-abisource-y-el-resurtimiento-del-manga-whatsapp-la-bandita-2026-10-15-dominicano-e.html` | “Catálogos de extensiones”, líneas 81–97 | El repo de artefactos Keiyoushi publicó Repository Update `de7742e` el 31-dic; el repo fuente declara Apache-2.0. No se repite la disponibilidad de fuentes vieja. | `https://github.com/keiyoushi/extensions/releases`; `https://github.com/keiyoushi/extensions-source` |
| Almacenes de extensiones: KeiSource y Abisource, snapshot anterior — `archivo-viejo/contenido/piezas/04-almacenes-de-extensiones-keisource-abisource-y-el-resurtimiento-del-manga-facebook-la-bandita-2026-09-22-dominicano-e.html` | “Catálogos de extensiones”, líneas 81–97 | La página de releases hoy muestra `de7742e`, generado el 31-dic y asociado a fuente `extensions-source@de7742e`; ese estado reemplaza snapshots viejos. | `https://github.com/keiyoushi/extensions/releases`; `https://github.com/keiyoushi/extensions-source` |
| Catálogo de extensiones Keiyoushi — `archivo-viejo/contenido/piezas/23-keiyoushi-catalogo-extensiones-mihon-variantes-facebook-La-Bandita-2026-11-07-dominicano-ES.html` | “Catálogos de extensiones”, líneas 83–89 | Código Apache-2.0 en `extensions-source`; builds se publican en repo aparte. Compatibilidad de host/API se trata como requisito, no como resultado probado. | `https://github.com/keiyoushi/extensions-source`; `https://github.com/keiyoushi/extensions/releases` |
| Yuzono anime extensions — `archivo-viejo/contenido/piezas/24-Yuzono-anime-extensions-para-Animiru-y-Anikku-Facebook-La-Bandita-2026-11-07-dominicano-ES.html` | “Catálogos de extensiones”, líneas 90–97 | Repo oficial muestra Apache-2.0 y documenta requisito de API/lib en CONTRIBUTING; no se encontró release numerada para llamarla versión estable actual. | `https://github.com/yuzono/anime-extensions`; `https://github.com/yuzono/anime-extensions/blob/master/CONTRIBUTING.md` |
| LNReader plugins — `archivo-viejo/contenido/piezas/29-LNReader-lnreader-plugins-extensiones-novelas-Facebook-La-Bandita-2026-11-07-dominicano-ES.html` | “Catálogos de extensiones”, líneas 91–97 | LNReader v2.1.5 Latest (06-dic); el repo plugins documenta manifest y publicación automatizada en branch `plugins`; repo MIT. | `https://github.com/LNReader/lnreader/releases`; `https://github.com/LNReader/lnreader-plugins`; `https://github.com/LNReader/lnreader-plugins/blob/master/docs/docs.md` |
| CloudStream/MegaRepo y similitud de repositorios — `archivo-viejo/contenido/piezas/30-Cloudstream-MegaRepo-self-similarity-repositorio-extensiones-Facebook-La-Bandita-2026-11-07-dominicano-ES.html` | “CloudStream”, líneas 99–111 | CloudStream v4.9.1 estable (09-nov) marcada Latest y prerelease build 25-dic; declara GPL-3.0, sin providers de video por defecto y sin moderación/aval de extensiones externas; `extensions` tiene `repo.json`, sin licencia propia visible en ficha. | `https://github.com/recloudstream/cloudstream`; `https://github.com/recloudstream/cloudstream/releases`; `https://github.com/recloudstream/extensions`; `https://github.com/recloudstream/extensions/blob/master/repo.json` |
| Cartelero de root — `archivo-viejo/contenido/piezas/88-el-mapa-awesome-android-root-el-cartelero-del-root-facebook-la-bandita-2026-10-29.html` | “Root: MMRL, Modules Manager y los carteleros”, líneas 113–127 | Release 7.2 publicada 26-dic y marcada Latest; repo dice MIT. Se explica que un índice de proyectos no autentica cada destino. | `https://github.com/awesome-android-root/awesome-android-root/releases`; `https://github.com/awesome-android-root/awesome-android-root` |
| MMRL / tienda de módulos — `archivo-viejo/contenido/piezas/83-la-tienda-de-modulos-mmrl-el-estante-del-root-con-ley-facebook-la-bandita-2026-10-29.html` | “Root”, líneas 113–127 | MMRL v34412 Latest, publicada 13-dic; GPL-3.0. La versión pertenece al gestor y no al módulo indexado. | `https://github.com/MMRLApp/MMRL/releases`; `https://github.com/MMRLApp/MMRL` |
| Obtainium / tienda sin tienda — `archivo-viejo/contenido/piezas/111-la-tienda-sin-tienda-obtainium-y-las-actualizaciones-desde-la-forja-facebook-la-bandita-2026-10-29.html` | “Obtainium y Komi Store”, líneas 67–79 | Obtainium v1.7.6, 18-dic, GPL-3.0; README reconoce que scraping de páginas puede romperse cuando cambia HTML. | `https://github.com/ImranR98/Obtainium/releases`; `https://github.com/ImranR98/Obtainium` |
| Komi Store / tienda sobre forjas — `archivo-viejo/contenido/piezas/117-la-tienda-sobre-las-forjas-komi-store-y-el-fenomeno-de-las-20000-facebook-la-bandita-2026-10-29.html` | “Obtainium y Komi Store”, líneas 73–79 | Komi Store v1.9.4 Latest, publicada 24-oct; Apache-2.0. No se reutiliza el conteo viejo de estrellas. | `https://github.com/komi-store/komi-store/releases`; `https://github.com/komi-store/komi-store` |
| Modules Manager / cartel de LSPosed — `archivo-viejo/contenido/piezas/123-modules-manager-el-cartelero-de-lsposed-que-nacio-la-semana-pasada-facebook-la-bandita-2026-10-29.html` | “Root”, líneas 113–127 | Modules Manager v2.3.2 Latest, publicada 07-dic; GPL-3.0. App cliente y catálogo índice no equivalen a revisión del módulo. | `https://github.com/rushiranpise/lsposed-modules-manager/releases`; `https://github.com/rushiranpise/xposed-modules` |

Las filas 01 y los dos snapshots de almacenes de extensiones son ficheros distintos del mapa, pero representan dos pares de variante/revisión del mismo tramo. Se incluyen para que cada archivo cubierto quede explícito; el recuento de saldo descuenta quince filas, no duplica repositorios ni recomienda dos veces un producto.

## Estado del mapa tras el bloque

El mapa base, tras Bloque 1, deja **193 SIN EQUIVALENTE**, **157 PARCIALES** y **5 CON EQUIVALENTE**. Esta pieza cubre 15 filas SIN EQUIVALENTE; el saldo aritmético es **178 SIN EQUIVALENTE**, **157 PARCIALES** y **5 CON EQUIVALENTE**. No se reclasificó ninguna fila PARCIAL o CON. Los números son filas del mapa, no cantidad de productos.

### Propuesta del siguiente bloque

Elegir otra familia entre las 178 filas SIN EQUIVALENTE que conserve afinidad real y deje fuera cualquier PARCIAL. Primero leer títulos y contenido histórico desde el temporal; luego revalidar fuentes actuales y elegir 10–15 filas. Mantener sin mezclar audio de pieza 19, bolsillo de pieza 18, servicios de casa marcados PARCIAL y este arco de distribución Android.

## Conteos y validación

Rango de casa: pública y PRIVADA entre 50.000 y 84.000 caracteres. META sin URLs y con recorte declarado entre 60 % y 95 % de la pública.

| Archivo | wc -m | Resultado esperado |
|---|---:|---|
| `publicaciones/20-procedencia-paquetes-android.md` | 54.976 | 50.000–84.000 |
| `publicaciones/20-procedencia-paquetes-android-PRIVADA.md` | 61.625 | 50.000–84.000 |
| `publicaciones/20-procedencia-paquetes-android-META.md` | 49.721 | 90,6 % de pública, sin URLs |

Pasada final del validador externo:

```text
$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/20-procedencia-paquetes-android.md
20-procedencia-paquetes-android.md: 54976 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/20-procedencia-paquetes-android-PRIVADA.md
20-procedencia-paquetes-android-PRIVADA.md: 61625 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/20-procedencia-paquetes-android-META.md --minimo 0
20-procedencia-paquetes-android-META.md: 49721 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
```

## Barrido propio de erratas

Se revisaron nombres propios (F-Droid, Obtainium, Komi Store, Keiyoushi, Yuzono, LNReader, CloudStream, MMRL, Modules Manager, Awesome Android Root), versiones, fechas, licencias, tildes, repeticiones y URLs. `aspell -l es` marcó nombres de producto, extensiones técnicas, nombres de branch/tag y palabras incorporadas del vocabulario informático; revisión contextual no encontró error ortográfico en prosa. Regex de palabras consecutivas duplicadas: 0 en pública, 0 en PRIVADA, 0 en META. Lista de nombres propios mal escritos definida para el barrido: 0 coincidencias en cada variante. URLs repetidas en la lista final: 0; META: 0 URLs. No se detectaron frases tipo «X X» duplicadas.

Durante la verificación se corrigieron datos de estado que habían quedado viejos en la primera composición: Keiyoushi ahora apunta a la actualización oficial `de7742e` del 31-dic; Awesome Android Root ahora cita la release 7.2 del 26-dic; F-Droid Client se corrigió de la versión mal atribuida 1.18.0 a la etiqueta oficial v1.21.1 del 21-oct-2024, que es la mayor visible al corte, con licencia GPL-3.0-or-later según metadatos oficiales. La corrección se reflejó en las tres variantes antes de validar.

## Límites y estado de trabajo

Análisis documental/estático, sin builds, instalación ni pruebas en dispositivo. No se verificaron firmas criptográficas de APK, checksums de paquetes concretos, compatibilidad con una ROM, ni funcionamiento de extensiones. Las páginas oficiales pueden cambiar tras el corte; no hay mecanismo de vigilancia futura. El commit será local y solo incluirá las tres variantes y este informe, sin push.
