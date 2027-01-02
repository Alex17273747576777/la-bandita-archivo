# La Bandita 185 · GPS: cómo te encuentra y qué comparte

*La ubicación es el dato más delicado del teléfono. Entender cómo se calcula ayuda a decidir cuándo darla.*

---

## 1 · Cómo se calcula

- **GNSS** (GPS, Galileo, GLONASS, BeiDou): satélites; preciso al aire libre; gasta batería.
- **Wi-Fi y torres**: por las redes cercanas; rápido; funciona dentro de casa.
- **Sensores**: acelerómetro/giroscopio para saber hacia dónde vas.

El sistema combina los tres: por eso el «GPS» funciona también sin cielo abierto.

## 2 · Tres permisos, no uno

- Aproximada (ciudad) vs precisa (metros).
- Solo mientras uso vs siempre (peligro: en segundo plano).
- Historial de ubicación (Google): se puede borrar.

## 3 · Qué comparte cada app

- Una app de mapas: tu posición para darte indicaciones (mientras la usas).
- Una app de manga: **no necesita ubicación** (si la pide, sospecha).
- Una red social: puede guardar historial (evítalo).

## 4 · Cómo revisarlo

Ajustes → Ubicación → permisos de apps; y el icono de GPS cuando alguna app lo usa.

## 5 · Las trampas

- Dar «siempre» para algo que solo se usa a ratos.
- Dejar la ubicación activa globalmente para una sola app.
- Publicar capturas con la ubicación visible.

## 6 · En esta casa (medido)

- Regla: un permiso solo si se entiende. Una app de lectura no necesita ubicación.
- En los APKs se ve con `aapt dump permissions` antes de instalar.

## 7 · Ejercicio de hoy

Ajustes → Ubicación:
1. ¿Quién tiene ubicación ahora? ______
2. ¿Alguna app de lectura? ______ (si sí: por qué)
3. Cambia una a «solo mientras uso»: hecho ______
