# La Bandita 204 · Migrar de una app a otra sin perder la biblioteca

*Cambiar de lector es normal. Perder años de historial, no. Este es el orden que no falla.*

---

## 1 · El orden (no lo cambies)

1. **Respaldo completo en la vieja** (y anótalo: tamaño, fecha).
2. **Comprueba que la nueva importa ese formato** (su documentación o una prueba).
3. **Instala la nueva al lado** (si el paquete es distinto).
4. **Importa** en la nueva.
5. **Verifica** con números (series, capítulos, categorías).
6. **Usa la nueva una semana.**
7. **Solo entonces** desinstala la vieja (o guárdala).

## 2 · Qué se pierde casi siempre

- Campos propios de la app vieja (ajustes internos).
- Extensiones y fuentes instaladas (se reinstalan).
- Cache y descargas (a veces quedan en carpetas).
- Historial de fechas exactas (según formato).

## 3 · Qué se puede conservar

- Biblioteca, estado, capítulos leídos (formatos estándar).
- Categorías y marcadores (según formato).
- Descargas: copiando la carpeta de la app vieja, si la nueva usa la misma estructura.

## 4 · Las trampas

- Desinstalar antes de verificar.
- Importar dos veces (duplicados).
- Mezclar respaldos de versiones distintas.
- Suponer que el mismo nombre de formato = mismo contenido.

## 5 · En esta casa (medido)

- Los formatos de respaldo varían: `.tachibk` (protobuf), JSON/ZIP (Kototoro/Usagi), y el `applicationId` importa para convivir.
- Los issues propios lo miden: 156 campos de backup con `@SerialName` heredados que no se deben romper.
- Un respaldo de 200 MB puede matar la app al validarse (OOM medido): trocéalo si puedes.

## 6 · Ejercicio de hoy

Antes de migrar:
1. App vieja: ______ 2. Nueva: ______ 3. Formato: ______
4. Series ahora: ______ 5. Tras importar: ______
