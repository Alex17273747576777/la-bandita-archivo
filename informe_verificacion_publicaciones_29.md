# Informe de verificación de publicaciones 29 — Actualizado tras corrección (2027-01-01)

## Alcance
- Publicaciones verificadas:
  - `publicaciones/29-cuando-uno-cae-seguimos-video-reflexivo.md`
  - `publicaciones/29-cuando-uno-cae-seguimos-video-reflexivo-META.md`
  - `publicaciones/29-cuando-uno-cae-seguimos-video-reflexivo-PRIVADA.md`
- Criterios: límite META ≤ 48.000 caracteres (`wc -m`), secciones del mapa (C2: 5–12), preguntas en FAQ (C4: 6–12), ausencia de bloques Nox/Cobertura ajenos, integridad de variantes.

## Resultados tras la corrección (VERDE en C12 / C2 / C4)

| Archivo | Caracteres (`wc -m`) | Entradas de mapa (C2: 5–12) | Preguntas FAQ (C4: 6–12) | Cobertura / Censo Nox | Estado |
|---|---:|---:|---:|---:|---|
| `29-...md` | 23,632 | 12 | 6 | 0 | VERDE (C12/C2/C4; banda larga pública 50k–84k sigue declarada en Apéndice privado sin relleno) |
| `29-...-META.md` | 24,212 | 9 | 6 | 0 | VERDE |
| `29-...-PRIVADA.md` | 25,765 | 12 | 6 | 0 | VERDE (C12/C2/C4; banda larga declarada en Apéndice privado) |

## Cambios aplicados
1. Se convirtieron `Qué decide esta pieza y qué no decide` y `Actualización y vigencia` en subsecciones `###` y se ajustó el `🗺️ Mapa de esta guía` en las tres variantes (pública y privada: 14 → 12 entradas; META: 10 → 9 entradas).
2. Se añadió la 6.ª pregunta verificable en `❓ Preguntas frecuentes` (*«¿Se modificó el archivo original al extraer frames y audio?»*) en las tres variantes (5 → 6 preguntas).
3. Sin mezclas de listas ajenas, sin bloques Nox/Cobertura y sin modificar el archivo original adjunto.

## Verificación realizada con
- Herramientas nativas shell (`wc -m`, `grep`, `awk`), sin Python (conforme a Norma Permanente 1 del 2026-12-31).
- Fecha: 2027-01-01.
