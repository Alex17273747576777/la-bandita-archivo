# La Bandita 162 · El certificado de un informe: quién, cuándo y con qué

*Vigésima tercera herramienta. Un informe sin firma ni fecha es un rumor con formato. El certificado lo hace verificable: autor, fecha, fuente, alcance y huecos.*

---

## 1 · Qué lleva un informe certificable

- **Qué**: el asunto en una línea.
- **Quién**: autor (persona o agente) y cómo se hizo (a mano / con IA / con herramienta).
- **Cuándo**: fecha y hora si importa.
- **Con qué**: comandos, versiones, repos y hashes consultados.
- **Alcance**: lo que cubre.
- **Huecos**: lo que no se pudo medir, con motivo.
- **Estado**: VERDE / VENTANA / ROJO.

## 2 · Por qué no basta con «lo revisé»

«Lo revisé» no se puede repetir ni refutar. «Ejecuté pytest en el commit X y dio 13 passed» sí.

## 3 · El certificado en esta casa

Los informes del taller citan: fecha, commit, salida y límites. Ejemplo: «09: 50.083 caracteres · VERDE · medido el 15-dic».

## 4 · Las trampas

- Firma sin fecha (o fecha sin firma).
- Alcance elástico («revisé todo» sin lista).
- Huecos omitidos (el informe parece completo).
- Estado inventado («todo verde» sin salida).

## 5 · Ejercicio de hoy

Firma tu último informe (aunque sea una nota para ti) con el certificado completo de la sección 1.
