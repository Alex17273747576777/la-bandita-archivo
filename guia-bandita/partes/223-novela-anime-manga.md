# La Bandita 223 · Extensiones de novela y de anime: el mismo oficio, otros datos

*No todas las extensiones leen mangas. La de novela devuelve capítulos de texto; la de anime, episodios y servidores de vídeo. Esto explica en qué cambian.*

---

## 1 · Manga, novela y anime: tres formas

| Tipo | Qué devuelve la fuente | Dificultad típica |
|---|---|---|
| Manga | lista de páginas (imágenes) | paginación, imágenes protegidas |
| Novela | capítulos de texto (HTML/texto) | parseo de texto, capítulos largos |
| Anime | episodios y servidores de vídeo (enlaces) | extractores por servidor, cifrado |

## 2 · La novela

- El «capítulo» es texto, no imagen: el lector debe formatearlo bien (párrafos, negritas).
- Suele haber capítulos pagados u ocultos: la extensión solo ve lo público.
- La importación local (TXT/FB2) es la alternativa sin fuente.

## 3 · El anime

- Cada episodio puede tener varios servidores.
- Cada servidor suele tener su propio «extractor» (cómo sacar el vídeo).
- Es lo más frágil: un servidor cambia y se rompe solo ese.
- El reproductor (mpv, ExoPlayer) hace el resto.

## 4 · Qué comparten

- El mismo esqueleto de API (lista, detalle, capítulos, páginas).
- El mismo problema: el sitio cambia.
- La misma regla: sin captchas, con respeto.

## 5 · Las trampas

- Suponer que el texto llega limpio: viene con HTML y basura.
- Mezclar tipos en una app sin soporte (una app de manga no lee novelas: comprueba su catálogo).
- Un extractor de vídeo que depende de una web concreta (se rompe a menudo).

## 6 · En esta casa (medido)

- El repositorio de Nox publica tres índices (manga, anime, novela), cada uno con su formato: el mismo ecosistema, tres tipos.
- Kototoro lee manga, novela y vídeo: su comunidad lo cubre por conectores.
- AniZen es de anime: su catálogo es el de anime.

## 7 · Ejercicio de hoy

En tu app, cuenta:
1. Extensiones de manga: ______ 2. De anime: ______ 3. De novela: ______
4. ¿Cuál es la más frágil según tú? ______
