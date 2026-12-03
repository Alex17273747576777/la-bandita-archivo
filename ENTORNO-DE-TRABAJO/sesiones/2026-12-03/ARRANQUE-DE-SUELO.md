# Arranque de suelo · la norma que debí seguir desde el primer turno

*Aplicable a todo turno futuro. Escrita con las cifras del fallo, no con buenas intenciones.*

---

## 1. El fallo, medido

```
This session created 5675.3 MB across 78,529 files, past the 128.0 MB / 10,000-file limit.
78,295 files were not saved.
```

Perdí 78.295 ficheros porque construí el trabajo **encima de un árbol que no cabe**:

| Lo que tenía en `/home/user` | Tamaño | Ficheros |
|---|---|---|
| `android-sdk` (con NDK y emulador) | **3,0 GB** | **31.626** |
| `.gradle` (cachés de compilación) | 1,3 GB | — |
| clones de repos Android | 369 MB+ | ~9.000 por clon |

**Un solo SDK revienta el presupuesto entero.** Y encima no es dato: se reinstala en un minuto.

## 2. La norma del suelo

| Qué | Dónde va | Por qué |
|---|---|---|
| Informes, JSON, scripts, notas | **`/home/user`** (persistente) | Es lo único que hay que salvar: pesa kilobytes |
| Clones de repos | **`/tmp`** | Efímeros a propósito; el remoto es la fuente |
| SDK de Android | **`/tmp`** + enlace simbólico | 3 GB y 31.626 ficheros; se rehace con `montar_entorno.sh` |
| Cachés de Gradle | **`/tmp`** + enlace simbólico | 1,3 GB |
| Capturas y artefactos | Comprimidos, y a **Drive + Dropbox el mismo turno** | No caben en Git |

**Tope operativo que me pongo:** si `/home/user` pasa de **100 MB o de 8.000 ficheros**, el turno se
detiene y se limpia **antes** de seguir. Comprobación obligatoria:

```bash
find /home/user -type f | wc -l     # debe quedar por debajo de 8.000
du -sh --exclude=android-sdk --exclude=.gradle /home/user   # por debajo de 100M
```

**Estado tras la limpieza: 7.015 ficheros · 26 MB.** Con margen.

## 3. Dónde vive cada cosa (sincronizado, no local)

| Destino | Qué recibe | Credencial |
|---|---|---|
| **GitHub** `Alex17273747576777/la-bandita-archivo` | todo lo de texto: `ENTORNO-DE-TRABAJO/sesiones/<fecha>/` | `github_fino` |
| **GitLab** `Alex17273747576777/la-bandita-archivo` | espejo idéntico | `gitlab` (cabecera `PRIVATE-TOKEN`) |
| **Codeberg** `Alex1727374757677/la-bandita-archivo` | espejo idéntico (**repo creado hoy**, no existía) | `codeberg` |
| **Dropbox** `/la-bandita/<fecha>/` | paquetes grandes (capturas, tar) | conector |
| **Google Drive** | idéntico a Dropbox, con `id` y `webViewLink` | conector |

Y para repos ajenos: `github_clasico` — sirve para **leer** y para **abrir issues** donde el dueño haya
dado permiso, pero GitHub sigue sin permitir escritura de tokens en repos públicos de terceros.

## 4. Checkpoint

El repo manda: `ENTORNO-DE-TRABAJO/bin/checkpoint.sh escribir|leer`. **Al abrir turno se lee; al cerrar
hito se escribe.** Nunca se empieza de cero. Copia viva en
`ENTORNO-DE-TRABAJO/sesiones/2026-12-03/CHECKPOINT-ACTUAL.md`.

## 5. Las tres reglas que resumen todo

1. **Lo que no está en un remoto, no existe.** El turno siguiente puede empezar con el sandbox vacío.
2. **Publicar no es el final del turno: es cada hito.** Esperar al final es exactamente cómo se pierde
   todo (FALLA-001 y FALLA-003 del registro del repo, las dos reproducidas por mí).
3. **Antes de cada comando pesado, contar.** `git clone` de un repo Android en `/home/user` es, por sí
   solo, la ruina del turno.
