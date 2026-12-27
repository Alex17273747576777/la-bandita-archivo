## ❓ Preguntas frecuentes

**1 · ¿Por qué un APK de PC no corre en el teléfono?**
Porque es otro sistema y otra arquitectura: se mide con `file` (x86-64 vs aarch64) y se declara.

**2 · ¿Qué es el código 137?**
La señal con la que el sistema mata un proceso (normalmente por memoria). Es un dato, no una maldición.

**3 · ¿Borrar caché borra mi biblioteca?**
No: la biblioteca está en datos, no en caché. Pero «borrar datos» sí la borra.

**4 · ¿La VPN arregla la red lenta?**
No: cambia por dónde sale. La lentitud se mide (ping, curl) antes de culpar.

**5 · ¿Por qué se calienta al compilar?**
Trabajo intenso de CPU sostenido: es normal; se mitiga con pantalla apagada/hilado limitado.

**6 · ¿Qué partición no debo tocar?**
Las del sistema (`/system`, `/vendor`, `/boot`): sin root no se puede, y con root se puede romper.

## 🧾 Lo que se probó

- Esta pieza se inicia el 2026-12-15, medida con `wc -m` en cada parte.
- Los comandos que enseña (`file`, `free`, `df`, `getprop`, `dumpsys`) existen en este entorno (medido en la toolchain).
- Se valida con `validar_publicacion.py` en cada pasada.

## ⚖️ Veredicto

- **Afirmable**: lo que se mide (arquitecturas, memoria, código 137) con su comando.
- **Hipótesis**: que la explicación sirva a un lector nuevo.
- **No se sabe**: cuántos la leen; no se promete.

## 🕳️ Huecos declarados

- Pieza iniciada: faltan las partes de batería, red y diagnóstico.
- No se ha probado en otros aparatos.

## 🔁 Actualización

Medida el 2026-12-15. Se amplía parte a parte con `wc -m` y el molde. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://developer.android.com (documentación oficial de Android)
- https://github.com/antigem/antigem (la casa)

---

—¿Y por qué se cierra sola?
—Casi siempre: la memoria. Se mide y se dice.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: entender el sistema es dejar de culpar al teléfono.

---

**Nota del corte (15-dic):** undécima publicación, abierta; crece hasta el rango de la casa.
