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

Esta primera pieza no cita enlaces externos: todo lo que enseña se comprueba con comandos que ya están en tu teléfono (`sha256sum`, `aapt2`, `apksigner`, `yt-dlp`, `ffmpeg`).

---

—¿Y cuál es la guía buena?
—La que puedes comprobar; las demás solo suenan bien.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: si al terminar sabes comprobar algo que antes creías, la guía hizo su trabajo.

---

**Nota del corte (14-dic):** esta pieza reúne las partes escritas del 12 al 14 de diciembre y sustituye al ensamblado anterior; las partes originales siguen en el taller.
**Nota de verificación final (14-dic):** los comandos que enseña existen en este entorno y sus cifras se midieron; los enlaces externos se revisan en cada pasada.
