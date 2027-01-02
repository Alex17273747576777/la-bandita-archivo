# La Bandita 28 · Rastreadores (AniList, MAL, Shikimori): qué comparten y qué no

*Los rastreadores sincronizan tu progreso entre apps y dispositivos. Son útiles… y son empresas con sus reglas. Esto enseña qué guardan, qué comparten y qué decides tú.*

---

## 1 · La idea, con Feynman

Un rastreador es un cuaderno compartido: tú apuntas «capítulo 12 de Naruto leído» y el cuaderno se lo cuenta a todas tus apps.
Hay dos cosas que decide el cuaderno, no tú: qué campos guarda y quién puede leerlos. Por eso conviene saber qué le das antes de conectar tu cuenta.

---

## 2 · Los que más se usan

| Rastreador | Fuerte en | Ojo con |
|---|---|---|
| **AniList** | anime y manga, comunidad grande | su API cambia; los tokens caducan |
| **MyAnimeList (MAL)** | el más antiguo, muchos datos | límites de API estrictos |
| **Shikimori** | comunidad rusa, manga y anime | menos documentación en inglés |
| **Kitsu** | interfaz amable | menos usuarios |
| **Trakt** | series y películas | no es de manga |
| **Simkl, Bangumi, TMDB, Jellyfin** | otros usos | dependiendo de la app |

**Nota**: la app que uses define cuáles soporta: mira su lista real, no la que recuerdas.

---

## 3 · Qué se sincroniza (normalmente)

- Estado de la serie (viendo, completado, en pausa…).
- Progreso por capítulo/episodio.
- Puntuación y notas.
- Fechas de inicio/fin.

Lo que **no** suele sincronizarse: tu biblioteca local, las descargas, tus fuentes o tus marcadores internos. Eso vive en la app (y en su respaldo).

---

## 4 · Lo que decides tú

- **Qué cuenta conectas**: puedes usar la app sin ningún rastreador.
- **Qué datos públicos**: la mayoría permite hacer tu lista privada.
- **Revocar el acceso** desde el rastreador o desde la app cuando ya no lo quieras.
- **Qué apps reciben el token**: cada conexión es un permiso.

---

## 5 · Las trampas

- **Perder la contraseña** del rastreador es perder el progreso de años: 2FA y respaldo del correo, siempre.
- **Token caducado**: la sincronización falla sin avisar. Si no se actualiza la lista, revisa la conexión.
- **Dos cuentas**: el progreso se divide. Elige una.
- **Rastreador caído**: la app debe seguir leyendo local (y lo hace: el rastreador es un extra, no el motor).
- **Privacidad**: tu lista pública dice lo que te gusta. Si no quieres, ponla privada.

---

## 6 · Sincronizar al cambiar de app

1. Conecta el mismo rastreador en las dos apps.
2. En la nueva: importa desde el rastreador (no solo desde el respaldo).
3. Verifica 2–3 series al azar: ¿capítulo correcto?
4. Las fechas y notas pueden no coincidir: se declara.

El rastreador no sustituye al respaldo: uno guarda tu lista pública, el otro tu biblioteca privada. **Los dos.**

---

## 7 · En esta casa (medido)

- Los issues propios de AniZen y ShinKu sobre rastreadores (por ejemplo `SyncChapterProgressWithTrack` en los cambios de ShinKu 2.8.8) demuestran que incluso en proyectos vivos hay fallos reales de sincronización: se reportan con versión, serie y pasos.
- La regla de la casa: no se finge un arreglo; se mide con el rastreador real.

---

## 8 · Ejercicio de hoy

- Rastreador que usas: ______
- ¿Tu lista es pública o privada? ______
- ¿Tienes 2FA en su cuenta? ______
- Última sincronización comprobada: ______

Con eso sabes cuánto de tu historial depende de una cuenta y si la cuidas.
