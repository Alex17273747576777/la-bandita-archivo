# Informe del piloto de reconstrucción · pieza 18 · 31 de diciembre de 2026

## Feynman: explicado con palabras sencillas

### La idea en simple

Un teléfono puede ejecutar herramientas que parecen “una computadora dentro de otra”, pero cada herramienta hace un trabajo distinto. Vectras administra máquinas invitadas; QEMU es un motor de emulación y virtualización; Winlator intenta ejecutar ciertos programas de Windows con capas de compatibilidad y traducción; Termux da una terminal y paquetes dentro de Android. La palabra “computadora” sirve como puerta de entrada, pero no como promesa de que el teléfono se vuelva una PC universal.

### Un ejemplo concreto

Imagina que alguien quiere aprender comandos, probar un sistema invitado y abrir un programa de Windows. Si empieza instalando los cuatro, mezcla tres problemas. Primero puede escribir la tarea: “quiero practicar comandos”. Luego mira Termux y prueba una herramienta pequeña. Si después quiere estudiar un sistema invitado, investiga Vectras y el motor QEMU; si tiene un programa Windows específico, revisa Winlator por separado. En cada prueba usa datos que puede perder, anota versión y detiene la sesión si el teléfono se calienta o se queda sin espacio. Así puede explicar qué funcionó y qué no sin convertir una experiencia en promesa para todos.

### Lo que todavía no sabemos

No sabemos si una máquina invitada concreta arranca en un teléfono concreto, cuánto dura la batería, qué temperatura alcanza, qué programa Windows será usable, ni cómo se comporta cada versión instalada en equipos reales. Tampoco inspeccionamos APK, tráfico de red o binarios. La guía es documental y estática; no dice que hubo builds ni pruebas en dispositivo. La licencia de cada dependencia empaquetada requiere mirar los avisos del artefacto concreto.

### Cómo lo verificamos

El 31-dic-2026 revisamos páginas oficiales de los proyectos, release pages, documentación y archivos de licencia. QEMU publica 11.2.0 con fecha 16-dic-2026 y su documentación describe GPL versión 2 con licencias específicas en partes. Winlator muestra 11.3.0 con fecha 10-dic-2026. Termux lista 0.118.3 como release estable y 0.119.0-beta.3 como pre-release. El sitio oficial de Vectras muestra el producto Play Store 1.1.1, Android 11+, ARM64 y funciones gratuitas/Premium; el repo Community Edition tiene licencia GPL-2.0. Se mantuvieron como dos ediciones.

## Por qué se eligió esta guía

El piloto reconstruye la pieza antigua “El bolsillo que se volvió computadora: Vectras, QEMU, Winlator y Termux” solo desde su tema. El mapa manda la clasificación y deja la justificación explícita en esta fila:

> `| 18 — EL BOLSILLO QUE SE VOLVIÓ COMPUTADORA | 1; archivo-viejo/contenido/piezas/18-el-bolsillo-que-se-volvio-computadora-vectras-qemu-winlator-y-termux-whatsapp-la-bandita-2026-10-15-dominicano-es.html | SIN EQUIVALENTE | — |`

Por tanto, no se afirma que la pieza antigua tenga equivalente en las publicaciones 01–17. Las entradas parciales de Termux y Winlator en el mapa corresponden a otras piezas, entre ellas 66 y 72. El texto viejo se leyó solo para delimitar nombres y temática; no se copiaron sus párrafos ni se trasladaron sus conteos, cifras de estrellas, promesas o instrucciones. Cada dato actual se volvió a comprobar y se fecha como revisión documental del 31-dic-2026.

También se importó el molde mejorado a la raíz. Su contenido coincide byte por byte con el blob `guia-bandita-historial-2026-12-31:00-MOLDE-MEJORADO.md`, SHA-1 Git `029a1a7b0c3ca89f7eb63cbab6449dfa87f236ea`.

## Tabla de correcciones: dato antiguo → dato verificado → fuente

| Dato/forma que venía de la publicación vieja | Verificado para esta pieza al 31-dic-2026 | Fuente oficial consultada |
|---|---|---|
| Vectras descrito como una sola aplicación abierta por incluir QEMU; licencia GPL-2.0 presentada como atributo total | Dos ediciones separadas: producto Play Store, build 1.1.1, Android 11+, ARM64, gratuito con compras integradas; la ficha del producto no declara licencia de software y sus términos dicen “All rights reserved”. Community Edition en GitHub declara GPL-2.0. | https://getvectras.com/ · https://getvectras.com/terms · https://getvectras.com/privacy · https://github.com/xoureldeen/Vectras-VM-Android · https://github.com/xoureldeen/Vectras-VM-Android/blob/master/LICENSE |
| QEMU descrito con datos de octubre y GPL simplificada | Release 11.2.0, publicada 16-dic-2026. La documentación oficial indica GNU GPL versión 2 y advierte que partes tienen licencias específicas. | https://www.qemu.org/ · https://download.qemu.org/ · https://www.qemu.org/docs/master/about/license.html |
| Winlator 11.2.0, publicado en agosto de 2026 | Winlator 11.3.0 publicado 10-dic-2026. El repo declara LGPL-2.1; sus dependencias tienen avisos propios. | https://github.com/brunodev85/winlator/releases · https://github.com/brunodev85/winlator/blob/main/LICENSE |
| Termux 0.118.3 presentado como última versión sin distinguir canal | En la release page consultada, 0.118.3 es la estable más reciente y 0.119.0-beta.3 figura Pre-release; se conserva esa diferencia de estado. La licencia de la app y las licencias de paquetes son capas separadas. | https://github.com/termux/termux-app/releases · https://github.com/termux/termux-app · https://github.com/termux/termux-app/blob/master/LICENSE |
| Afirmaciones antiguas de que QEMU, Vectras o Winlator “funcionan” en categorías generales de teléfonos | No se afirma compatibilidad no probada. Se explican tipos de tareas y se separa documentación del proyecto de resultado observado. | Requisitos y documentación de cada proyecto enlazados arriba; no se hicieron pruebas en dispositivo. |
| Estimaciones antiguas de batería, calentamiento, gama baja/media o minutos de instalación | Sin medición nuestra. Se describen riesgos y se propone registro local por tarea, dispositivo y versión, sin extrapolar. | No hay fuente oficial que permita generalizar a todos los teléfonos; hueco declarado por falta de prueba física. |
| La licencia del motor se usaba como si decidiera la licencia de la app anfitriona y del sistema invitado | Se distinguen motor, aplicación, dependencias, distribución y contenido invitado. Una licencia no se transfiere por asociación. | Archivos LICENSE y términos de cada componente enlazados arriba. |

La fecha “verificado” corresponde al corte de lectura documental. No se descargaron binarios para medir sumas, firma o comportamiento. Si un dato cambia después del corte, hace falta una actualización visible y fechada.

## Entregables y conteos

| Archivo | Caracteres (`wc -m`) | Adaptación |
|---|---:|---|
| `publicaciones/18-computadora-de-bolsillo-vectras-qemu-winlator-termux.md` | 53.892 | Publicación completa, dentro del rango 50.000–84.000 |
| `publicaciones/18-computadora-de-bolsillo-vectras-qemu-winlator-termux-PRIVADA.md` | 57.724 | Texto público íntegro más anexo privado de procedencia, corrección, límites y matriz de evidencia |
| `publicaciones/18-computadora-de-bolsillo-vectras-qemu-winlator-termux-META.md` | 45.332 | Adaptación completa sin URLs, con recorte declarado; 84,1 % del tamaño público |
| `00-MOLDE-MEJORADO.md` | (molde importado, no publicación) | Copia idéntica al blob de la rama historial |

El validador solicitado se ejecutó en cada variante. Salidas exactas:

```text
$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/18-computadora-de-bolsillo-vectras-qemu-winlator-termux.md
18-computadora-de-bolsillo-vectras-qemu-winlator-termux.md: 53892 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/18-computadora-de-bolsillo-vectras-qemu-winlator-termux-PRIVADA.md
18-computadora-de-bolsillo-vectras-qemu-winlator-termux-PRIVADA.md: 57724 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan

$ python3 /data/user/0/ai.antialp/files/home/projects/entorno-de-herramientas-de-trabajo/taller-herramientas/validar_publicacion.py publicaciones/18-computadora-de-bolsillo-vectras-qemu-winlator-termux-META.md --minimo 0
18-computadora-de-bolsillo-vectras-qemu-winlator-termux-META.md: 45332 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
```

`--minimo 0` en META está justificado por el recorte declarado para Meta. La adaptación conserva las cuatro herramientas, ambas ediciones de Vectras, las versiones/estados/licencias, la comparativa, el tutorial responsable, los límites, el veredicto y el FAQ; elimina URLs y algunos casos ampliados, sin convertirse en un resumen stub.

## Barrido de erratas

Barrido aplicado a los tres textos nuevos de publicación y al informe: búsqueda de nombres de producto mal escritos (`Vectras`, `QEMU`, `Winlator`, `Termux`, `La Bandita`), dobles espacios/palabras adyacentes repetidas, tildes en términos frecuentes, URLs duplicadas o fragmentadas, y lectura de cabeceras, fechas, estados y licencias. Resultado: nombres consistentes; no se encontraron palabras adyacentes duplicadas; acentos revisados en “edición”, “máquina”, “licencia”, “términos”, “versión”, “página” y “publicación”. Se corrigió una primera redacción de licencia QEMU: quedó como GPL versión 2 según la documentación oficial, con aviso de licencias particulares por partes. Las tres salidas VERDE se repitieron después de ese ajuste. `git diff --check` se ejecuta antes del commit.

## Próximos bloques para avanzar hacia el 100 % del mapa

El inventario completo cuenta 205 temas SIN EQUIVALENTE y 157 PARCIALES, más 5 CON EQUIVALENTE. Este piloto cubre una pieza SIN EQUIVALENTE y no cambia esas cifras del mapa. Para escalar sin mezclar estados, propongo:

1. **Bloque de control (5 con equivalencia):** mantenerlos fuera de reconstrucción completa; hacer revisión puntual de cambios de datos y registrar solo correcciones necesarias.
2. **Bloques por familia temática (205 sin equivalente):** procesar en tandas de 10–15 temas con mapa, fuente oficial y ficha de alcance; priorizar software que cambió de estado, licencias o versión y temas de mayor utilidad práctica. Cada tanda debe terminar con clasificación y lista de huecos antes de redactar.
3. **Bloques de ampliación (157 parciales):** agrupar por herramienta/tema y revisar qué subtema falta frente a las publicaciones vigentes. No repetir la parte ya cubierta: reconstruir solo la diferencia útil y enlazar al equivalente existente.
4. **Revisión de evidencia y cierre:** cada tanda con búsqueda de fuentes oficiales, corte fechado, registro de lo probado, FAQ honesto, enlace cuerpo/lista, variante META declarada y validador. Mantener SIN/PARCIAL/CON como estados separados y contar cobertura por bloque para medir progreso hacia el 100 %.

Un ritmo inicial razonable es un bloque piloto de diez temas SIN y otro de cinco PARCIALES para probar la clasificación semántica, luego tandas de 10–15 con una revisión cruzada de los datos volátiles. La velocidad no debe hacer pasar una versión documental por prueba física ni una coincidencia de palabras por equivalencia semántica.

## Estado final de esta corrida

Pieza reconstruida desde la temática, no desde la redacción antigua. Fuente, versión, fecha y licencia se expresan con los límites de cada componente. El trabajo se verificó documentalmente y mediante el validador de forma; no se hicieron builds ni pruebas en dispositivo. Los cinco archivos autorizados para el commit local son el molde importado, las tres variantes y este informe. No se hace push.
