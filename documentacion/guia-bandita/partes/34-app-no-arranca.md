# La Bandita 34 · Una app no arranca: qué hacer en 5 minutos

*La app se abre y se cierra, o se queda en blanco. Antes de desinstalar (y perder todo), esto.*

---

## 1 · El orden que funciona

1. **Fuerza la detención** (Ajustes → Apps → Forzar detención) y vuelve a abrir. Muchos cuelgues son de una sola sesión.
2. **Reinicia el teléfono**. Suena tonto; resuelve más de lo que parece (memoria llena, servicios colgados).
3. **Comprueba el espacio**: sin almacenamiento, la app no puede escribir su base de datos.
4. **Mira la versión**: ¿actualizaste justo antes de romperse? (ver parte 32).
5. **Prueba con otra red**: si solo falla online, es red, no app.
6. **Respaldo ANTES de nada más**: si la biblioteca vive dentro y aún abre a veces, exporta ya.

---

## 2 · Si sigue sin arrancar

- **Restaurar el APK anterior** (si lo guardaste) y el respaldo.
- **Instalar al lado** un fork con otro carné para leer tu respaldo (parte 30).
- **Reportar** con: versión, teléfono, Android, pasos, error literal (o captura), y si la base de datos es grande.

---

## 3 · El error literal importa

- «Se ha detenido» → crash: necesita logcat.
- Pantalla en blanco → a veces es una carga infinita (red/base).
- «No se pudo restaurar» → el respaldo o la versión.
- «Firma no coincide» → otra tienda/fork (parte 30).

Cada mensaje apunta a una causa distinta: no son el mismo problema.

---

## 4 · Las trampas

- **Desinstalar y reinstalar sin respaldo** → biblioteca perdida para siempre.
- **Probar cinco cosas a la vez** → no sabes qué lo arregló.
- **Instalar el APK de otra tienda encima** → firma distinta, conflicto.
- **Dar todos los permisos «por si acaso»** → no arregla un crash y empeora la privacidad.

---

## 5 · En esta casa (medido)

El código 137 (proceso matado por memoria) es el crash más común en teléfonos modestos al restaurar respaldos grandes: la app entera del respaldo se carga en memoria. Se reconoce por el log y se mitiga con respaldos más pequeños o en streaming cuando la app lo soporte.
