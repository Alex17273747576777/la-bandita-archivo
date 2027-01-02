# Envío · pieza 02 · WhatsApp · 29 de noviembre de 2026

**Pieza:** `02-Diecisiete-programas-que-no-estaban-y-ahora-estan-es-dominicano-MAESTRO-2026-11-29.md`
**sha256 de la pieza:** `2f8b72ce173a2688b66240bb4285cc05c4835660bcacc3432be2750daf8fb894`
**Mensajes:** 3 · **el más largo:** 3895 caracteres (tope de casa 4.000)
**Firma 💓:** en los 3 mensajes · **comprobado** por `tools/vara_idiomas.py` G22

Se manda **en orden**, uno detrás de otro. No se edita a mano: si hay que cambiar algo, se cambia el
maestro y se vuelve a derivar (`tools/derivar_plataformas.py`), como manda el CORAZON.

## Mensaje 1/3

---

*1/3*

Ayer por la tarde me puse a mirar una tienda de aplicaciones de código abierto que no es mía. No la administro, no me pidió nada nadie: la miré como se mira una casa con la puerta abierta. Lo que encontré no fue una tienda vieja. Fue una tienda con un problema más raro: *decía «aprobado» de cosas que ya no estaban*.

Este texto cuenta cómo se mide eso, qué salió, y qué queda distinto después. Todo lo que sigue salió de herramientas que están escritas y se pueden volver a correr; donde no medí, lo digo.

Lo primero: el bot no perdía las apps, las daba por puestas

Cuando alguien envía una aplicación a esa tienda, al final el robot le contesta con una frase fija: «✅ Envío aprobado. Las apps se añadieron a la tienda en el último lote». Esa frase se escribe *antes* de mirar qué pasó. No distingue si la app entró, si ya estaba, o si alguien la había quitado a propósito hace tres semanas.

Busqué las 88 solicitudes que en el historial del catálogo no aparecían y las rastreé una por una. Resultado incómodo para mi primer informe, que decía que el flujo «perdía apps en silencio»: *85 de las 88 no se perdieron, se retiraron a propósito*. Cuarenta y una en un solo commit que se llamaba «Remove 41 AI slop apps». Diez por orden de un autor concreto. Las demás, una a una, por política de la casa: una tienda de aplicaciones no se admite en otra tienda, un cliente de manga no se admite por contenido adulto, un lanzador se fue porque su propio desarrollador lo pidió.

Lo que sí es cierto es peor de cara al público: quien envió la tienda Komi —veintidós mil ochocientas noventa y una estrellas— leyó «aprobado, ya está en la tienda», y días después la app no estaba, porque hay una política que la excluye y el robot no la cita. Trabajo duplicado para quien mantiene, y una mentira pequeña por cada envío.

Cómo se mide una tienda sin creerle nada

Tres decisiones, y las tres son la misma: no preguntar, medir.

*La primera: no fiarse del total.* La tienda publica su catálogo por una API abierta. Dice «344.608 apps» con filtro de código abierto y sin él. Las dos cifras son la misma cifra, y por eso no sirven. La paginación por salto tampoco: la ignora. La única que responde de verdad es pedir «dame lo que venga después de este identificador». Con eso salieron *9.671 apps de código abierto*, el 2,8 % del catálogo, todas con su repositorio declarado.

*La segunda: el paquete se lee del binario.* Una ficha de tienda dice «esta app es `com.ejemplo.app`» y hay que comprobarlo, no copiarlo. Aquí se descargó el archivo y se leyó su manifiesto de verdad, y de paso su firma y sus arquitecturas. De ahí salieron tres defectos que cualquier catálogo comete si elige la descarga por tamaño: la versión más pequeña de un reproductor era *la de televisor*, con otro paquete; la de otro cliente era la de *arquitectura vieja de 32 bits*, que no se instala en un teléfono de hoy; y una tercera publica solo para una arquitectura y su ficha no lo dice.

*La tercera: la fuente también se mide.* De las 1.747 fichas del catálogo, cruzadas contra 1.417 repositorios medidos ayer: *1.339 tienen la fuente viva*. Trescientas diez no declaran repositorio (son de computadora, y eso está bien). Hay 38 sin ninguna publicación, 28 archivadas por su autor, 27 sin un empujón en doce meses y *5 cuyo repositorio ya no existe*. Eso, y no la cantidad de basura, es lo que hace vieja a una lista.

Las diecisiete

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

## Mensaje 2/3

---

*2/3*

De 8.259 candidatas que no estaban y no se parecían a nada de la casa, se quedaron *3.492* con los criterios de siempre: publicación publicada, licencia reconocida, repositorio no archivado, no bifurcado, empujón en el último año. Después les apliqué las reglas con las que la casa retira apps, escritas como filtro: nada de tiendas dentro de la tienda, nada de contenido adulto, nada de relleno de cinco estrellas, nada de compilaciones sin código, nada que ya se haya retirado antes. *De 3.492 a 2.542.*

Y de esas 2.542 propuse *diecisiete*. No dos mil quinientas: diecisiete, porque solo propongo lo que descargué y abrí. Proponer dos mil quinientas sin haber mirado un solo binario sería exactamente lo que este texto critica.

Las diecisiete, con las estrellas y las descargas que la tienda de origen les contaba ayer: Magisk (64.405 estrellas · 995 descargas), Kazumi (44.626 · 37), Signal (29.720 · 113), Koodo Reader (29.028 · 221), Gopeed (28.174 · 114), Animeko (22.191 · 187), Lantern (16.978 · 58), Metrolist (15.425 · 147), ByeByeDPI (7.399 · 1.178), LibChecker (7.379 · 60), Minis (6.351 · 207), OuterTune (5.471 · 589), KernelSU-Next (5.024 · 657), 轻小说文库 (3.813 · 2.804), nanoMuse (3.786 · 437), Open Headunit (3.568 · 2.441), Convx (1.536 · 2.205). *Casi doscientas noventa y cinco mil estrellas entre las diecisiete*, y ni una sola repetía el identificador de una ficha que ya existiera.

Lo comprobable de cada una: se descargó su archivo, se leyó su manifiesto, y *las diecisiete tienen firma de las modernas* (v2 o v3). Cuatro —Lantern, Minis, Kazumi y nanoMuse— publican *solo para arm64*, y su ficha lo dice en vez de callarlo.

La banda de descubrimiento: cuatro que casi nadie ha visto

La regla de la casa pide, en cada pieza, al menos una ficha de *banda de descubrimiento*: algo con
menos de quinientas estrellas que no salga en las listas de siempre. Busqué entre las 2.996 candidatas
que quedaban por debajo de ese umbral, y de ahí salen estas cuatro. Las cuatro se descargaron y se
midieron igual que las diecisiete: manifiesto leído, firma comprobada.

*OpenTagViewer* · ★497 · MIT · paquete `dev.wander.android.opentagviewer` · v1.2.0 · solo arm64 y x86_64
Un lector de etiquetas NFC que enseña qué lleva el objeto que acercas: el identificador, el tipo de
etiqueta y los datos guardados. Sirve para saber qué hay dentro de una tarjeta antes de confiar en
ella. Repositorio `parawanderer/opentagviewer`, creado en marzo de 2025 y con empujón de hoy.

*NeoStumbler* · ★496 · MIT · paquete `xyz.malkki.neostumbler.fdroid` · v2.4.3 · arm64 y armv7 (madurez: estable, build F-Droid)
Recoge las redes inalámbricas que ve el teléfono mientras caminas y las sube a un mapa público de
cobertura, el mismo que alimentan los proyectos de geolocalización abiertos. Es la alternativa a las
aplicaciones que hacen eso mandando los datos a una empresa. Repositorio `mjaakko/neostumbler`.

*Nova* · ★497 · GPL-3.0 · paquete `com.brent.nova` · v1.35.2 · arm64 y armv7
Un cliente de novelas ligero para leer en el teléfono, con la biblioteca en el propio aparato.
Repositorio `confeden/nova-android`, creado en febrero de 2026: de los cuatro es el más nuevo.

*FlauncherL* · ★496 · GPL-3.0 · paquete `com.leanbitlab.ltvL` · v2026.11.28 · solo arm64 (madurez: versión de noviembre, en desarrollo activo)
Un lanzador para televisor: la pantalla de inicio del aparato, sin las recomendaciones del fabricante.
Repositorio `leanbitlab/flauncherl`. La versión que medí es del 28 de noviembre: un día antes de este
texto.

Las cuatro juntas suman 1.986 estrellas. Las diecisiete de arriba suman 294.874. Ninguna de las
cuatro pasa de quinientas, y por eso las pongo: un catálogo que solo recomienda lo que ya es famoso
no está midiendo nada, está repitiendo el ranking de otro.

Las dos que no se pudieron arreglar

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

---

## Mensaje 3/3

---

*3/3*

Aquí está la parte que me gusta menos, y por eso va antes del cierre.

En el catálogo hay veinte fichas de Android cuyo «paquete» no es un paquete. Una dice literalmente `app-release.apk`: el nombre del archivo. Otra dice `Relay-1.0.9.exe`. Otra lleva el mismo identificador dos veces separado por un salto de línea. Diecisiete se pudieron corregir sin adivinar nada: siete porque el paquete ya estaba dentro de la cadena —`app:Birday package:com.minar.birday`— y diez porque se descargó el archivo y se midió.

Quedan tres, y las tres tienen el mismo problema de fondo: *no son un problema de paquete, es que están mal clasificadas*. `Relay` está marcada como Android y sus publicaciones traen un `.exe` de Windows, un `.dmg` de Mac y paquetes de Linux: es un programa de escritorio. `Net-Merge` publica paquetes de Arch y de Fedora; su archivo con extensión de Android es un paquete de Arch renombrado —lo bajé, pesa 5,8 megabytes, y no es un archivo instalable de Android—. Y `Ehsaanplay` no publica ningún adjunto en su última versión.

Ahí no hay nada que arreglar midiendo. Hay que cambiar la plataforma de dos fichas y buscar otro origen para la tercera, y eso lo decide quien mantiene el catálogo, no yo.

Lo que este trabajo no demuestra

*No ejecuté ninguna de las diecisiete.* «Listo» aquí significa: es un archivo instalable, tiene manifiesto, está firmado, trae la arquitectura del teléfono y su identificador es el que dice. *Nada sobre si funciona o si es dañino*: una aplicación maliciosa pasa esta batería entera. Decir lo contrario sería exactamente el error que le critico al robot.

Tampoco abrí los 3.492 repositorios uno a uno. Los medí por su API: estrellas, licencia, último empujón, publicación. Su código no lo he leído salvo en las diecisiete.

Lo que cambió en mi propia casa

Mientras hacía esto encontré el mismo defecto, con otra cara, en el archivo donde escribo. La compuerta que comprueba que ningún documento cite una ruta que ya no existe llevaba catorce días en verde *porque no miraba nada*: solo revisaba las piezas publicadas, y las piezas se retiraron el 15 de noviembre. Cuatro documentos de la ley seguían mandando a una carpeta borrada, y el fichero de longitudes declaraba *99 piezas* de series que ya no existen.

Una compuerta que se aprueba porque no mira no es una compuerta. Hoy hay tres nuevas: una que mide las rutas y las cifras de los veinte documentos de la ley —175 rutas, cero muertas—, otra que exige que lo declarado retirado lo esté, y una tercera que impide que una herramienta de mi casa escriba en el flujo de aprobación de un repositorio ajeno. La tercera salió de un error mío de ayer mismo: abrí diecisiete solicitudes en la tienda ajena con la etiqueta que su robot usa para aprobar. No era un adorno: era apretar el botón de otro. Ya está corregido y la compuerta impide repetirlo.

La frase que resume todo

Una tienda no envejece porque tenga basura. Envejece porque *entra poco y se pierde lo que entra*. Y lo que entra se pierde casi siempre en el mismo sitio: en la respuesta que se da antes de mirar.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*

*Derivado de 02-Diecisiete-programas-que-no-estaban-y-ahora-estan-es-dominicano-MAESTRO-2026-11-29.md por tools/derivar_plataformas.py el 2026-11-30 · longitud 10529 car. · maestro en banda: OK (10545 car.)*


---
