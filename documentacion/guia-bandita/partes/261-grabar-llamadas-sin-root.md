# La Bandita 261 · La semilla: grabar llamadas sin root

*Grabar una llamada en Android fue durante años cosa de root. Hoy hay una puerta a medio abrir: el permiso prestado. Esto es lo que de verdad permite y lo que no.*

---

## 1 · La idea, con Feynman

Grabar una llamada necesita dos cosas:
1. **Oír** el audio de la llamada (el micrófono o el canal de voz).
2. **Guardarlo** en un fichero.

Sin root, Android no deja a una app normal oír la llamada directamente: el canal de voz es del sistema. Lo que sí puede es:
- usar el **micrófono** (oyendo la llamada por el altavoz, calidad regular),
- o recibir un **permiso prestado** (Shizuku/ADB) para acceder a lo que el shell puede.

**Con Feynman:** es como grabar una conversación con el teléfono en la mesa (micrófono) o pedir prestado el micrófono de la sala (permiso). Lo primero funciona siempre con peor calidad; lo segundo depende de la sala.

## 2 · Qué hace ShizuCallRecorder

Es una app Android (Kotlin, GPL-3.0) que graba llamadas usando Shizuku como vía de permisos. Su repo (https://github.com/kitsumed/ShizuCallRecorder) lo declara y se mide hoy: ★2.363 · último push 2026-12-16 · licencia GPL-3.0 leída del árbol.

Lo que **no** se ha verificado aquí: su código, línea a línea. Se dice antes de instalarla, no después.

## 3 · Los límites reales (medidos en esta casa)

Con Shizuku (permisos de `adb shell`) se puede:
- gestionar apps, congelar, leer estado, ajustar opciones,
- pero **no** escribir en el sistema ni tocar el kernel.

Grabar depende del fabricante: algunos Android bloquean el audio de llamada a toda app; otros lo permiten con el permiso adecuado. Por eso la misma app funciona en un teléfono y no en otro: no es magia, es el sistema.

## 4 · Cómo saberlo en TU teléfono

1. Instálala con Shizuku activo (parte 77).
2. Haz una llamada corta (de prueba, a tu buzón).
3. Comprueba que el fichero existe y se oye.
4. Si no se oye: el teléfono bloquea el canal (no es la app).

## 5 · Las trampas

- Creer que «sin root» = «sin permisos»: Shizuku es un permiso prestado, no ausencia de permiso.
- Suponer que funciona igual en todos los fabricantes.
- Grabar sin consentimiento (la parte siguiente).
- Instalar APKs de fuera del release firmado.

## 6 · En esta casa (medido)

- Shizuku https://github.com/RikkaApps/Shizuku · ★36.870 · Apache-2.0 · push 2025-06-18 (el original quieto).
- La regla de honestidad: si falta vía, se dice en gris con el motivo; y un botón no puede decir «grabado» si no grabó.
