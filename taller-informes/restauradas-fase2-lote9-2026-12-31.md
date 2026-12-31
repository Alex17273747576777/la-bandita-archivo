# Cotejo de restauraciones · Fase 2, lote 9 (cierre 1–120)

**Fecha de corte:** 31 de diciembre de 2026. **Rama:** `fork/14-brujula`. HEAD inicial verificado: `5d759c0a7caa98ab98cb3794681806456e640431`; `git ls-remote origin refs/heads/fork/14-brujula` devolvió el mismo hash. La rama local era `fork/14-brujula`, alineada con `origin/fork/14-brujula`, y el árbol estaba limpio. Commit de este informe: local, sin push.

## Método

Se leyeron completos `partes/109–120`; la identidad temática se obtuvo de sus encabezados y cuerpos, no del plan. En cada publicación se localizó el bloque por `# La Bandita N ·`, desde ese encabezado hasta el siguiente encabezado de unidad. El conteo de la tabla es `líneas literales de cuerpo / líneas no vacías de cuerpo fuente`: se excluyen líneas vacías y `---`; se compara en orden, literalmente. El encabezado se coteja por separado y se da su línea de inicio en la publicación. Cada línea fuente que no coincide se explica. Los añadidos editoriales no restan coincidencias.

Se contrastaron las unidades 109–115 con `publicaciones/08-datos-y-verdad.md`, y las 116–120 con `publicaciones/09-aprender-a-programar.md`. También se revisaron sus variantes `-PRIVADA.md` y `-META.md`. La clasificación de cobertura se basa en la pieza pública vigente.

## Clasificación unidad por unidad

| Fichero real y tema según su contenido | Clasificación | Evidencia: encabezado vigente, línea y conteo literal |
|---|---|---|
| `partes/109-redondeos-y-unidades.md` · redondeos, unidades y cifras | YA CUBIERTO | `publicaciones/08-datos-y-verdad.md`, encabezado literal línea 947; 19/19. PRIVADA 19/19; META 19/19 (encabezado línea 954). |
| `partes/110-paradoja-de-simpson.md` · mezcla de grupos y paradoja de Simpson | YA CUBIERTO | Pieza 08, encabezado literal línea 983; 23/23. PRIVADA 23/23; META 23/23 (línea 990). |
| `partes/111-cuanto-confiar.md` · comunicar incertidumbre y límites de medición | YA CUBIERTO | Pieza 08, encabezado literal línea 1025; 25/26. PRIVADA 25/26; META 25/26 (línea 1032). La línea fuente «Enlaces: 41/41 vivos al corte» fue sustituida por el resultado fechado del 31-dic: 40 HTTP 200 y un 403 no concluyente. |
| `partes/112-escribir-un-informe.md` · estructura de informes comprobables | YA CUBIERTO | Pieza 08, encabezado literal línea 1071; 29/29. PRIVADA 29/29; META 29/29 (línea 1078). |
| `partes/113-datos-personales.md` · datos de apps, privacidad y derechos | YA CUBIERTO | Pieza 08, encabezado literal línea 1122; 36/37. PRIVADA 36/37; META 36/37 (línea 1129). La línea «AniZen: 18 permisos …, 0 secretos hardcodeados» fue sustituida por 23 declaraciones `uses-permission` según manifest upstream consultado el 2026-12-31, y se declara que no se volvió a escanear el árbol entero en busca de secretos. La sustitución conserva el alcance medido y evita repetir la cifra no vigente. |
| `partes/114-datos-que-cambian.md` · vigencia, fecha y citas de cifras cambiantes | YA CUBIERTO | Pieza 08, encabezado literal línea 1181; 34/34. PRIVADA 34/34. META no contiene esta unidad; su propia nota de recorte declara omitidas 114 y 115. |
| `partes/115-titular-y-numero.md` · lectura crítica de titulares numéricos | YA CUBIERTO | Pieza 08, encabezado literal línea 1239; 43/43. PRIVADA 43/43. META no contiene esta unidad; su nota de recorte declara omitidas 114 y 115. |
| `partes/116-primer-programa.md` · primer programa Python explicado línea a línea | YA CUBIERTO | `publicaciones/09-aprender-a-programar.md`, encabezado literal línea 33; 46/46. PRIVADA 46/46; META 46/46 (línea 36). |
| `partes/117-variables-funciones-errores.md` · tipos, condiciones, funciones y errores | YA CUBIERTO | Pieza 09, encabezado literal línea 106; 43/43. PRIVADA 43/43; META 43/43 (línea 109). |
| `partes/118-git.md` · versiones, commits y remoto con Git | YA CUBIERTO | Pieza 09, encabezado literal línea 175; 39/39. PRIVADA 39/39. META 38/39 (línea 178): omite la línea del comando `git remote add origin …`; el resto del bloque conserva el tema y está completo en pública/PRIVADA. |
| `partes/119-una-prueba-que-muerda.md` · comprobar que las pruebas detectan fallos | YA CUBIERTO | Pieza 09, encabezado literal línea 237; 34/34. PRIVADA 34/34; META 34/34 (línea 240). |
| `partes/120-depurar.md` · método para pasar del síntoma a la causa | YA CUBIERTO | Pieza 09, encabezado literal línea 295; 38/38. PRIVADA 38/38; META 38/38 (línea 298). |

**Totales:** 12 YA CUBIERTO; 0 RESTAURABLE ÚNICO; 0 FUSIONABLE; 0 OBSOLETO-NO VERIFICABLE. La comparación de la publicación pública da 409/411 líneas literales; las dos diferencias son las sustituciones fechadas y explicadas en 111 y 113.

## Variantes y datos de fuente sustituidos

Se revisaron las tres variantes de 08 para 109–115 y las tres variantes de 09 para 116–120. Todas incluyen 109–113; la META 08 omite 114 y 115 conforme a su nota de recorte. Las tres variantes 09 incluyen 116–120; META omite una línea de comando de 118, que sí está en pública y PRIVADA. Esas ausencias parciales no son unidades únicas pendientes.

En 111, el ejemplo de 41/41 enlaces fue sustituido por la revalidación fechada del 31-dic (40 HTTP 200 y un 403 no concluyente). En 113, el ejemplo de 18 permisos y cero secretos fue reemplazado por 23 declaraciones upstream medidas el 31-dic y por el límite explícito de que no se repitió la búsqueda de secretos en todo el árbol. No se reutiliza ninguna de esas líneas fuente obsoletas. Las fechas del 15-dic en 114 siguen presentadas como corte histórico y ejemplo didáctico; el bloque no las afirma como medición actual. No se detectó cambio de encabezado en las publicaciones públicas. Como no hay restaurable único, no hizo falta consultar web ni introducir datos nuevos.

## Desajuste entre plan y contenido real

`00-LISTA-01-120.md`, sección «Bloque 10 · Las herramientas de la casa» (líneas 151–165), planifica 109–120 como espejo/cambios, búsqueda del commit que cierra, compuertas, sello de archivo, acta, unidad de cierre, herramientas que se prueban, portero preventivo, auditoría de app, falsos positivos, propuesta a mantenedor y cierre.

Los ficheros reales no corresponden a ese plan: 109–115 tratan redondeos, paradoja de Simpson, incertidumbre, informes, datos personales, vigencia de cifras y lectura de titulares; 116–120 tratan primer programa Python, variables/funciones/errores, Git, pruebas y depuración. Las unidades 118 y 119 comparten asunto general con herramientas/probar, pero sus títulos y contenido no son los previstos por el plan. La cobertura vigente está en las piezas 08 y 09, respectivamente. Se documenta el desajuste sin usar el plan para asignar identidad.

## Restauraciones y cierre del repaso 1–120

No hay unidad restaurable única; no se crearon borradores y no se modificaron publicaciones. El marco legal permanece intacto. Con este lote termina el repaso de las 120 unidades de `partes/` incluidas en la serie de lotes 1–9: no queda un siguiente lote de `partes/` dentro del rango 1–120.

El inventario del lote 1 no identifica una candidata a fusión/restauración fuera de `partes/`: dice que no hay candidatas derivadas de las fuentes entonces cotejadas (01–12 y 101–114), y deja explícito que el resto de `archivo-viejo/` no recibió comparación detallada. Por tanto, no se afirma que todo el archivo histórico esté cotejado; según ese inventario, no queda una candidata concreta fuera de `partes/` para este cierre.

## Verificación

- Longitud exacta del informe final: `wc -m` → **7924 caracteres**.
- Filas de clasificación: 12, una por cada fichero `partes/109–120`.
- Comparación literal de cuerpo: 409/411 en la publicación pública; 2 líneas sustituidas con justificación (111, 113).
- Variantes: 08 pública/PRIVADA/META y 09 pública/PRIVADA/META; recortes anotados arriba.
- `git diff --check`: limpio antes del commit.
- `git diff --quiet -- publicaciones`: salida 0; publicaciones intactas.
- Commit: solo este informe, sin push.
