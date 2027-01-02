# La Bandita 33 · Sistema de comentarios modular: cómo debería ser

*Los comentarios de una app deberían conectarse a muchas comunidades, no a una sola. Esta parte explica qué es un sistema modular y qué pedirle a una app que lo tenga.*

---

## 1 · La idea, con Feynman

Un conector es un adaptador de enchufe: si la app tiene un solo adaptador, solo funciona con un enchufe (por ejemplo, AniList); si es modular, cambias el adaptador y funciona con otros (Shikimori, MAL, Discord...).
Modular no significa «muchos conectores ya», sino «poder añadirlos sin rehacer la app».

---

## 2 · Qué debe tener un sistema modular

- **Una interfaz común**: todos los conectores hablan el mismo idioma (login, leer, publicar).
- **Conectores separados**: cada comunidad en su pieza; si una cae, las demás siguen.
- **Configuración por conector**: elegir cuál usar, activar/desactivar.
- **Errores propios**: «Shikimori no responde» ≠ «no hay internet».
- **Privacidad**: saber a qué servicio se manda qué.
- **Pruebas por conector**: un banco que falle si un conector se rompe.

---

## 3 · La tabla de conectores a desear

| Comunidad | Tiene comentarios por serie | API pública | Estado |
|---|---|---|---|
| AniList | no (foros aparte) | sí | el único que muchas apps conocen |
| Shikimori | sí, tema por serie | sí, y publica | primer candidato real |
| MyAnimeList | foro | API limitada | difícil |
| MangaUpdates | foro | sin endpoint | no |
| MangaBaka | no | su API no expone comentarios | no |
| Discord | canales | bot/API | el más fácil de montar |
| Mastodon / Nostr | federado | sí | ejemplos de comunidad abierta |

Kototoro ya hace algo así con **Nostr**: relés públicos + índices estáticos, sin servidor propio. Es el modelo a imitar.

---

## 4 · Qué pedirle a una app

1. Que el sistema sea de conectores (no un conector suelto).
2. Que se pueda añadir uno nuevo sin tocar los demás.
3. Que los comentarios sean opcionales y privados por defecto.
4. Que cada conector tenga su prueba.

Eso es exactamente lo que piden los issues propios #129 de AniZen («federar comentarios entre conectores en vez de solo AniList») y #72 de ShinKu («primer conector: Shikimori»).

---

## 5 · Las trampas

- **«Modular» de palabra**: si añadir un conector exige tocar 20 ficheros, no es modular.
- **Un conector que lo hace todo**: un solo punto de fallo.
- **Comentarios sin moderación**: cada comunidad tiene sus reglas.
- **Mandar tu identidad a todos**: cada conector, su cuenta y su permiso.

---

## 6 · En esta casa (medido)

- Kototoro: comunidad descentralizada con Nostr e índices estáticos en GitHub Pages, opt-in, con la privacidad en el dispositivo (leído en su `docs/community.md`).
- ShinKu #72/#73: conector de Shikimori en capa de datos, con pruebas y sabotajes (abiertos hoy).
- AniZen #129: federar comentarios entre conectores (abierto hoy).

---

## 7 · Ejercicio de hoy

Piensa en tu lector:
- ¿A qué comunidad comentas hoy? ______
- ¿Podría conectarse a otra sin rehacerlo? ______
- ¿Qué conector pedirías primero? ______

Con eso tienes una respuesta concreta para su repo de sugerencias.
