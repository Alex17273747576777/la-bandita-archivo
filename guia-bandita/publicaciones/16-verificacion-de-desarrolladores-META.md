# Publicación 16 · Verificación de desarrolladores de Android: qué cambió de verdad

La Bandita · 17 de diciembre de 2026

⏱️ Tiempo estimado de lectura atenta: 55–60 minutos

🗺️ Mapa de esta guía

├── ⚡ En una página
├── 1 · Cuánto ocupa (cálculo real)
├── 2 · Cómo comprobarlo tú
├── 3 · La batería
├── 4 · La regla de la casa
├── 5 · La tabla de limpieza
├── 6 · En esta casa (medido)
├── 7 · Ejercicio de hoy
├── 1 · La idea, con Feynman
├── 2 · Qué se exige (según la fuente oficial, hoy)
├── 3 · A quién afecta
└── 4 · Los tres dispositivos de la regla (medido hoy)

## ⚡ En una página

**Qué es.** La decimosexta lista: la verificación obligatoria de desarrolladores de Android, leída de la fuente primaria **hoy (17-dic-2026)**, no del borrador del 28-jul.

**Qué se verifica aquí.** Que la fecha del 30-sep-2026 **ya pasó** (el borrador la daba como futura), que la distribución limitada es de **50 dispositivos** (el borrador decía 20), y que las exenciones (ADB, empresas, ROMs sin certificación) siguen tal cual en la FAQ oficial.

**Qué se aprende.** A quién afecta y a quién no, qué es el flujo avanzado de 24 horas, qué hacen los desarrolladores para registrarse, y qué argumentos documentados hay a favor y en contra.

**A quién le sirve.** A cualquiera que instale APKs fuera de tiendas, a quien mantiene apps, y a quien gestiona dispositivos de una organización.

**Qué NO encontrarás.** Alarmismo («Android se cierra») ni defensa acrítica («Google sabe lo que hace»): los hechos de la fuente y las posturas documentadas, cada una con su origen.

---

# La Bandita 276 · Espacio y batería: cuánto cuesta grabar

*Una grabación no es gratis: ocupa y gasta. Con números para que no te sorprenda.*

---

## 1 · Cuánto ocupa (cálculo real)

Una grabación comprimida (AAC, 64–128 kbps) ocupa:
- 64 kbps ≈ 28 MB por hora
- 128 kbps ≈ 56 MB por hora
Sin comprimir (WAV 44,1 kHz estéreo 16 bits) ≈ **600 MB por hora**.

**Con Feynman**: 28 MB/hora es una foto grande por hora; 600 MB es un álbum de fotos por hora. El formato decide.

## 2 · Cómo comprobarlo tú
```bash
du -h grabaciones/* | tail -5
```
Y calcula: tamaño / duración = tamaño por minuto.

## 3 · La batería

- Grabar una llamada gasta poco más que la llamada (micrófono + almacenamiento).
- Lo que más gasta: la pantalla encendida y el procesado de audio en tiempo real.
- En llamadas largas con filtros de la app: más gasto.

## 4 · La regla de la casa

Guardar lo necesario, borrar el resto. Un mes de grabaciones puede ser un gigabyte de voces ajenas que nunca volverás a escuchar.

## 5 · La tabla de limpieza

| Cada | Qué |
|---|---|
| semanal | borrar las de prueba |
| mensual | las que no usaste |
| al cambiar de teléfono | exportar lo importante, borrar el resto |

## 6 · En esta casa (medido)

- El espacio libre se mide antes de descargar (`df -h`): 93 GB hoy.
- Un workspace pasó de 483 MB a 19 MB con limpieza: lo que no se mide, no se limpia.

## 7 · Ejercicio de hoy

1. Espacio libre ahora: ______
2. Tamaño de tus grabaciones: ______
3. Cuántos meses de grabación te caben (estimado): ______

---

# La Bandita 276 · Qué es la verificación y a quién afecta

*En claro: no es un permiso para publicar en Google Play (eso ya existía); es un paso que ata la identidad del desarrollador a cada app que distribuye, incluso fuera de Play.*

---

## 1 · La idea, con Feynman

Piensa en el carné de conducir: no te da el coche, pero acredita quién eres cuando conduces. La verificación no cambia qué apps haces: acredita quién las firma.
Y como el carné, no es obligatorio para todo: hay caminos con carné (distribución completa) y sin carné (limitada, para pruebas).

## 2 · Qué se exige (según la fuente oficial, hoy)

1. **Verificación de identidad**: nombre legal, dirección, correo, teléfono. Para organizaciones: número D-U-N-S y verificación del dominio.
2. **Registro de aplicaciones**: cada app se registra con su clave de firma (se acredita la propiedad).
3. **Cuenta**:
   - Distribución completa: 25 USD (pago único), sin límite de dispositivos.
   - Distribución limitada: gratis, sin identificación oficial, hasta **50 dispositivos** específicos (dato de la FAQ actualizada el 30-nov-2026).

## 3 · A quién afecta

- A quien distribuye APKs por web o tiendas participantes en las regiones piloto (Brasil, Indonesia, Singapur, Tailandia).
- A quien instala apps no verificadas en un dispositivo certificado en esas regiones.
- **No** a quien usa solo tiendas oficiales.
- **No** a los dispositivos sin certificación de Google (ROMs sin servicios de Google, muchos equipos en China).
- **No** a las instalaciones por ADB.

## 4 · Los tres dispositivos de la regla (medido hoy)

- Android 8 (API 26) o superior: es el mínimo donde se aplica.
- Dispositivo "certificado": con servicios de Google y Play Protect.
- Regiones: cuatro países desde el 30-sep; global en 2027.

## 5 · Las trampas de interpretación

- «Va a matar el sideloading»: no; añade fricción en el camino normal (el flujo avanzado y ADB siguen).
- «No me afecta nunca»: si distribuyes, en 2027 sí.
- «Es solo para desarrolladores»: también cambia la instalación de quien sideloadea.
- «Es gratis para todos»: la completa cuesta 25 USD; la limitada es gratis con tope de dispositivos.

## 6 · En esta casa (medido hoy)

La verificación se leyó en `Developer/developer-verification` y su FAQ el 2026-12-17, con las fechas de cada dato. Lo que no está en la fuente no se afirma.

---

# La Bandita 277 · Cómo se escucha una grabación (con oído y con criterio)

*Escuchar una grabación no es solo oírla: es juzgar si sirve para lo que la necesitas. Esto da el criterio.*

---

## 1 · Los cuatro criterios

1. **¿Se entienden las dos voces?** (si una no, sirve para lo tuyo?)
2. **¿Hay ruido que tape palabras?** (viento, calle, ventilador)
3. **¿Se corta?** (saltos, silencios raros)
4. **¿La duración cuadra?** (llamada de 5 min, fichero de 5 min)

## 2 · Cómo se escucha bien

- Con auriculares (a veces el altavoz engaña).
- Toda la grabación, no solo el principio (los cortes suelen ser al final).
- Subiendo el volumen para oír las partes bajas (sin dañar el oído).
- Anotando los minutos donde algo no se entiende (útil al reportar).

## 3 · El veredicto

| Síntoma | Veredicto | Acción |
|---|---|---|
| se entienden las dos | buena | usar |
| una voz baja | regular | subir volumen o acercarse al micro |
| cortes | mala | reportar |
| silencio | vacía | revisar canal (parte 275) |

## 4 · Las trampas

- Juzgar por el primer segundo.
- Comparar con una grabación profesional de estudio.
- Oír en el altavoz del móvil en la calle.
- No escucharla y fiarse del tamaño.

## 5 · En esta casa (medido)

La regla: si no lo escuchaste, no digas que se oye. Es la misma regla que con los enlaces: si no lo abriste, no lo cites.

## 6 · Ejercicio de hoy

Escucha una grabación corta entera y anota:
1. Dos voces legibles: sí/no
2. Ruido: /5
3. Cortes: sí/no
4. Veredicto: ______

---

# La Bandita 277 · Cronología, verificada hoy

*La tabla del borrador del 28-jul tenía una fecha como futura («30-sep: entrada en vigor»). Hoy, 17-dic, ya pasó. Esta es la tabla corregida con las fechas de la fuente.*

---

## 1 · La tabla de hoy

| Fecha | Qué ocurrió / ocurrirá | Estado hoy (17-dic-2026) |
|---|---|---|
| Nov 2025 | anuncio inicial y acceso anticipado | pasado |
| Mar 2026 | verificación abierta a todos los desarrolladores | pasado |
| Jun 2026 | servicio Android Developer Verifier en dispositivos Android 8+ | pasado (en curso) |
| Ago 2026 | APIs para desarrolladores, cuentas de distribución limitada y flujo avanzado para usuarios | pasado |
| **30-sep-2026** | **protecciones activas** en Brasil, Indonesia, Singapur y Tailandia, en tiendas participantes y dispositivos certificados | **PASADO: ya está en vigor en esos países** |
| 2027 | expansión global a todos los dispositivos certificados | futuro, sin fecha exacta publicada |

## 2 · Qué significa que la fecha haya pasado

Para los cuatro países piloto, la política ya se aplica: instalar una app no verificada por la vía normal en esas regiones requiere el flujo avanzado o ADB. Fuera de ellos, de momento no.

## 3 · Lo que el borrador no podía saber (y hoy sí)

- La fecha pasó sin cambios públicos de la fecha.
- La FAQ se ha actualizado varias veces desde julio (entradas fechadas de septiembre, noviembre y diciembre de 2026).
- Los detalles operativos (el flujo avanzado, las exenciones) son hoy los de la FAQ; antes eran anuncio.

## 4 · Las trampas de fechas

- Citar «entrará en vigor» cuando ya rige.
- Mezclar fechas de anuncio y de aplicación.
- Suponer que «2027» tiene fecha (no la tiene publicada).

## 5 · En esta casa (medido)

La corrección de fecha se declara, no se esconde: el borrador decía futuro y hoy la fuente dice que rige desde el 30-sep. Un dato con fecha se puede corregir; uno sin fecha se queda mal para siempre.

---

# La Bandita 278 · Identidad, registro y costos (lo que dice la FAQ oficial)

*Los números y requisitos, tal como están hoy en la documentación de Google, con lo que el borrador decía mal.*

---

## 1 · Las cuentas

| Tipo | Costo | Identificación | Dispositivos |
|---|---|---|---|
| Distribución completa | **25 USD** (pago único) | sí (nombre legal, dirección, correo, teléfono; organizaciones: D-U-N-S + dominio) | ilimitados |
| Distribución limitada | **gratis** | no exige ID oficial | **hasta 50** |

**Lo que cambió:** el borrador del 28-jul decía 20 dispositivos; la FAQ actualizada el 30-nov-2026 dice **50**. Se corrige con la fecha de la fuente.

## 2 · D-U-N-S (organizaciones)

- Identificador de nueve dígitos de Dun & Bradstreet.
- Gratis de pedir, pero puede tardar **hasta 28 días**: la FAQ lo dice y recomienda prepararlo con tiempo.

## 3 · Registro de paquetes

- Cada app se registra con su nombre de paquete y su clave de firma.
- Si usas Play App Signing, se registra automáticamente.
- Se pueden registrar varias claves por paquete (la consola lo permite).
- **Si pierdes la clave de firma, no puedes registrar el paquete**: la FAQ recomienda gestión segura de claves.

## 4 · Automatización (CI/CD)

La FAQ confirma dos APIs:
- **Android Developer ID Status API**: consulta si un paquete es elegible y su estado de registro.
- **Android Developer Console API**: registra paquetes y gestiona claves desde tus pipelines.

Es decir: un proyecto con CI puede registrar sus apps solo (lo que pedía el ecosistema open source).

## 5 · Abierto y anónimo

- Registro de apps open source: existe una guía oficial.
- Quien quiera seguir anónimo: cuenta limitada (50 dispositivos) o flujo avanzado del usuario.
- Los desarrolladores en países sancionados: no pueden verificar, y en esos países las comprobaciones no corren.

## 6 · Las trampas

- Creer que el registro por Play cubre todo (cubre las de Play; las externas se registran también).
- Perder la clave (no se recupera el paquete).
- No preparar el D-U-N-S con tiempo.

## 7 · En esta casa (medido)

Todo lo de esta parte sale de la FAQ oficial consultada el 2026-12-17; nada de memoria.

---

# La Bandita 279 · Cómo opera en tu teléfono (y en qué dispositivos no)

*El mecanismo, en claro: qué servicio interviene, en qué dispositivos corre y qué pasa al instalar.*

---

## 1 · El servicio

El **Android Developer Verifier** es un componente del sistema que llega por Google Play services en dispositivos **certificados** con Android 8 (API 26) o superior. Comprueba si la app proviene de un desarrollador verificado y registrado.

- Si está registrada: instala como siempre.
- Si no: la instalación normal se bloquea (en las regiones piloto y tiendas participantes).

## 2 · Dónde NO corre (medido en la fuente)

- Dispositivos sin certificación de Google (ROMs sin GMS, muchos equipos en China).
- Países donde no se aplica todavía (2027 global).
- Instalaciones por ADB (no se aplica la espera).
- Apps de tiendas no participantes (durante esta fase inicial).

## 3 · La analogía

Es un portero de un edificio en cuatro ciudades: revisa el carné de quien reparte paquetes a los apartamentos. En otras ciudades aún no está; en los pisos que no son suyos, no revisa.

## 4 · Los detalles que importan

- El borrador decía que se desplegaría en «Android 8+»: la fuente lo confirma.
- Solo móviles y tablets en la fase inicial (form factors).
- La versión de la app y su firma son lo que se comprueba, no su contenido.

## 5 · Las trampas

- Suponer que bloquea toda instalación (solo en su ámbito).
- Confundir «no verificado» con «malicioso» (no lo dice la fuente).
- Creer que ADB está afectado (no).

## 6 · En esta casa (medido)

La distinción entre «no existe» / «no se pudo medir» / «no aplica» se usa aquí igual que en el taller: la fuente se cita con su fecha.

---

# La Bandita 280 · Tiendas participantes y lo que NO cambia

*Las tiendas que se alinearon, y las tres cosas que mucha gente cree que cambian y no cambian.*

---

## 1 · Tiendas participantes

La verificación vale en las tiendas que se sumaron al programa. El borrador citaba seis de terceros más Google Play; el dato se conserva con su origen (borrador, 28-jul) y se re-verifica en la página oficial cuando se consulte. La idea: un desarrollador verificado en una es reconocido en todas.

## 2 · Lo que NO cambia (según la FAQ oficial de hoy)

**El sideloading no desaparece.** Google lo dice: Android sigue siendo un ecosistema abierto donde se distribuye por múltiples canales. Lo que cambia es la fricción en el camino normal.

**ADB sigue igual.** Instalar por ADB no requiere verificación ni espera de 24 h.

**Las ROMs sin certificación no se ven afectadas.** No ejecutan el verificador.

**Las apps empresariales gestionadas** (por un admin de TI) no necesitan verificación; se recomienda registrarlas igual.

## 3 · Las tres frases que hay que matizar

- «Ya no se podrán instalar APKs»: falso. Se podrán con flujo avanzado o ADB.
- «Es solo en Google Play»: falso. Aplica a tiendas participantes y a instalaciones de APK.
- «Adiós al software libre»: no; el software libre se puede seguir instalando, con fricción, o distribuir por canales no afectados. El impacto real es en la comodidad.

## 4 · Las trampas

- Quedarse con el titular.
- Confundir «no verificado» con «ilegal».
- Suponer que las exenciones son eternas (la empresarial tiene margen hasta sep-2027).

## 5 · En esta casa (medido)

Las exenciones de esta parte salen de la FAQ oficial consultada hoy, no del borrador.

---

# La Bandita 281 · El flujo avanzado: la vía de escape (y sus 24 horas)

*Para quien sideloadea y no quiere ADB. Se configura una vez, y su diseño tiene una razón que se entiende.*

---

## 1 · Los pasos (según la FAQ oficial)

1. Activar el modo desarrollador.
2. Confirmar que no te están guiando (una comprobación rápida).
3. Reiniciar el teléfono y volver a autenticarte.
4. Esperar **24 horas**.
5. Confirmar con biometría o PIN.
6. Instalar, eligiendo 7 días o indefinido.
Verás el aviso de «desarrollador no verificado»; puedes tocar «Instalar de todas formas».

## 2 · Por qué 24 horas (la razón real)

Porque las estafas usan **urgencia fabricada**: el estafador, en llamada, convence a la víctima de «desactivar una protección ahora mismo». Una espera de un día rompe ese hechizo y da tiempo a pensarlo.
Es incómodo a propósito: para el usuario casual es demasiado; para el power user, un trámite.

## 3 · Lo que dice la fuente sobre ADB

No, el flujo avanzado no afecta a ADB: no hay espera para instalar por ADB.

## 4 · Lo que el borrador no podía ver y hoy sí está en la FAQ

- La espera se aplica una vez, no cada vez.
- Puedes activarla 7 días o indefinido.
- No hace falta mantener el modo desarrollador activado después.
- No hay comando ADB para saltarte la espera (la FAQ dice que no está soportado).

## 5 · Las trampas

- Pensar que es un botón único.
- Suponer que la espera se aplica a ADB.
- Creer que el aviso desaparece (no: sigue avisando).

## 6 · En esta casa (medido)

La fuente de esta parte es la FAQ oficial consultada el 2026-12-17 (entradas con fecha de marzo a noviembre 2026).

---

# La Bandita 282 · Impacto por perfil (la tabla que importa)

*Cada lector es uno. Encuentra tu fila y sabrás qué te toca.*

---

## 1 · La tabla

| Perfil | Con la política (piloto: 4 países) | Qué le toca |
|---|---|---|
| Usuario común con tienda oficial | nada cambia | nada |
| Usuario que sideloadea | más pasos: flujo avanzado (24 h) o ADB | decidir si lo configura una vez |
| Desarrollador independiente | verificar (25 USD) o limitada (50 dispositivos) | registrarse antes de distribuir |
| Desarrollador open source | idem; hay guía de registro open source | leer esa guía |
| Desarrollador anónimo | limitada o flujo avanzado del usuario | elegir |
| Empresa con EMM/DPC | exenta en dispositivos gestionados (margen a sep-2027) | usar el canal gestionado |
| ROM personalizada / sin certificación | sin cambio (no corre el verificador) | nada |
| Usuario fuera de los 4 países | sin cambio hasta 2027 | prepararse |

## 2 · Cómo leerla

- Busca tu fila.
- La columna 3 es lo único que te toca hacer.
- Si tu fila dice «nada», disfruta: no cambies nada por el titular.

## 3 · Las excepciones, en palabras

- La empresa está exenta porque su admin de TI ya revisó las apps (la fuente lo dice).
- La ROM sin GMS no tiene el servicio, así que no aplica.
- ADB es para desarrollo/pruebas: la fuente lo dice y no se bloquea.

## 4 · En esta casa (medido)

Esta tabla se arma con la fuente oficial del 2026-12-17; el borrador tenía la misma idea pero con la fecha como futura.

---

# La Bandita 283 · El debate: argumentos documentados (sin tomar partido)

*Esta parte no decide si la medida es buena o mala: reúne lo que cada lado argumenta, con su origen, para que decidas tú.*

---

## 1 · Críticas documentadas

- **F-Droid**: advirtió que la medida amenaza la distribución de software libre en Android: muchos desarrolladores publican de forma anónima o sin estructura corporativa, y la verificación de identidad legal los excluye del ecosistema certificado. *(Citado del borrador del 28-jul; no re-abierto hoy.)*
- **Electronic Frontier Foundation (EFF)**: ha señalado que el control de acceso podría convertirse en una vía hacia la censura: un actor con capacidad de presionar a Google podría pedir la revocación de la verificación de un desarrollador concreto. *(Del borrador; no re-abierto hoy.)*
- **Keep Android Open**: campaña con más de 70 organizaciones en 23 países pidiendo revertir la medida. *(Del borrador; no re-abierto hoy.)*
- **Argumento práctico (de este taller)**: el flujo avanzado de 24 h y las cuentas limitadas de 50 dispositivos son soluciones parciales para quien no quiere o no puede dar identidad.

## 2 · Argumentos de Google y de algunos reguladores

- **Google**: el malware de sideloading por internet es más de 50 veces más prevalente que el de Google Play (según su análisis). En la FAQ oficial, Google razona: la verificación establece responsabilidad y dificulta que un actor cree otra app anónima tras un retiro.
- **Reguladores**: autoridades bancarias de Brasil y ministerios digitales de Indonesia y Tailandia la han calificado como avance en protección contra apps fraudulentas. *(Del borrador; no re-abierto hoy.)*

## 3 · Lo que las dos partes dicen de acuerdo

- El sideloading no desaparece.
- ADB sigue.
- Los usuarios de tiendas oficiales no notan nada.

## 4 · Lo que nadie ha demostrado

- El porcentaje exacto de apps no verificadas que son maliciosas (la cifra «50×» es de Google, sin auditoría independiente pública).
- El efecto a largo plazo sobre el software libre (las investigaciones de competencia no tienen conclusiones públicas).

## 5 · Cómo leer un debate así

1. Separa hechos de posturas.
2. Busca la fuente de cada cifra.
3. Pregunta qué falta.
4. Decide tú, sabiendo lo que no se sabe.

## 6 · En esta casa (medido)

No se toma partido en esta parte: se cita a cada lado con su origen y su fecha.

---

# La Bandita 295 · Registrarse como open source (la guía oficial)

*Si tu app es libre, Google tiene una guía específica de registro. Esto es lo que dice y cómo se aplica sin perder el anonimato que quieras.*

---

## 1 · Qué existe

La página oficial de verificación tiene una guía: «Register an app on open-source registry». Es el camino para proyectos open source que quieran que sus apps se instalen sin fricción en dispositivos certificados.

## 2 · Los caminos, en dos

1. **Distribución completa** (25 USD): identidad verificada, apps registradas, instalación normal en cualquier dispositivo.
2. **Distribución limitada** (gratis, sin ID): hasta 50 dispositivos, para pruebas y uso personal.

Y el usuario que sideloadea siempre puede usar el flujo avanzado o ADB.

## 3 · El dilema del anónimo

- Muchos mantenedores no quieren dar su nombre legal.
- La cuenta limitada (50 dispositivos) cubre pruebas y amigos.
- El flujo avanzado cubre a los usuarios que se molesten.
- La verificación completa cubre a todos, pero con identidad y 25 USD.

No hay una opción que sea gratis, anónima e ilimitada: la tabla lo dice tal cual.

## 4 · Lo práctico para un proyecto open source

1. Publica tus APKs firmados.
2. Decide: ¿limitada o completa?
3. Registra los paquetes (API o consola).
4. Documenta tu decisión en el README (para que los usuarios sepan qué esperar).
5. Guarda tu clave de firma como oro (sin ella no hay registro).

## 5 · Las trampas

- Perder la clave de firma (no se puede registrar el paquete).
- Suponer que ser open source exime (no: hay una guía, no una exención).
- Registrar el paquete equivocado.

## 6 · En esta casa (medido)

La guía oficial existe (enlazada desde la página de verificación el 17-dic). Su contenido no se ha copiado aquí: se cita su existencia y sus caminos tal como la página los describe.

---

# La Bandita 296 · Las APIs de CI/CD para registrar apps (sin tocar la consola)

*La FAQ oficial confirma dos APIs. Esto es lo que cada una hace y por qué un proyecto con integración continua gana.*

---

## 1. Las dos APIs (según la FAQ, hoy)

| API | Qué hace |
|---|---|
| Android Developer ID Status API | consulta si un nombre de paquete es elegible y en qué estado de registro está |
| Android Developer Console API | registra nombres de paquete y gestiona claves |

Una consulta; la otra actúa.

## 2 · Por qué importa

- Un proyecto con CI puede registrar sus apps en cada release, sin entrar a mano.
- Se puede comprobar el estado antes de publicar (la Status API).
- Menos errores humanos: el paquete que se registra es el que se compiló.

## 3 · El flujo típico

```
build → firma → comprobar estado (Status API) → registrar (Console API) → publicar
```

Si el estado ya es «registrado», no se registra otra vez (idempotente).

## 4 · Lo que la API no resuelve

- La identidad (se verifica una vez en la cuenta).
- El coste de la cuenta completa.
- Las instalaciones de usuarios con flujo avanzado.

## 5 · Las trampas

- Shell scripting sin manejar el rate limit (no abusar).
- Guardar credenciales de la API en el repo (nunca).
- Registrar un paquete sin su clave correcta.
- Suponer que la API está disponible sin credenciales.

## 6 · En esta casa (medido)

La existencia de ambas APIs y su descripción salen de la FAQ oficial consultada el 2026-12-17. No se han probado aquí (requieren cuenta y credenciales).

---

# La Bandita 297 · El impacto en las apps de manga y sus extensiones

*Lo general aplicado a nuestro mundo: lectores, extensiones, repos y respaldos. Qué cambia y qué no.*

---

## 1 · Los lectores (apps)

- Si vienen de Play: se registran automáticamente en su mayoría.
- Si vienen de un APK de su repo (Mihon, ShinKu, AniZen, Kototoro…): su desarrollador decide entre completa o limitada.
- Mientras tanto: flujo avanzado o ADB para instalarlas.

## 2 · Las extensiones

Son APKs que se cargan dentro del lector. Las que vienen de repos oficiales de extensiones son distribuidas por sus mantenedores; el impacto depende de si el repo está en una tienda participante o es descarga directa.

## 3 · Lo que NO cambia en nuestro mundo

- Leer manga en una ROM sin GMS: no corre el verificador.
- Instalar por ADB: sin espera.
- Las apps ya instaladas: siguen.

## 4 · Lo que sí puede cambiar

- Instalar un lector nuevo desde su GitHub: si su desarrollador no está registrado, más pasos.
- Actualizar extensiones: el mecanismo de la app no cambia (su repo interno), pero los APKs externos sí dependen.
- Los respaldos: nada; son ficheros.

## 5 · Qué pueden hacer los usuarios

1. Configurar el flujo avanzado una vez (si sideloadean).
2. Usar ADB si tienen PC.
3. Preferir APKs de desarrolladores registrados.
4. Seguir los avisos de los mantenedores de sus apps.

## 6 · Qué pueden hacer los mantenedores

1. Decidir y documentar (limitada o completa).
2. Registrar los paquetes.
3. Mantener la clave de firma segura.

## 7 · En esta casa (medido)

Esta parte conecta los hechos oficiales del 17-dic con el ecosistema que ya hemos medido (lectores del linaje y sus extensiones); no afirma nada que la fuente no diga.

---

# La Bandita 298 · La instalación, paso a paso (todo lo que puede pasar)

*El recorrido completo de instalar un APK un día normal, y con la verificación, en un dispositivo donde ya rige la política.*

---

## 1 · Caso A: app registrada (lo más común)

1. Descargas el APK.
2. Toca «instalar».
3. El verificador comprueba: desarrollador verificado y paquete registrado.
4. Instala.
5. Fin (sin pasos extra).

## 2 · Caso B: app no registrada, usuario con flujo avanzado

1. Descargas.
2. Toca «instalar».
3. El sistema avisa: «desarrollador no verificado».
4. Tocas «instalar de todas formas».
5. Instala… si el flujo avanzado está activo.
6. Si no está activo: te manda a configurarlo (24 h).

## 3 · Caso C: app no registrada, sin flujo avanzado

1. Descargas.
2. El sistema bloquea.
3. Opciones: activar el flujo (24 h) o usar ADB.
4. Mientras: no se instala.

## 4 · Caso D: ADB

```bash
adb install app.apk
```
Instala sin verificación ni espera (para desarrollo y pruebas).

## 5 · La tabla de decisión

| Situación | Qué ves | Qué haces |
|---|---|---|
| Registrada | instala | nada |
| No registrada + flujo activo | aviso | «instalar de todas formas» |
| No registrada sin flujo | bloqueo | flujo (24 h) o ADB |
| Sin GMS | instala | nada |

## 6 · Las trampas

- Creer que el aviso desaparece al instalar: sigue.
- Confundir «no verificado» con «malware»: es un aviso, no una condena.
- Activar el flujo y desactivarlo: las apps no registradas necesitan el flujo activo para actualizar.

## 7 · En esta casa (medido)

Este recorrido se construye con la FAQ del 2026-12-17; el flujo avanzado no se ha probado en un dispositivo desde aquí.

---

# La Bandita 299 · Preguntas del equipo (sobre la verificación)

*Las dudas que surgen al leer la serie, respondidas en corto y con la fuente del 17-dic.*

---

**1 · ¿Esto cierra Android?**
No: Google dice que sigue abierto y multiplica canales. Añade una capa de verificación al camino normal.

**2 · ¿Puedo seguir usando mi APK de siempre?**
Si ya lo tienes instalado, sí. Para instalarlo de nuevo, depende de su registro, tu región y tus opciones (flujo/ADB).

**3 · ¿Y si mi teléfono no tiene servicios de Google?**
No aplica: no corre el verificador.

**4 · ¿Cuánto cuesta al año?**
Nada: el pago de 25 USD es único (la FAQ lo compara con el de Play).

**5 · ¿La versión limitada caduca?**
La FAQ no dice que caduque; limita a 50 dispositivos. Se cita lo que dice y no más.

**6 · ¿Puedo migrar de limitada a completa?**
Sí (la FAQ: de limitada a completa, no al revés).

**7 · ¿Los APK de las tiendas de extensiones?**
Dependen de su distribución; el mecanismo interno de la app no cambia.

**8 · ¿Qué pasa en 2027?**
Se expande globalmente. No hay fecha exacta publicada.

**9 · ¿Esto es asesoría legal?**
No: es información de la fuente con fecha. Para tu caso, consulta.

**10 · ¿Dónde lo verifico yo?**
En la página oficial y su FAQ (enlaces en el cierre), con la fecha al lado.

---

# La Bandita 300 · Glosario de la verificación

*Las palabras de esta serie, en claro.*

- **Verificación de desarrolladores**: acreditar la identidad de quien publica apps.
- **Android Developer Verifier**: servicio del sistema que comprueba si una app viene de un desarrollador verificado.
- **Dispositivo certificado**: con servicios de Google y Play Protect.
- **Tienda participante**: tienda que se suma al programa de verificación.
- **Distribución completa**: cuenta verificada (25 USD), sin límite de dispositivos.
- **Distribución limitada**: cuenta gratis, sin ID, hasta 50 dispositivos.
- **Flujo avanzado**: configuración de una vez (24 h de espera) para instalar apps de desarrolladores no verificados.
- **Sideloading**: instalar apps fuera de la tienda (por APK).
- **ADB**: Android Debug Bridge; instala sin verificación.
- **D-U-N-S**: identificador de empresa (para organizaciones).
- **Play App Signing**: firma gestionada por Google (auto-registra).
- **Clave de firma**: la clave que identifica tu app; sin ella no hay registro.
- **API de estado**: consulta si un paquete es elegible/registrado.
- **API de consola**: registra paquetes y gestiona claves.
- **EMM/DPC**: gestión de dispositivos empresariales (exenta en dispositivos gestionados).
- **ROM personalizada**: sistema propio, a veces sin servicios de Google (no corre el verificador).

## Cómo se usa
Busca la palabra que te encontraste y su definición aquí; si falta, es un hueco que se añade con su fecha.

---

# La Bandita 301 · Tres decisiones del desarrollador antes de registrarse

*Si mantienes una app, esto te ahorra una tarde de dudas: las tres decisiones que hay que tomar, con sus consecuencias.*

---

## 1 · Decisión 1: ¿completa o limitada?

| | Completa | Limitada |
|---|---|---|
| Coste | 25 USD único | gratis |
| ID | sí | no |
| Dispositivos | ilimitados | 50 |
| Público | todos | pruebas y cerca

Se elige por el uso: si distribuyes a desconocidos, completa; si pruebas con amigos, limitada.

## 2 · Decisión 2: ¿desde dónde se registra?

- Play Console (si ya publicas en Play: un solo sitio para todo).
- Android Developer Console (si distribuyes fuera de Play).
- API (CI/CD, automatizado).

## 3 · Decisión 3: ¿cómo se documenta?

- En el README: qué camino tomaste y qué espera el usuario.
- En el release: el paquete registrado.
- En la clave de firma: respaldo seguro (sin ella no hay registro).

## 4 · El árbol

```
¿Distribuyes a desconocidos? ──sí──► completa (25 USD)
        │no                               │
        ▼                                  ▼
   limitada (50)                  registrar en Play/ADC
        │                                  │
        ▼                                  ▼
   pruebas y amigos              documentarlo en el README
```

## 5 · Las trampas

- Elegir completa sin querer gastar: se puede empezar limitada y migrar (sí se puede de limitada a completa).
- Perder la clave.
- No documentar: los usuarios no sabrán por qué su instalación pide pasos.

## 6 · En esta casa (medido)

La tabla sale de la FAQ oficial del 2026-12-17: los 25 USD, los 50 dispositivos, la migración de limitada a completa y la (no) inversa.

---

# La Bandita 302 · El futuro: 2027 y lo que no se sabe

*Lo anunciado, lo no anunciado y cómo leerlo sin alarmas.*

---

## 1 · Lo anunciado

- Expansión global de la verificación en 2027 (para apps en dispositivos certificados).
- Las tiendas participantes fuera de los cuatro países, cuando toque.

## 2 · Lo no anunciado

- Fechas exactas por región.
- Si cambiará el precio o los límites.
- Cómo evolucionarán las herramientas (APIs, flujo).

## 3 · Cómo prepararse

| Si eres… | Haz… |
|---|---|
| Desarrollador | registra tus paquetes antes de 2027 |
| Usuario que sideloadea | aprende el flujo avanzado (una vez) |
| Empresa | revisa tu EMM antes de sep-2027 |
| Rom personalizada | nada: no aplica |

## 4 · Lo que se mide

La política cambia por versiones: se cita la FAQ con su fecha (hoy 17-dic). Lo que era verdad hoy puede cambiar; el enlace oficial es la fuente.

## 5 · Las trampas

- Leer un titular de 2025 como si fuera hoy.
- Planificar con una fecha que no existe.
- Ignorar la expansión hasta 2027 y que llegue.

## 6 · En esta casa (medido)

No se afirma nada sobre 2027 más allá de lo publicado: la expansión global está anunciada, sin fecha exacta.

---

# La Bandita 303 · Resumen de la verificación (una página)

*Lo esencial de la 16, condensado para releer.*

---

## 1 · Los hechos

- Rige desde el 30-sep-2026 en Brasil, Indonesia, Singapur y Tailandia; global en 2027.
- Completa: 25 USD. Limitada: gratis, 50 dispositivos.
- Android 8+ en dispositivos certificados, tiendas participantes.
- ADB y ROM sin GMS: sin cambios. Flujo avanzado: una vez, 24 h, biometría.

## 2 · Los matices

- El sideloading no desaparece: se añaden pasos. Empresas gestionadas, exentas.
- La identidad es el requisito para la distribución completa.

## 3 · El debate, en dos líneas

- Google: seguridad y responsabilidad (más malware en el sideloading).
- Críticos (F-Droid, EFF, Keep Android Open): exclusión del software libre, posible censura, fricción.
- Sin demostrar aún: el impacto final.

## 4 · Tu acción, según quién seas

- Tiendas: nada. Sideloadeas: flujo una vez o ADB. Desarrollador: registra. Empresa: canal gestionado. ROM propia: nada.

## 5 · En esta casa (medido)

Fuente oficial 2026-12-17; debate del borrador 28-jul, así marcado.

---

# La 304 · Detalles técnicos: verificador, servicios de Google y dispositivos

*Cómo encaja la pieza en el sistema, sin ser ingeniero de Android.*

---

## 1 · Las piezas

- **Android Developer Verifier**: vía Google Play services; comprueba instalaciones.
- **Play services**: el paquete que Google actualiza en dispositivos certificados.
- **La tienda**: entrega la app (Play u otras participantes).
- **El APK**: paquete firmado del desarrollador.

## 2 · El flujo técnico (simplificado)

1. Descargas un APK.
2. Se comprueba: firma + registro del desarrollador.
3. Registrado: instala. Si no: bloqueo o flujo avanzado.
4. El aviso de «no verificado» sigue visible aunque instales.

## 3 · Qué NO se comprueba

- El contenido, la calidad ni la seguridad real de la app.

Solo firma y registro: no certifica que no sea malware, sino quién firma.

## 4 · Por qué «dispositivo certificado»

- Tiene servicios de Google (ahí vive el verificador); una ROM sin GMS no lo tiene y no aplica.
- Certificado no significa actualizado: puede seguir certificado sin recibir novedades.

## 5 · El detalle del formulario

- Fase inicial: móviles y tablets en las regiones seleccionadas.
- Otras formas (TV, reloj, coche): registrar recomendado; inicial solo móvil/tablet en esas regiones.

## 6 · En esta casa (medido)

De la FAQ oficial del 17-dic-2026 (entradas de 2025 y 2026).

---

# La 305 · Caso práctico: instalar un lector open source en un teléfono certificado

*Instalar ShinKu desde GitHub en un teléfono certificado, con política o sin ella.*

---

## 1 · El caso

Instalar ShinKu (GitHub) en un teléfono certificado: con política en mi región depende del registro; sin ella (hasta 2027) o con ADB, normal.

## 2 · Los pasos

1. Descarga el APK del release oficial (`arm64-v8a` suele ser el tuyo).
2. Verifica (parte 101): paquete, firma, hash.
3. Al instalar, si avisa «no verificado»: flujo avanzado (una vez, 24 h) o ADB (`adb install`).
4. Abre la app y comprueba la versión.

## 3 · Las decisiones

| Situación | Decisión |
|---|---|
| Solo leo en el teléfono | flujo avanzado una vez |
| Tengo PC | ADB |
| Mi región no tiene la política aún | nada (por ahora) |
| No quiero el aviso | no existe: siempre avisa |

## 4 · Las trampas

- Bajar el APK de un canal raro, instalar el x86_64 en un ARM (`Exec format error`) o saltarse la verificación de firma.
- Desactivar el flujo después y que las actualizaciones fallen.

## 5 · En esta casa (medido)

ShinKu: open source (Apache-2.0), APKs por arquitectura; su memoria pide verificar builds. Le aplica la verificación como a cualquier app.

## 6 · Ejercicio de hoy

Con una app tuya: APK: ______ Firma: ______ Resultado: ______

---

# La 306 · Tu decisión, en tres preguntas

*Qué hacer con esto, según tu caso.*

---

## 1 · Las tres preguntas

1. ¿Sideloadeas? No → **no hagas nada**. Sí → sigue.
2. ¿Puedes usar un PC con ADB? Sí → **ADB**. No → sigue.
3. ¿Vale configurar el flujo una vez (24 h)? Sí → **flujo avanzado**. No → solo tiendas.

## 2 · Si eres desarrollador

1. ¿Distribuyes a desconocidos? → completa (25 USD) o limitada (50 dispositivos).
2. ¿Tienes cuenta de Play? → registra desde ahí.
3. ¿Tienes CI? → automatiza con las APIs.
4. ¿Tu clave está segura? → si no, no habrá registro.

## 3 · La tabla final

| Eres | Haz |
|---|---|
| Usuario de tiendas | nada |
| Sideloader | ADB o flujo (24 h) |
| Desarrollador | registra paquetes |
| Empresa | canal gestionado |
| ROM propia | nada |

## 4 · La regla de oro

Decide una vez, documenta tu decisión y no la cambies por un titular.

## 5 · En esta casa (medido)

Sin hechos nuevos: los del 17-dic como decisión práctica.

---

# La 307 · Seguridad y libertad: cómo pensar el equilibrio (sin bandos)

*Dos bienes reales en tensión; esto la ordena sin elegir bando.*

---

## 1 · La balanza, con Feynman

- **Seguridad**: que nadie te estafe con una app falsa.
- **Libertad**: instalar lo que quieras sin pedir permiso.

Ninguno vale cero: solo seguridad no instalaría nada sin permiso; solo libertad, malware sin aviso. El debate: cuánto de cada uno y con qué mecanismo.

## 2 · Qué dice cada lado (hechos)

- **Google**: la verificación pone responsabilidad detrás de las apps; el sideloading sigue con pasos.
- **Críticos**: la identidad obligatoria excluye a quien no la puede dar; controlar quién publica puede ser censura.
- **Ambos coinciden**: el sideloading no desaparece, ADB sigue y las ROM sin GMS no se ven afectadas.

## 3 · Cómo se evalúa un mecanismo (no una intención)

1. ¿Resuelve el malware? → no del todo sabido. 2. ¿Coste? → medible: 24 h, 50 dispositivos, 25 USD. 3. ¿Alternativa más barata? → abierta (avisos vs. bloqueos). 4. ¿Reversible? → flujo del usuario; registro del desarrollador.

## 4 · La trampa de los bandos

- «Es el mal» no explica el malware de sideloading; «tiene razón» no explica el freno al software libre anónimo.
- Lo mejor: qué dato falta para decidir → la lista de la 283.

## 5 · En esta casa (medido)

Sin partido: hechos fechados, posturas con origen, pregunta abierta con hueco declarado.

---

# La 308 · Otras plataformas: cómo lo hacen iOS, Windows y Linux

*Comparar qué es normal. (Datos generales; manda cada documentación.)*

---

## 1 · iOS

- Fuera de la App Store: cuenta de desarrollador o herramientas, con certificados que caducan.
- La UE abrió tiendas alternativas con la ley de mercados digitales. Es el más restrictivo por defecto.

## 2 · Windows

- SmartScreen («Windows protegió tu PC») avisa; firmar reduce avisos.
- Hay «ejecutar de todas formas», con confirmación.

## 3 · macOS

- Gatekeeper: aviso para apps no notarizadas; se permite en Ajustes, con paso manual.
- Más fricción que Windows, menos que iOS.

## 4 · Linux

- Sin verificación central: tu distro (repos firmados); un binario suelto lo instalas tú.
- El más libre por defecto, y el que más responsabilidad exige.

## 5 · La comparación

| Sistema | Por defecto | Para instalar algo externo |
|---|---|---|
| iOS | muy cerrado | cuenta de desarrollador o tienda alternativa (UE) |
| Android (con política) | medio | flujo avanzado / ADB / registro |
| Windows | aviso | «ejecutar de todas formas» |
| macOS | aviso | ajuste manual |
| Linux | abierto | tú decides |

Android queda en medio: ni el más cerrado ni el más abierto.

## 6 · En esta casa (medido)

Detalle general y cambiante: se cita para comparar, no como ley.

---

# La 309 · Cierre de la verificación: lo que se puede afirmar hoy

*El último resumen, con las fechas al lado y los huecos dichos.*

---

## 1 · Lo que se puede afirmar (17-dic-2026)

- Rigen en 4 países desde el 30-sep-2026; global en 2027. Completa: 25 USD; limitada: 50 dispositivos, sin ID.
- ADB y ROM sin servicios de Google, sin afectar. El flujo de 24 h es la vía del usuario.

## 2 · Lo que es hipótesis

- El impacto real en el software libre y si el flujo basta para el usuario normal.
- El porcentaje de malware no verificado (la cifra de Google no tiene auditoría independiente).

## 3 · Lo que no se sabe y no se inventa

- Fechas exactas de la expansión 2027, evolución del coste y conclusiones de las investigaciones de competencia.

## 4 · Las correcciones que hizo esta serie

- El borrador del 28-jul daba la fecha como futura: hoy rige. Decía 20 dispositivos: hoy la FAQ dice 50. Cada corrección lleva fuente y fecha.

## 5 · La frase final

Una política no se juzga por el titular, sino por lo medido: qué bloquea, qué permite, a qué coste y qué falta.

---

# La 310 · Las fuentes de esta serie, explicadas una por una

*Qué es cada fuente y cómo usarla, para verificar sin fiarte de mi palabra.*

---

## 1 · Las que leí hoy (17-dic-2026)

**1 · Página oficial (`Developer/developer-verification`)**: programa, cronología y caminos; 30-sep ya pasada, global en 2027, cuentas y flujo. Es la que manda.

**2 · FAQ oficial (`Developer/developer-verification/guides/faq`)**: preguntas fechadas; 25 USD, 50 dispositivos, ADB sin espera, exenciones y guía open source. Cada dato lleva «Last updated».

**3 · Blog de Android Developers (jun-2026)**: anuncio de regiones desde el 30-sep; contexto de región y fecha.

## 2 · Las que cito del borrador (28-jul) y NO re-abrí hoy

- Jason Bayton (análisis empresarial); Technology y The Hacker News (reportes de la fecha); foro de F-Droid, la EFF y Keep Android Open (críticas).
- Se citan sin reabrir hoy.

## 3 · Cómo evalúo una fuente

1. ¿Primaria (el proyecto) o secundaria (un medio)? 2. ¿Tiene fecha? 3. ¿Coincide con otra? 4. ¿Qué interesa a quien la escribe?

## 4 · Por qué la fuente primaria manda

Porque puede cambiar el hecho: un medio resume mal; la página oficial es lo que Google aplica (leída dos veces: página y FAQ, con fechas).

## 5 · En esta casa (medido)

Página y FAQ leídas hoy; debate, no re-abierto. Dato con origen se corrige; sin origen, se queda mal.

---

# La 311 · Una carta para quien mantiene una app

*Para quien lee esto con su proyecto abierto: lo que importa, en orden.*

---

Si mantienes una app, la política te pide, sin ruido:

1. **Decide**: completa (25 USD, todos) o limitada (gratis, 50 dispositivos): la de tu caso.
2. **Registra** cada paquete con su clave de firma; sin clave no hay registro.
3. **Guarda la clave** como el activo más valioso de tu proyecto.
4. **Documenta** la decisión en el README: que tus usuarios sepan qué esperar.
5. **Automatiza** si tienes CI: las APIs existen.
6. **Sin pánico** con los titulares: el sideloading sigue, con pasos.

Y lo principal: la confianza viene de la transparencia, no de la verificación. Un paquete registrado que miente sigue mintiendo: verifica quién firma, no si es bueno; eso lo decides tú. Proyecto pequeño sin identidad: quedan la limitada y el flujo de tus usuarios, fricción con alternativas, no el fin.

Si te parece injusto, dilo donde se decide, con fecha y número: primero medir, después opinar. Orden sin herramienta que la mida no entra en el acta: mide qué te cambia y decide con eso. Si cambia la política, se vuelve a medir. Con eso queda dicha. Bien dicha.

---

## 🧾 Lo que se probó

- Leídas hoy (2026-12-17) la fuente primaria Developer/developer-verification y su FAQ Developer/developer-verification/guides/faq con las fechas de cada entrada.
- Contrastado con el borrador del 28-jul: se corrigieron dos datos (la fecha ya vigente y los 50 dispositivos en vez de 20).
- No se han re-abierto hoy las fuentes del debate (F-Droid, EFF, Keep Android Open): se citan del borrador con esa aclaración.
- Se valida con `validar_publicacion.py` en cada pasada.

## ❓ Preguntas frecuentes

**1 · ¿La política ya está en vigor?**
Sí, desde el 30-sep-2026 en Brasil, Indonesia, Singapur y Tailandia (tiendas participantes, dispositivos certificados Android 8+). Global: 2027.

**2 · ¿Desaparece el sideloading?**
No. Sigue con el flujo avanzado (24 h, una vez) o por ADB.

**3 · ¿Cuánto cuesta verificar?**
25 USD para distribución completa; gratis para la limitada (50 dispositivos, sin ID).

**4 · ¿Y si soy anónimo?**
Cuenta limitada, o que el usuario active el flujo avanzado.

**5 · ¿Me afecta si tengo una ROM personalizada?**
No: sin certificación de Google, el verificador no corre.

**6 · ¿Y con ADB?**
No hay verificación ni espera para ADB.

**7 · ¿Y las empresas con gestión de dispositivos?**
Exentas en dispositivos gestionados; margen hasta sep-2027.

**8 · ¿Es seguro? ¿Debo actualizar algo?**
Hoy no cambia nada para quien usa tiendas oficiales. Si sideloadeas, decide si configuras el flujo avanzado una vez.

## ⚖️ Veredicto

- **Afirmable hoy**: la fecha pasó en los 4 países; la distribución limitada es de 50 dispositivos; ADB y las ROMs no certificadas no se ven afectadas.
- **Hipótesis**: el impacto real sobre el ecosistema libre en 2027 (aún por medir).
- **No se sabe**: el porcentaje real de apps maliciosas no verificadas; el efecto de las investigaciones de competencia.

## 🕳️ Huecos declarados

- No se re-verificaron hoy las fuentes del debate (marcadas).
- La lista de tiendas participantes se conserva del borrador; no se re-abrió hoy la sección de ubicaciones.
- No se ha probado el flujo avanzado en un dispositivo real desde aquí (lo dice también la FAQ: es anuncio/documentación).

## 🔁 Actualización

Medida el 2026-12-17. La próxima medición: antes de la expansión global (2027) o si cambia la FAQ. Vigencia del dato: 30 días.

## 📤 Compartir sin enlaces

Versión sin enlaces para Meta. Recursos por nombre: android-Developers/2026/06/android-developer-verification.html, Developer/developer-verification, Developer/developer-verification/guides/faq, Developer/developer-verification/guides/limited-distribution, Developer/developer-verification/guides/open-source-app-registration. Búscalos en tu buscador; la lista completa está en las versiones privada y pública.
---

😄 **El meme de la casa**

—¿Y ya no puedo instalar mi APK?
—Puedes: solo te pidieron esperar un día y pensar dos veces. Lo que no puedes es tener prisa y seguridad a la vez.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: la puerta nueva no prohíbe entrar; cobra peaje en paciencia.

---

**Nota del corte (17-dic):** re-hecha con la fuente oficial re-leída hoy; se declara que el borrador del 28-jul tenía la fecha como futura y 20 dispositivos.
**Nota de fuentes (17-dic):** lo del debate (F-Droid, EFF, Keep Android Open, reguladores) se cita del borrador y no se re-abrió hoy; se dice para que nadie lo confunda con verificado hoy.

#LaBandita #SoftwareLibre #publicacion #verificacion #desarrolladores #android #cambio #verdad

**Nota de recorte para Meta (corregida 2027-01-01):** las partes 303-311, ausentes en la versión corta anterior, se restauran condensadas antes del cierre, con todos sus encabezados y datos (fechas, 25 USD, 50 dispositivos, cuentas, APIs y fuentes por nombre, sin URLs). Recorte declarado: la 310 se resume por fuente (nombres sin dominios) y la carta de la 311 a sus pasos y cierres; ajuste a ≤47900 car.: se condensan frases de 304-311 sin perder encabezados, fechas, 25 USD, 50 dispositivos, cuentas ni APIs, ni repetir matices de 276-302; el cierre completo (firma, meme, notas) se conserva. La versión íntegra está en la pública y en la privada de esta carpeta.
