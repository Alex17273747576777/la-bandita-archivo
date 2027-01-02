## 🔍 Cómo se verificó

- **Fuente primaria**: API oficial de GitHub, consultada el **2026-12-15**, para cada repo de la familia (estrellas, licencia, último push, temas, release).
- **Licencias**: leídas del árbol (`license.spdx_id` de la API, contrastado con la descripción de cada proyecto).
- **Texto viejo**: extraído de la pieza 109 del archivo (`site/piezas/…omnishizuku…html`, 14.480 caracteres declarados) y reescrito, sin copiar sus cifras sin fecha.
- **Lo que no se midió**: el comportamiento del código de ninguna de las apps. Ninguna ficha de esta casa audita binarios.

## ❓ Preguntas frecuentes

**1 · ¿Shizuku me da root?**
No. Presta permisos de sistema sin tocar el sistema. Es un puente, no una llave maestra.

**2 · ¿Se pierde al reiniciar?**
Sin root, sí: la puerta se cierra y hay que volver a abrirla por ADB inalámbrico.

**3 · ¿Es peligroso?**
Es poder delegado. Peligroso es dárselo a cualquier app sin mirar quién la hizo y qué pide.

**4 · ¿Por qué recomiendas una utilidad con pocas estrellas?**
Porque las estrellas miden popularidad, no mérito. Se recomienda por lo que hace, con la fecha al lado: licencia leída, push de hoy, release publicada, trece temas declarados.

**5 · ¿Y si la utilidad desaparece mañana?**
Por eso se archiva. Lo citado con fecha se puede volver a medir; lo recordado, no.

**6 · ¿Puedo usar dos utilidades a la vez?**
Puedes. Deberías usar una y entenderla antes de sumar la segunda.

**7 · ¿Sirve en Android TV o Wear OS?**
El proyecto lo declara (temas `android-tv`, `wear-os`). No lo he probado en un televisor ni en un reloj: se declara como declaración, no como hecho verificado.

**8 · ¿Por qué hay dos «Shizuku»?**
El original es `RikkaApps/Shizuku` (https://github.com/RikkaApps/Shizuku · ★36.726 · Apache-2.0, quieto desde 2025-06-18); `thedjchi/Shizuku` es un fork vivo (https://github.com/thedjchi/Shizuku · ★7.417 · Apache-2.0). La pieza vieja citaba el fork como «el original»: hoy se distinguen.

**9 · ¿Y Dhizuku?**
Presta permisos de **Device Owner**, otra llave distinta para cosas que Shizuku no alcanza (https://github.com/iamr0s/Dhizuku · ★4.983 hoy · GPL-3.0 · push 2026-12-15).

**10 · ¿Cambió algo desde la pieza de octubre?**
Sí: OmniShizuku https://github.com/krishna3163/OmniShizuku ★10→143 y Apache-2.0→GPL-3.0 (medido 2026-12-15); la lista curada pasó a MIT; Dhizuku 4.066→4.983; y el «original» era un fork. Todo declarado arriba.

## 🧪 Lo que se probó

- Consultas reales a la API de GitHub de los 5 repos (salida usada en las tablas) el 15-dic.
- Lectura del árbol de licencias (SPDX) de cada repo.
- Extracción y lectura completas de la pieza vieja 109 (14.316 caracteres de texto).
- **No se probó**: instalar ninguna app, ni su comportamiento, ni en TV ni en reloj.

## ⚖️ Veredicto

- **Afirmable hoy**: la familia está viva (OmniShizuku y Dhizuku con push de hoy), sus licencias leídas del árbol, y las cifras de la tabla con su fecha.
- **Hipótesis**: que OmniShizuku haga bien lo que dice (no se ha auditado su código).
- **No se sabe**: qué hace exactamente con cada permiso; si TV/Wear funcionan de verdad.

## 🕳️ Huecos declarados

- El contenido de la lista curada no se ha re-medido hoy (cifras del 31-oct citadas con su fecha).
- No se probó en televisión ni reloj.
- No se auditó el código de ninguna utilidad.

## 🔁 Actualización

Medida el **2026-12-15**. Se vuelve a medir la familia antes de citarla otra vez; las cifras de estrellas caducan en semanas. Vigencia del dato: 30 días.

## 🔗 Enlaces

- https://github.com/RikkaApps/Shizuku
- https://github.com/thedjchi/Shizuku
- https://github.com/iamr0s/Dhizuku
- https://github.com/krishna3163/OmniShizuku
- https://github.com/krishna3163/best_shizuku_apps_for_android_no_root

---

😄 **El meme de la casa**

—Compa, ya tengo el taller completo.
—¿Y qué arreglaste?
—Nada, pero mira to' lo que puedo arreglar.

*(Moraleja: el permiso no es el oficio. Empieza con una app, domínala, y después amplías el taller.)*

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el puente presta el paso; el criterio es tuyo.

---

**Nota del corte (15-dic):** re-hecha desde la pieza 109 del archivo; todas las cifras de repos re-medidas hoy y los cambios declarados.
**Nota pendiente (15-dic):** la lista curada se re-mide en la próxima pasada; su contenido no se ha verificado hoy.
