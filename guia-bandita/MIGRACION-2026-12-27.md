# Migración 2026-12-27 · guia-bandita → la-bandita-archivo

El repositorio `Alex17273747576777/guia-bandita` (privado en GitHub) pasa a vivir en
`la-bandita-archivo/guia-bandita/`, que es la copia canónica de trabajo desde esta fecha.
El repo de origen queda como respaldo histórico; no se borra desde aquí.

## Qué se trajo

- El árbol completo de `origin/main` (tip `0d310ce` «fusion: 06 corregida y ampliada»):
  publicaciones, partes, borradores, archivo-viejo, publicaciones-viejas, taller-informes
  y los documentos `00-*`/`README.md` de la raíz. 1521 ficheros en total con lo preservado abajo.
- Las ramas `fork/06-cierre` (`f090a42`) y `fork/14-brujula` (`0f83643`) ya son ancestoras de
  `main` (sus fusiones están en el árbol traído); no se copiaron como carpetas separadas.

## Qué se preservó sin mezclar

- `ramas/fork-14-brujula-local/06-canserbero.md`: copia del fichero **sin commitear** que quedó
  en el clon local sobre la rama vieja `fork/14-brujula` (28.521 car., +89 líneas sobre su base).
  Es trabajo anterior a la fusión de la pieza 06 en `main` (52.868 car., VERDE); se guarda tal
  cual para que nada se pierda, pero **no** sustituye a `publicaciones/06-canserbero.md`.

## Escaneo previo

Árbol escaneado en busca de patrones de credencial (`github_pat_`, `ghp_`, `glpat-`, `Bearer …`):
**cero coincidencias**. El patrón genérico `sk-…` dio 17 falsos positivos en el archivo histórico
(competencias con `Magisk-…`, `…ask-for-faith…`), verificados uno a uno sin valores sensibles.
Las credenciales viven solo en el almacén local del taller (`~/.config/sesion/tokens.json`, 600),
nunca en el árbol.
