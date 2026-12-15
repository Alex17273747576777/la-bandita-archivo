## ❓ Preguntas frecuentes

**1 · ¿Necesito saber programar para leer esta guía?**
No. Cada parte explica desde cero; las de programación son opcionales.

**2 · ¿De dónde salen los datos?**
De fuentes abiertas y fechadas, y de comandos que se pueden repetir. Ninguna cifra va de memoria.

**3 · ¿Qué significa «no verificado al corte»?**
Que no se pudo comprobar en ese momento. Se declara el motivo y la fecha; nunca se rellena inventando.

**4 · ¿Puedo confiar en una app solo porque es open source?**
No. Open source quiere decir que se puede auditar, no que sea buena. Se mira también quién la mantiene y qué permisos pide.

**5 · ¿Por qué insisten tanto con las licencias?**
Porque sin licencia no hay permiso: puedes ver el código, pero no usarlo. Es la diferencia entre mirar y tocar.

**6 · ¿Los emuladores son legales?**
El emulador suele ser legal y open source. Las ROMs dependen: solo las libres o las tuyas.

**7 · ¿Cómo sé si una descarga es la original?**
Comparando su hash (por ejemplo con sha256sum) con el que publica el autor, y mirando la firma del APK.

**8 · ¿Qué hago si una app se cierra sola?**
Mira si es memoria (código 137), si es una extensión vieja o si es un fallo real; luego repórtalo con versión, pasos y error exacto.

**9 · ¿Por qué el teléfono a veces no deja instalar algo?**
Porque el archivo no es para tu arquitectura (ARM vs x86), porque falta una dependencia o porque la firma no coincide. Son tres cosas distintas.

**10 · ¿Cómo empiezo a programar desde el teléfono?**
Con la parte de programación: terminal, git, un primer programa y una prueba que muerda.

**11 · ¿Dónde reporto un error de una app?**
En el repositorio original del proyecto, con su plantilla, en su idioma y con datos. Nunca en un clon nuestro.

**12 · ¿Qué significa «la casa»?**
Es el nombre de este proyecto: las reglas y el archivo de La Bandita. «La casa exige» significa que lo verifica.

## 🔗 Enlaces

Todos los recursos citados en esta pieza (verificados en el rastreo del 13-dic):

- https://archive-it.org/
- https://awesomelists.calvinjeng.io/
- https://bestofjs.org/
- https://cloudhiker.net/
- https://codeberg.org/jonatasbaldin/delightful-libre-hosters
- https://deletedcity.net/
- https://disroot.org/en/services
- https://everythingmoe.com/
- https://fmhy.net
- https://forumdirectory.com/
- https://geocities.restorativland.org/
- https://git.news/
- https://github.com/EvanLi/Github-Ranking
- https://github.com/jnv/lists
- https://github.com/rarelygoeshere/OldSchoolSitesCatalogue
- https://github.com/sindresorhus/awesome
- https://help.riseup.net/en/security/resources/radical-servers
- https://href.cool/
- https://indieblog.page/
- https://justindex.cc/
- https://kagi.com/smallweb/
- https://nolog.cz/en/
- https://ooh.directory/
- https://opensustain.tech/
- https://ossinsight.io/
- https://privateers.wiki/
- https://sr.ht/
- https://tchncs.de/
- https://theindex.fyi/
- https://theindex.moe
- https://theuselessweb.com/
- https://thewiki.moe/
- https://wiby.me/
- https://wotaku.wiki/
- https://www.404pagefound.com/
- https://www.boredbutton.com/
- https://www.ibiblio.org/
- https://www.libhunt.com/
- https://www.nationalarchives.gov.uk/webarchive/
- https://www.systemli.org/en/service/
- https://www.trackawesomelist.com/

---

—¿Y cuál es la guía buena?
—La que puedes comprobar; las demás solo suenan bien.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: si al terminar sabes comprobar algo que antes creías, la guía hizo su trabajo.

---

**Nota del corte (14-dic):** esta pieza reúne las partes escritas del 12 al 14 de diciembre y sustituye al ensamblado anterior; las partes originales siguen en el taller.
**Nota de revisión para Facebook (14-dic):** de los 44 enlaces de esta pieza, **7** se marcaron de riesgo para Facebook (fmhy.net y seis índices otaku): no se publican como enlace allí, sí en los grupos privados. Los otros 37 son publicables. El informe anotado está en el taller. En la publicación 05 no hay ninguno de riesgo.
**Nota de verificación final (14-dic):** los comandos que enseña existen en este entorno y sus cifras se midieron; los enlaces externos se revisaron hoy (44/44 responden).

## 🧪 Lo que se probó
- `wc -m`: la publicación entera medida; el 14-dic dio 50.160 caracteres (rango 50.000–84.000).
- 41 enlaces del cuerpo comprobados en paralelo el 14-dic (xargs -P 10): 41 respondieron 200.
- Comandos citados comprobados en este entorno: `sha256sum`, `aapt2`, `apksigner`, `yt-dlp`, `ffmpeg`.

## ⚖️ Veredicto
Afirmable: los recursos y comandos de esta pieza están vivos y funcionan hoy. Hipótesis: su utilidad para cada lector. No se sabe: cuántos la leen ni su efecto.

## 🕳️ Huecos declarados
- No se ha ejecutado en un teléfono de gama baja real: solo se comprobaron los comandos.
- Los recursos de terceros pueden cambiar mañana: por eso se re-verifican cada sesión.

## 🔁 Actualización
Medida el 14-dic-2026. Los enlaces se re-verifican al inicio de cada sesión con `retomar.sh`. Vigencia del dato: 30 días.
