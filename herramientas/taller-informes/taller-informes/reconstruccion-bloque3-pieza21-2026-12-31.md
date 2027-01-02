# Reconstrucción del bloque 3 · pieza 21 · 31 de diciembre de 2026

## Feynman · plantilla completa

### En palabras simples

Guardar tus cosas en el teléfono no es lo mismo que poder recuperarlas cuando algo se rompe. Una bóveda guarda contraseñas; una app de dos pasos (2FA) guarda códigos temporales; una herramienta de respaldo copia apps o carpetas; la sincronización mantiene dos carpetas parecidas; y un gestor de archivos o galería ordena lo que ves cada día. Si confundes esos papeles —o si te quedas con una app archivada sin darte cuenta—, te arriesgas a perder datos justo el día en que los necesitas.

### Ejemplo

Es como tener un cuarto con fotos, un cuaderno con contraseñas y una maleta de copias. Si dejas la llave del candado dentro de la misma maleta, la maleta no te salva cuando pierdes el llavero. Si solo haces un espejo de tu cuarto hacia otro cuarto (sincronización) y borras un papel por error, el espejo también lo borra. Para dormir tranquilo necesitas saber qué archivo te salva, en qué otro lugar está y cómo comprobar que todavía abre.

### Lo que aún no sé / preguntas abiertas

- No se descargaron ni instalaron APKs, no se verificaron firmas criptográficas de binarios en un móvil y no se ejecutaron copias ni restauraciones reales con Seedvault, Neo-Backup o Android-DataBackup.
- No se probaron migraciones reales de `andOTP` a `Aegis`/`Stratum`, ni la apertura cruzada de un archivo `.kdbx` entre `KeePassDX` y `KeePass2Android`, ni el despliegue de `Vaultwarden`, `Immich` o `PhotoPrism`.
- Varias utilidades secundarias citadas en dos envíos históricos antiguos (`freeotp-android`, `ente`, `open-keychain`, `rclone`, `nextcloud/server`, `Buge-Files`, `ghost-files`, `TeleDrive`, `Hexora`, `twig`, `AF-File-Manager`, `KArchiver`, `MCPBox`) no fueron re-verificadas en este bloque y quedaron fuera de la tabla central en vez de inventar su estado.
- Pregunta siguiente: ¿qué familia restante de las `165` filas `SIN EQUIVALENTE` reales del mapa (o `166` según saldo nominal heredado) tiene mayor afinidad y software cambiante para el Bloque 4 sin invadir los `PARCIALES` ni lo ya cubierto por piezas 01–21?

### Verificado así

Se confirmó `HEAD` (`5ea220937589e4b5f6e3e261601dafc4b22d469a`) y las ramas `github/main` y `gitlab/main`, se extrajo `archivo-viejo/contenido/piezas` fuera del repositorio con `git archive` a `$TMPDIR/viejas-bloque3`, se cotejaron los títulos y repositorios de las 12 filas `SIN EQUIVALENTE` elegidas y se consultó el 31 de diciembre de 2026 la API pública de GitHub más archivos oficiales en `raw.githubusercontent.com` para los 26 repositorios centrales (incluyendo redirecciones, estado `archived`, tags y lectura manual de `LICENSE`/`COPYING`/`LICENSES/` cuando la API devolvió `NOASSERTION` o `null`). Las tres variantes finales se validaron con `validar_publicacion.py`, `wc -m` y un barrido propio de erratas, duplicados y paridad de URLs.

### Ciclo de aprendizaje aplicado

1. **Leer:** mapa base, informe del bloque 2, pieza 20 en sus tres variantes, `00-MOLDE-MEJORADO.md`, regla Feynman y las doce piezas históricas desde el temporal (más los índices de dos stubs en `archivo-viejo/contenido/docs/envios/` en la rama de historial).
2. **Anotar:** separar las cinco capas (llaves, 2FA, copia de apps/sistema, sincronización vs. instantáneas cifradas, gestores y galerías) con URL, estrella, versión/tag, push, estado de archivado y licencia por repositorio.
3. **Reinterpretar:** el hilo común de las doce filas no es una lista suelta de «apps útiles», sino la continuidad de datos personales en Android y el relevo de mantenedores cuando un proyecto se archiva o se detiene.
4. **Analizar:** distinguir hechos observables (API/README/LICENSE al 2026-12-31), inferencias prudentes (qué combinación conviene evaluar según caso) y huecos (ausencia de pruebas en dispositivo, builds o firmas de APK). También se detectó y documentó la discrepancia aritmética de 1 fila en el saldo heredado de bloques previos.
5. **Verificar:** comprobar en vivo los 26 repositorios; leer a mano `COPYING` de App Manager, `LICENSE` de PhotoPrism, `README.md` y `LICENSES/` de Seedvault, y el aviso `# Discontinued` de `syncthing/syncthing-android` / `Unmaintained` de `andOTP/andOTP`; ejecutar el validador externo sobre las tres variantes.
6. **Universalizar:** antes de confiar datos a una herramienta de respaldo o seguridad, confirma si sigue mantenida (no solo si sigue abierta sin archivar), si usa un formato exportable, dónde vive la clave de descifrado y si existe una restauración de prueba. Deja de bastar cuando se requiere auditoría criptográfica, análisis legal o prueba de compatibilidad en una ROM concreta.
7. **Explicar con Feynman:** explicación simple y ejemplo cotidiano arriba; los huecos y preguntas abiertas quedan nombrados.
8. **Archivar:** un único commit local en `main` con las tres variantes de la pieza 21 y este informe, sin push, según instrucción expresa de esta tarea.

### Regla universal aprendida

Un repositorio abierto y con estrellas no garantiza mantenimiento ni recuperabilidad: «no archivado» puede ocultar años de quietud (`Simple File Manager`), «sin releases en GitHub» puede ocultar tags activos (`Seedvault`), y «sincronizado» no equivale a respaldado (`Syncthing-Fork` frente a `restic`/`Kopia`). Para proteger datos hay que verificar mantenimiento actual, formato abierto, copia externa y clave separada, y dejar constancia de lo que no se probó en dispositivo. La regla deja de cubrir conclusiones de seguridad binaria, recuperación garantizada o cumplimiento legal.

## Elección del cluster y justificación de afinidad

El cluster elegido es **respaldo, bóvedas de claves, 2FA y archivos propios en Android** (`publicaciones/21-respaldo-bovedas-y-archivos-android.md` + `-PRIVADA.md` + `-META.md`).

Las doce entradas seleccionadas están todas marcadas `SIN EQUIVALENTE` en el mapa base y no se solapan con bolsillo (pieza 18), audio (pieza 19), procedencia de paquetes/tiendas (pieza 20) ni con los temas cubiertos por las piezas 01–17. Forman un único arco operativo sobre continuidad de datos personales: guardar contraseñas y códigos 2FA, copiar apps y datos del teléfono, sincronizar o respaldar con instantáneas cifradas, mover e inspeccionar archivos ante cambios de dueño (Simple Mobile Tools → Fossify, Syncthing-Android → Syncthing-Fork) y preservar fotos propias fuera del teléfono. Las dos filas de `107-la-galeria-del-barrio` son variantes históricas del mismo subtema (WhatsApp/Facebook); se listan por separado para que el saldo del mapa descuente exactamente cada fichero cubierto sin duplicar recomendaciones.

## Tabla de cobertura y evidencia

Las referencias de línea corresponden a `publicaciones/21-respaldo-bovedas-y-archivos-android.md` en la versión entregada.

| Tema viejo SIN EQUIVALENTE (fichero completo) | Tratamiento en pieza 21 (sección/línea) | Dato verificado el 2026-12-31 | Fuente oficial |
|---|---|---|---|
| La caja del bolsillo (contraseñas, 2FA y sobre) — `archivo-viejo/contenido/piezas/03-La-caja-del-bolsillo-la-libreta-que-se-moja-el-codigo-que-caduca-cada-treinta-segundos-y-el-sobre-que-nadie-prepara-WhatsApp-La-Bandita-2026-11-02-dominicano-ES.html` | «Bóvedas de contraseñas» (L78–99) y «Códigos de dos pasos (2FA)» (L101–128) | KeePassDX `4.6.3` (2026-12-24, GPL-3.0), KeePass2Android `v1.16-r2` (2026-11-30, GPL-3.0), Bitwarden Android `v2026.12.0-bwpm` (2026-12-11, GPL-3.0), Vaultwarden `1.38.0` (2026-12-20, AGPL-3.0); Aegis `v3.4.3` (2026-09-06, GPL-3.0), Stratum `v1.7.0` (2026-11-01, GPL-3.0), andOTP `v0.9.0.1` (2021-06-15, MIT, archivado). | `https://github.com/Kunzisoft/KeePassDX`; `https://github.com/PhilippC/keepass2android`; `https://github.com/bitwarden/android`; `https://github.com/dani-garcia/vaultwarden`; `https://github.com/beemdevelopment/Aegis`; `https://github.com/stratumauth/app`; `https://github.com/andOTP/andOTP` |
| La caja fuerte del bolsillo (repositorios de contraseñas) — `archivo-viejo/contenido/piezas/03-la-caja-fuerte-del-bolsillo-nueve-repositorios-de-contrase-as-medidos-hoy-tres-que-firman-y-seis-que-te-piden-fe-facebook-La-Bandita-2026-11-07-dominicano-ES.html` | «Bóvedas de contraseñas» (L78–99) y «Huecos declarados» (L314–320) | Se descartan conteos viejos de firmas no inspeccionadas; se verifican estados actuales y licencias en GitHub de las cuatro bóvedas centrales y se remite a Publicación 20 para procedencia de APK. | `https://github.com/Kunzisoft/KeePassDX`; `https://github.com/PhilippC/keepass2android`; `https://github.com/bitwarden/android`; `https://github.com/dani-garcia/vaultwarden` |
| Archivos, copias y nubes propias — `archivo-viejo/contenido/piezas/09-Archivos-copias-y-nubes-propias-cuatro-de-diecisiete-dan-la-huella-y-las-dos-herramientas-de-copia-llevan-410-y-185-dias-sin-publicar-Facebook-La-Bandita-2026-11-04-dominicano-ES.html` | «Copias del teléfono» (L130–155), «Sincronización y copias cifradas» (L157–187) y «Mover y revisar archivos» (L189–229) | Se descartan «410 y 185 días sin publicar» y conteos viejos; se verifica al corte Neo-Backup `8.4.0-1` (2026-11-27), Android-DataBackup `2.0.12` (2025-09-20, push 2026-12-26), Syncthing-Fork `v2.2.0.2` (2026-12-15), restic `v0.20.0` (2026-11-19), LocalSend `v1.19.1` (2026-12-12) y Material Files `v1.7.5` (2026-09-20). | `https://github.com/NeoApplications/Neo-Backup`; `https://github.com/XayahSuSuSu/Android-DataBackup`; `https://github.com/researchxxl/syncthing-android`; `https://github.com/restic/restic`; `https://github.com/localsend/localsend`; `https://github.com/zhanghai/MaterialFiles` |
| La bóveda: Seedvault y Neo-Backup — `archivo-viejo/contenido/piezas/36-la-boveda-seedvault-guarda-y-neo-backup-saca-whatsapp-la-bandita-2026-10-15-dominicano-es.html` | «Copias del teléfono» (L130–155) y «Escenario 7»/FAQ 5–6 (L340–346) | Seedvault ★1.909, sin releases en GitHub (`/releases` vacío), tags `16-5.9` y `15-5.9` (2026-06-04), push 2026-12-12, rama `android16`, `Apache-2.0` en README + 6 archivos en `LICENSES/`; Neo-Backup ★4.012, `8.4.0-1` (2026-11-27), AGPL-3.0. | `https://github.com/seedvault-app/seedvault`; `https://github.com/NeoApplications/Neo-Backup` |
| La bodega: Neo-Backup — `archivo-viejo/contenido/piezas/93-la-bodega-neo-backup-la-poliza-que-duerme-fuera-facebook-la-bandita-2026-10-29.html` | Ficha Neo-Backup (L153) y «Qué esperar de un backup de apps» (L143–149) | Neo-Backup `8.4.0-1` (2026-11-27), push 2026-12-08, ★4.012, AGPL-3.0, sin archivar. | `https://github.com/NeoApplications/Neo-Backup` |
| El sótano de las copias (Syncthing, restic, Kopia, Neo-Backup) — `archivo-viejo/contenido/piezas/108-el-sotano-de-las-copias-el-testamento-whatsapp-la-bandita-2026-10-15-dominicano-es.html` | «Sincronización y copias cifradas» (L157–187) y «Tabla rápida» (L437–466) | Syncthing `v2.2.0` (2026-12-08, MPL-2.0); `syncthing/syncthing-android` `1.28.1` (2024-12-03, **archivado**, `# Discontinued`); Syncthing-Fork `v2.2.0.2` (2026-12-15, MPL-2.0, redirección desde `Catfriend1/syncthing-android`); restic `v0.20.0` (2026-11-19, BSD-2-Clause); Kopia `v0.23.1` (2026-06-16, Apache-2.0). | `https://github.com/syncthing/syncthing`; `https://github.com/syncthing/syncthing-android`; `https://github.com/researchxxl/syncthing-android`; `https://github.com/restic/restic`; `https://github.com/kopia/kopia` |
| La caja de oficio del teléfono (archivos, AppManager, copia que cambió de dueño) — `archivo-viejo/contenido/piezas/09-la-caja-de-oficio-del-telefono-archivos-terminal-y-la-copia-que-cambio-de-dueno-facebook-la-bandita-2026-11-01-domini.html` | «Mover y revisar archivos» (L189–229) y «Sincronización» (L157–187) | LocalSend `v1.19.1` (2026-12-12, Apache-2.0); App Manager `v4.1.1` (2026-09-04, `COPYING`: `GPL-3.0-or-later`); Fossify File Manager `1.6.5` (2026-11-21, GPL-3.0); Amaze `v3.11.5` (2026-11-29, GPL-3.0); Material Files `v1.7.5` (2026-09-20, GPL-3.0); redirección `Catfriend1` → `researchxxl`. | `https://github.com/localsend/localsend`; `https://github.com/MuntashirAkon/AppManager`; `https://github.com/FossifyOrg/File-Manager`; `https://github.com/TeamAmaze/AmazeFileManager`; `https://github.com/zhanghai/MaterialFiles`; `https://github.com/researchxxl/syncthing-android` |
| Caja de oficio FOSS (KeePassDX, Aegis, AppManager, Amaze, LocalSend) — `archivo-viejo/contenido/piezas/09-herramientas-foss-caja-de-oficio-facebook-la-bandita-2026-09-22-dominicano-es.html` | Fichas distribuidas por capa (L93, L124, L215, L217, L223) | KeePassDX `4.6.3` (2026-12-24), Aegis `v3.4.3` (2026-09-06), LocalSend `v1.19.1` (2026-12-12), App Manager `v4.1.1` (2026-09-04), Amaze `v3.11.5` (2026-11-29); excluidos Termux/Shizuku/Obtainium por pertenecer a piezas 18/07/20. | `https://github.com/Kunzisoft/KeePassDX`; `https://github.com/beemdevelopment/Aegis`; `https://github.com/localsend/localsend`; `https://github.com/MuntashirAkon/AppManager`; `https://github.com/TeamAmaze/AmazeFileManager` |
| El almacén: Simple File Manager → Fossify — `archivo-viejo/contenido/piezas/32-el-almacen-la-venta-que-quedo-quieta-y-el-fork-que-rescato-la-casa-whatsapp-la-bandita-2026-10-15-dominicano-es.html` | «La lección Simple Mobile Tools → Fossify» (L199–203) y fichas L219, L221 | `SimpleMobileTools/Simple-File-Manager` sin archivar pero detenido: `6.16.1` (2023-09-19), push 2024-06-11, ★1.584; `FossifyOrg/File-Manager` activo: `1.6.5` (2026-11-21), push 2026-12-25, ★1.981, GPL-3.0. | `https://github.com/SimpleMobileTools/Simple-File-Manager`; `https://github.com/FossifyOrg/File-Manager` |
| El mueble de archivos joven (MP Manager, Strata) — `archivo-viejo/contenido/piezas/129-el-mueble-de-archivos-joven-mp-manager-strata-y-los-dos-paneles-facebook-la-bandita-2026-10-29.html` | «Gestores de archivos según tu necesidad» (L205–213) y fichas L227, L229 | MP Manager `1.1.4` (2026-12-17, push 2026-12-31, ★1.279, GPL-3.0); Strata `v1.0.0` (2026-10-16, push 2026-10-16, ★224, AGPL-3.0). | `https://github.com/AbdurazaaqMohammed/MP-Manager`; `https://github.com/CluvexStudio/Strata` |
| La galería del barrio (WhatsApp: Fossify Gallery, Immich, PhotoPrism) — `archivo-viejo/contenido/piezas/107-la-galeria-del-barrio-los-tres-muebles-de-la-foto-whatsapp-la-bandita-2026-10-15-dominicano-es.html` | «Galerías y respaldo de fotos» (L231–257) y «Escenario 5» (L422–424) | Fossify Gallery `1.14.3` (2026-11-21, push 2026-12-27, ★4.114, GPL-3.0); Immich `v4.0.1` (2026-12-21, push 2026-12-31, ★124.959, AGPL-3.0); PhotoPrism `261223-0b3d1d45a` (2026-12-23, push 2026-12-31, ★40.607, AGPL-3.0 + cláusula `Brand Assets`). | `https://github.com/FossifyOrg/Gallery`; `https://github.com/immich-app/immich`; `https://github.com/photoprism/photoprism` |
| La galería del barrio (Facebook: Immich, PhotoPrism — variante) — `archivo-viejo/contenido/piezas/107-la-galeria-del-barrio-los-tres-muebles-de-la-foto-facebook-la-bandita-2026-10-29.html` | «Galerías y respaldo de fotos» (L231–257) | Variante histórica del mismo subtema; los datos vigentes de Immich y PhotoPrism se unifican con el corte del 2026-12-31 (sin duplicar recomendaciones). | `https://github.com/immich-app/immich`; `https://github.com/photoprism/photoprism` |

## Estado del mapa tras el bloque

Verificación aritmética directa contra `taller-informes/reconstruccion-viejas-mapa-2026-12-31.md` (base: **205 SIN EQUIVALENTE**, **157 PARCIALES**, **5 CON EQUIVALENTE**; total **367**):

- Pieza 18 (piloto): **1** ruta `SIN EQUIVALENTE`
- Pieza 19 (bloque 1): **12** rutas `SIN EQUIVALENTE`
- Pieza 20 (bloque 2): **15** rutas `SIN EQUIVALENTE`
- Pieza 21 (bloque 3, este bloque): **12** rutas `SIN EQUIVALENTE` (solape con 18/19/20: **0**)

**Saldo real verificado en disco:** `205 - (1 + 12 + 15 + 12) =` **165 SIN EQUIVALENTE**, **157 PARCIALES**, **5 CON EQUIVALENTE**.

> **Nota de transparencia (R8 · discrepancia heredada de 1 fila):** el informe cerrado de Bloque 1 (`reconstruccion-bloque1-pieza19-2026-12-31.md`) listó 12 rutas y restó `205 - 12 = 193`, sin descontar la fila única cubierta por el piloto (pieza 18). Por eso el informe de Bloque 2 heredó `193 -> 178` (que restando las 12 de este bloque daría `166` nominal). No se reescriben los informes cerrados; aquí se reporta el saldo real contado sobre rutas únicas en disco (**165**) junto con la referencia nominal (**166**) para que no se pierda trazabilidad.

### Propuesta del siguiente bloque

Entre las **165** filas `SIN EQUIVALENTE` restantes, la familia más nítida y cambiante pendiente es la de **genealogía de lectores de manga, cómic, anime y novela** (sucesiones de Mihon/J2K/SY/Komikku/Aniyomi/Animiru/Anikku, rama Kotatsu → Yukimi → Usagi/Kototoro, Miyorare, DropSauce y herramientas de e-reader/KCC/Rakuyomi), verificando cuidadosamente en disco que cada fila elegida no solape con las piezas 12, 13, 17, 18, 19, 20 o 21 ni con los `PARCIALES`. Como segunda opción coherente, está el bloque de **descarga, torrents y red/privacidad en Android** si se reúnen 10–15 filas puramente `SIN EQUIVALENTE` tras leer sus contenidos en el temporal.

## Conteos y validación

Rango de la casa: pública y PRIVADA entre `50.000` y `84.000` caracteres (`wc -m`); META sin URLs y entre `60 %` y `95 %` de la pública.

| Archivo | `wc -m` | Criterio |
|---|---:|---|
| `publicaciones/21-respaldo-bovedas-y-archivos-android.md` | 76.405 | 50.000–84.000 |
| `publicaciones/21-respaldo-bovedas-y-archivos-android-PRIVADA.md` | 81.375 | 50.000–84.000 |
| `publicaciones/21-respaldo-bovedas-y-archivos-android-META.md` | 66.693 | 87,3 % de pública, 0 URLs |

Salida literal de la pasada final del validador externo:

```text
21-respaldo-bovedas-y-archivos-android.md: 76405 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
21-respaldo-bovedas-y-archivos-android-PRIVADA.md: 81375 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
21-respaldo-bovedas-y-archivos-android-META.md: 66693 caracteres · plataforma archivo
VERDE: todas las comprobaciones del molde pasan
```

## Barrido propio de erratas y correcciones previas al commit

- **Ajustes realizados durante la validación antes del commit:**
  1. Se retiraron `★N` usados en prosa narrativa fuera de fichas y se pasaron las fechas de las 26 fichas a formato ISO `(YYYY-MM-DD)` para cumplir `C8` del validador sin perder el año en proyectos antiguos (`andOTP` 2021, `Simple File Manager` 2023, `Syncthing-Android` 2024, `Android-DataBackup` 2025).
  2. Se corrigió el prefijo de la ficha de **Seedvault** de `v16-5.9` (añadido accidentalmente en un intento de prueba) al tag literal oficial `16-5.9` (con mención explícita de `15-5.9` y de que `/releases` está vacío).
  3. Se recortaron bloques finales redundantes en la pública para dejarla en `76.405` caracteres y asegurar que la PRIVADA (con apéndice privado de trazabilidad) quedara en `81.375` (`< 84.000`).
  4. En la variante META se sustituyó el símbolo `★N` por `N estrellas en GitHub` al retirar las URLs, conservando exactamente las mismas cifras y dejando `0 URLs`.
  5. En el barrido de superlativos se sustituyeron «la mejor prueba de fuego» → «una prueba práctica exigente» (PUB/PRIV) y «un clon perfecto» → «un clon exacto» (PUB/PRIV/META).
- **Comprobaciones finales:** palabras consecutivas duplicadas: `0` en las tres variantes; URLs en cuerpo ↔ sección Enlaces de la pública: `26` exactas coincidentes (`0` huérfanas, `0` faltantes); URLs en META: `0`; firma exacta `La Bandita informa a partir de fuentes fechadas.`: `1` en cada variante; espacios finales en línea (`trailing whitespace`): `0` en las tres variantes; única coincidencia de la lista de nombres alternativos: `NeoBackup` dentro de la ruta de carpeta literal `/sdcard/NeoBackup`.

## Límites y estado de trabajo

Análisis documental y estático sobre metadatos públicos de GitHub y archivos oficiales consultados el 31 de diciembre de 2026. No se descargaron ni ejecutaron APKs, no se comprobaron firmas criptográficas binarias, no se restauraron copias reales y no se implementó ningún mecanismo automático de vigilancia futura. El commit es local y contiene exclusivamente los cuatro ficheros de este bloque, sin push.
