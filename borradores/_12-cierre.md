## ❓ Preguntas frecuentes

**1 · ¿Qué formato conservo?**
El original, tal como lo obtuviste; si conviertes, conserva el original y un derivado, no solo el derivado.

**2 · ¿Cuántas copias necesito?**
Tres copias, en dos soportes, una fuera de casa (regla 3-2-1).

**3 · ¿Cómo sé que una copia está bien?**
Con su hash: `sha256sum` del original y de la copia; si coinciden, es la misma.

**4 · ¿Nube propia o ajena?**
Ajena (Google Drive, Dropbox): cómoda, depende de su cuenta. Propia (Syncthing, Nextcloud): más control, más mantenimiento.

**5 · ¿Puedo borrar el original si tengo el convertido?**
No: el convertido pierde calidad. El original es la fuente.

**6 · ¿Y si la app cierra y se lleva mi biblioteca?**
Por eso la biblioteca se exporta: si no puedes sacar tus datos, no son tuyos.

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-15, medida con `wc -m` en cada parte.
- `ffmpeg`, `sha256sum`, `unzip` y `sqlite3` existen en este entorno (comprobado en la toolchain).
- Se valida con `validar_publicacion.py` en cada pasada.

## ⚖️ Veredicto

- **Afirmable**: la regla 3-2-1 y la verificación por hash funcionan y se probaron aquí.
- **Hipótesis**: que tu colección cabe y te sirve el método.
- **No se sabe**: cuánto tiempo guardan los servicios de nube gratuitos.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan las partes de verificación y mudanza.
- No se ha probado con tu colección real.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/antigem/antigem (la casa)
- https://syncthing.net (sincronización propia, citada en la parte de nube)

---

—¿Y si pierdo el teléfono?
—Si tienes la copia fuera, pierdes el teléfono; si no, pierdes la biblioteca.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: lo que no tiene copia no está guardado: está prestado.

---

**Nota del corte (15-dic):** duodécima publicación, abierta; crece hasta el rango de la casa.
