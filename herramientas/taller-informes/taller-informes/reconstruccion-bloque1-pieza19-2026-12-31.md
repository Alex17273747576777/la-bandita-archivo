# Reconstrucción del bloque 1 · pieza 19 · 31 de diciembre de 2026

## Feynman · plantilla completa

### En palabras simples

Escuchar desde un teléfono puede depender de un servicio ajeno, de archivos que ya tenemos, de un servidor que administramos o de feeds que otras personas mantienen. La app que muestra el botón de reproducir no necesariamente guarda la música ni controla si la fuente seguirá disponible. Por eso separamos cliente, catálogo, archivo y servidor antes de recomendar una herramienta.

### Ejemplo

Si una persona organiza canciones locales en Auxio y también usa Finamp para una biblioteca familiar, perder Auxio no debería borrar los archivos originales; perder el servidor sí puede cortar el acceso remoto, aunque Finamp continúe instalado. Una carpeta respaldada y una prueba de restauración muestran qué se conserva de verdad.

### Lo que aún no sé / preguntas abiertas

- No sabemos qué aplicación reproduce mejor en un teléfono concreto, qué códecs admite su ruta de audio ni cuánto consume.
- No probamos servicios, cuentas, radios, feeds, servidores ni APK.
- El mantenimiento de OuterTune puede cambiar después del anuncio del 1-feb-2026; no identificamos un sucesor formal.
- La firma y disponibilidad de artefactos en tiendas no se verificaron para cada app; tampoco se comparó binario con fuente.
- La siguiente pregunta del mapa es qué familia SIN EQUIVALENTE ofrece una afinidad fuerte y 10–15 temas que se puedan cotejar contra sus fuentes oficiales actuales.

### Verificado así

El inventario completo indica 367 temas: 205 SIN EQUIVALENTE, 157 PARCIALES y 5 CON EQUIVALENTE. Se relevaron los 205 nombres SIN para localizar familia de audio, se revisaron las rutas candidatas desde la rama histórica del mismo repo y se usaron las páginas oficiales consultadas el 31-dic-2026 para versiones, licencias y estados actuales. `git archive guia-bandita-historial-2026-12-31 archivo-viejo/contenido/piezas | tar -x -C "$TMPDIR/viejas19"` dejó la lectura vieja fuera del árbol de trabajo; no importó contenido histórico a `main`.

### Ciclo de aprendizaje aplicado

1. **Leer:** mapa, piloto 18, molde raíz, tres variantes de la pieza 18, regla Feynman y títulos/contenido de candidatos antiguos.
2. **Anotar:** cuatro rutas de escucha y sus dependencias; fuentes actuales, fecha, release, licencia o hueco.
3. **Reinterpretar:** el tema común no es “una lista de apps”, sino qué parte del audio controla el lector y qué parte depende de otra persona.
4. **Analizar:** hechos (release o aviso textual), inferencias (qué implica para una decisión) y opiniones (preferencia de reproductor) se mantienen separados.
5. **Verificar:** páginas de releases, README, licencia y discusión oficial al corte; validador, conteos y estado Git en disco.
6. **Universalizar:** antes de depender de una herramienta, identifica quién controla el contenido, qué dato se puede exportar y qué respaldo se puede restaurar; aplica a audio local, servidor y servicio remoto. No sirve como prueba de calidad ni sustituye una revisión legal.
7. **Explicar con Feynman:** la explicación simple y el caso cotidiano están arriba; las dudas se anotan en vez de rellenarse.
8. **Archivar:** commit local trazable, solo en `main` y sin push por instrucción explícita de esta tarea.

### Regla universal aprendida

Una app que reproduce algo no necesariamente controla ni conserva la fuente. Antes de confiarle una biblioteca, identifica dueño de los archivos, dueño del catálogo, exportación y restauración; después prueba una copia reversible. La regla deja de bastar cuando se necesita evaluación de seguridad, cumplimiento legal o compatibilidad de hardware, porque esas cuestiones exigen análisis o pruebas específicos.

## Elección del cluster

Se seleccionó **audio personal en Android**: clientes de catálogos remotos, reproductores de archivos propios, bibliotecas servidas desde casa y escucha de podcasts/radio. La afinidad real es el flujo de escucha y la conservación del acceso: cada rama depende de una fuente distinta y puede perderla de forma diferente. El bloque prioriza herramientas cuyo dueño, release, licencia o mantenimiento cambió; no agrupa por numeración del archivo. Se dejan fuera temas del mapa marcados PARCIAL y no se repite la computación de bolsillo de la pieza 18.

Los temas 02, 13, 14 y 18 de noviembre aparecen como ficheros muy pequeños de portada/metadatos; sus nombres orientan el subtema, pero no se usaron como cuerpo probatorio. Los ficheros largos se ojearon para distinguir clientes, inventarios, radio, biblioteca local y Finamp. La publicación nueva no reutiliza conteos, estados, ratings, URLs de streams ni párrafos viejos.

## Tabla de cobertura y evidencia

| Tema viejo SIN EQUIVALENTE (ruta completa) | Tratamiento en pieza 19 (sección y línea aproximada) | Dato revisado al 31-dic-2026 | Fuente oficial |
|---|---|---|---|
| `archivo-viejo/contenido/piezas/02-la-musica-que-no-se-cae-trece-repositorios-de-audio-medidos-hoy-dos-que-firman-y-once-que-te-piden-fe-facebook-La-Bandita-2026-11-07-dominicano-ES.html` | Catálogos remotos, líneas 55–83; cuatro caminos, 29–53 | Se descartan sus conteos; se explican clientes y backend. Metrolist 14.2.1 (26-dic), GPL-3.0; SimpMusic 2.9.0 y etapa beta declarada en README. | `https://github.com/MetrolistGroup/Metrolist`; `https://github.com/maxrave-dev/SimpMusic` |
| `archivo-viejo/contenido/piezas/13-El-audio-que-le-faltaba-al-kit-cincuenta-y-cuatro-programas-medidos-hoy-de-la-musica-propia-al-registro-de-lo-que-oyes-Facebook-La-Bandita-2026-11-04-dominicano-ES.html` | Cuatro caminos, podcast/radio y recomendaciones, líneas 29–53, 153–165, 366–374 | Archivo viejo de metadatos; no se reciclan 54 programas. AntennaPod 3.13.0 Latest (22-nov), GPL-3.0; sin pruebas de feed. | `https://github.com/AntennaPod/AntennaPod/releases`; README oficial |
| `archivo-viejo/contenido/piezas/14-Spotify-sin-Spotify-cuarenta-y-cinco-clientes-medidos-hoy-quince-nacidos-en-2026-tres-muertos-y-la-proporcion-de-firma-mas-alta-de-la-serie-Facebook-La-Bandita-2026-11-04-dominicano-ES.html` | Catálogos remotos, privacidad/licencias, líneas 55–83 y 182–189 | No se trasladan recuentos de clientes ni supuestos sobre firmas. SimpMusic GPL-3.0 con términos adicionales y estado beta; Metrolist GPL-3.0. | README/LICENSE/releases de ambos repositorios oficiales |
| `archivo-viejo/contenido/piezas/18-La-radio-y-el-directo-treinta-y-dos-piezas-medidas-hoy-el-enlace-que-dura-un-minuto-y-la-guia-que-hay-que-mantener-a-mano-Facebook-La-Bandita-2026-11-05-dominicano-ES.html` | Podcasts y radio, líneas 153–165, 285–299 | No se transportan sus 32 URLs ni se dice que una emisora esté viva. Se explica flujo temporal y RSS. | Documentación AntennaPod; no se incluye catálogo de streams |
| `archivo-viejo/contenido/piezas/50-la-discoteca-i-la-mina-de-las-231-facebook-la-bandita-2026-09-15-dominicano-es.html` | Cuatro caminos y elección, líneas 29–53 y 159–173 | Censo antiguo omitido. Se distinguen colección local, cliente y servidor. | README/release de Auxio, Finamp y documentación Jellyfin |
| `archivo-viejo/contenido/piezas/51-la-discoteca-ii-el-jugador-grande-y-la-mudanza-de-finamp-facebook-la-bandita-2026-09-15-dominicano-es.html` | Finamp/Jellyfin, líneas 125–137 y 267–275 | Finamp está bajo `finamp-app/finamp`; versión 1.1.0 (25-dic), licencia MPL-2.0. No se usa repo viejo como dirección vigente. | `https://github.com/finamp-app/finamp` y releases |
| `archivo-viejo/contenido/piezas/08-musica-foss-clientes-con-repo-simpmusic-bloquea-reempaques-whatsapp-la-bandita-2026-10-15-dominicano-es.html` | Catálogos remotos y ficha SimpMusic, líneas 67–75 | 2.9.0 documentada en diciembre; README declara etapa beta; GPL-3.0 más términos adicionales de sección 7. | README, LICENSE y actividad del repo oficial SimpMusic |
| `archivo-viejo/contenido/piezas/08-musica-foss-clientes-con-repo-facebook-la-bandita-2026-09-15-dominicano-es.html` | Catálogos remotos y ficha Metrolist, líneas 57–65 | 14.2.1 publicada 26-dic-2026; GPL-3.0 según LICENSE. | `https://github.com/MetrolistGroup/Metrolist/releases` y LICENSE |
| `archivo-viejo/contenido/piezas/21-musica-ii-los-diez-reproductores-y-la-biblioteca-que-nadie-te-devuelve-facebook-la-bandita-2026-11-02-dominicano-es.html` | Archivos locales/Auxio, líneas 105–115 y 263–273 | v4.1.5 publicada 04-ago-2026 y Latest en el corte; GPL-3.0-or-later. | `https://github.com/OxygenCobalt/Auxio/releases` y README |
| `archivo-viejo/contenido/piezas/08-musica-foss-clientes-con-repo-la-bandita-2026-09-22-dominicano-es.html` | OuterTune, líneas 93–103; estado de proyectos, líneas 327–333 | Aviso oficial de 1-feb-2026: no desarrollo activo de YTM salvo que alguien asuma el rol; no se afirma sucesor. | `https://github.com/OuterTune/OuterTune/discussions/1116` |
| `archivo-viejo/contenido/piezas/127-yumaplayer-y-la-musica-hibrida-spotify-descubre-youtube-suena-facebook-la-bandita-2026-10-29.html` | Catálogos remotos, subsección YumaPlayer híbrido, línea 85 | v1.3.0 Latest/estable, 23-dic-2026; GPL-3.0 del repo; claims de fuente/calidad no probados. | `https://github.com/MuwMx/YumaPlayer`; releases y README oficiales. |
| `archivo-viejo/contenido/piezas/23-la-sala-la-tele-que-no-depende-de-una-caja-servidor-clientes-y-reproductores-facebook-la-bandita-2026-11-02-dominican.html` | Servidor de casa, líneas 125–137 y 267–275 | Se separa cliente Finamp de servidor Jellyfin; no se midieron versiones compatibles ni acceso remoto. | `https://github.com/finamp-app/finamp`; `https://jellyfin.org/docs/` |

## Estado del mapa tras el bloque

El mapa base contaba 205 temas SIN EQUIVALENTE. La pieza 19 cubre 12 entradas: **193 SIN EQUIVALENTE restantes**. PARCIALES permanecen en **157** y CON EQUIVALENTE en **5**; este bloque no reetiqueta esas filas. Los 12 renglones seleccionados están en la tabla completa de arriba.

### Propuesta para el bloque 2

Seguir con una familia de software que haya cambiado de propietario, disponibilidad, licencia o release, siempre que se puedan verificar 10–15 filas SIN EQUIVALENTE del mapa. Revisar primero los títulos candidatos del mapa y después leer los originales desde la rama histórica en `$TMPDIR`; si no aparece una familia suficientemente pura, declarar la afinidad más fuerte antes de escribir. Mantener fuera los PARCIALES y reservar su ampliación para los bloques posteriores. En el informe siguiente, comparar la cobertura con este saldo de 193.

## Conteos y validación

Conteos `wc -m` medidos después de cerrar las variantes:

| Archivo | Caracteres | Relación |
|---|---:|---|
| `publicaciones/19-audio-personal-android.md` | 53.971 | Pública, dentro de 50.000–84.000 |
| `publicaciones/19-audio-personal-android-PRIVADA.md` | 64.633 | Pública íntegra más apéndice privado, dentro de 50.000–84.000 |
| `publicaciones/19-audio-personal-android-META.md` | 38.254 | 70,9 % de la pública; recorte declarado y sin URLs |

Salidas exactas del validador en la pasada final:

```text
$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/19-audio-personal-android.md
19-audio-personal-android.md: 53971 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/19-audio-personal-android-PRIVADA.md
19-audio-personal-android-PRIVADA.md: 64633 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/19-audio-personal-android-META.md --minimo 0
19-audio-personal-android-META.md: 38254 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
```

## Barrido propio de erratas

Se revisan nombres de producto (Metrolist, SimpMusic, OuterTune, Auxio, Finamp, Jellyfin, NewPipe, AntennaPod y YumaPlayer), versiones, fechas, licencias, tildes, URLs y palabras repetidas. Comandos y salidas ejecutados sobre las tres variantes y este informe:

```sh
rg -n 'Metrolist|SimpMusic|OuterTune|Auxio|Finamp|Jellyfin|NewPipe|AntennaPod|YumaPlayer' publicaciones/19-audio-personal-android*.md | wc -l
python3 - <<'PY'
import re
from pathlib import Path
files=[*Path('publicaciones').glob('19-audio-personal-android*.md'),
       Path('taller-informes/reconstruccion-bloque1-pieza19-2026-12-31.md')]
for p in files:
    s=p.read_text()
    misspellings=['Metro'+'listt','Simp'+' Musik','Outer'+' Tune','Auxio'+'o',
                  'Finamp'+'App','Jelly'+'Fin','New'+'pipe','Antenna'+' Pod','Yuma'+' Player']
    bad=[name for name in misspellings if re.search(r'\b'+re.escape(name)+r'\b',s)]
    urls=re.findall(r'https?://[^\s)<>]+',s)
    sec=re.search(r'^#{1,6}[^\n]*Enlaces[^\n]*\n(.*)',s,re.M|re.S)
    listed=re.findall(r'https?://[^\s)<>]+',sec.group(1)) if sec else []
    dup=[line for line in s.splitlines() if re.search(r'\b(\w+)\s+\1\b',line,re.I)]
    print(p.name, 'palabra-duplicada-en-linea=',len(dup), 'nombre-mal-escrito=',len(bad),
          'URLs=',len(urls), 'duplicadas-en-lista=',len(listed)-len(set(listed)))
PY
git diff --check
```

```text
196
19-audio-personal-android.md: palabra-duplicada-en-linea=0 nombre-mal-escrito=0 URLs=21 duplicadas-en-lista=0
19-audio-personal-android-PRIVADA.md: palabra-duplicada-en-linea=0 nombre-mal-escrito=0 URLs=22 duplicadas-en-lista=0
19-audio-personal-android-META.md: palabra-duplicada-en-linea=0 nombre-mal-escrito=0 URLs=0 duplicadas-en-lista=0
reconstruccion-bloque1-pieza19-2026-12-31.md: palabra-duplicada-en-linea=0 nombre-mal-escrito=0 URLs=10 duplicadas-en-lista=0
```

No hay URLs duplicadas dentro de la lista final; las URLs de las variantes pública y privada se repiten entre cuerpo y lista por la correspondencia que exige el molde. La versión META contiene cero URLs. Se corrigieron datos de Auxio al release oficial v4.1.5 del 04-ago y AntennaPod al 3.13.0 Latest del 22-nov, ambos confirmados en páginas oficiales; se incorporó la etapa beta que SimpMusic declara y YumaPlayer v1.3.0 Latest/estable del 23-dic. La mudanza de Finamp quedó con URL vigente. No se encontró nombre mal escrito ni palabra duplicada en línea. `git diff --check` y `git diff --cached --check` se ejecutaron antes/después de preparar el commit, sin salida.

## Estado de trabajo

Análisis documental y estático, sin builds, instalación ni pruebas en dispositivo. La pública, PRIVADA y META deben quedar como los únicos tres ficheros de publicación añadidos; este informe es el cuarto archivo permitido. No se modifica 01–18 ni el contenido histórico. El commit es local en `main`; no hay push. La pieza no promete vigilar servicios o disponibilidad tras su corte.
