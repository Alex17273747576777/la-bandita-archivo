# La Bandita 157 · El comparador local↔remoto: saber si tu copia es la del servidor

*Decimoctava herramienta. Sin esto, trabajas sobre una copia y no sabes si es la buena. Con esto, en un comando: igual, cambiada, nueva o borrada.*

---

## 1 · Qué hace

Compara cada fichero local con su versión remota por **sha de blob** (el identificador exacto de git), no por tamaño:

- `=` idéntico · `M` modificado · `A` solo local · `D` solo remoto.

## 2 · Por qué por sha

Dos ficheros del mismo tamaño pueden ser distintos (un byte cambia todo). El sha lo detecta; el tamaño no. Es la misma idea que el hash de las descargas (parte 101).

## 3 · Sus modos

- `--repo/--carpeta`: un recurso.
- `--todos`: todos los repos del catálogo que tengan carpeta local.
- `--detalle`: lista cada diferencia.
- `--sincronizar subir`: empuja los A/M en un commit.
- `--sincronizar bajar`: trae los D (y los M **solo con --forzar**: pisarían trabajo local).
- `--json`: registro.

## 4 · Resultados reales de hoy

- `entorno-de-herramientas-de-trabajo`: 4 modificados ocultos → subidos (commit `c93abeac`, 4 OK) → después 0.
- `guia-bandita`: 1 modificado + 2 nuevos → subidos (`118ffc24`, 3 OK).
- ShinKu local: 2.245 ficheros idénticos al remoto.

## 5 · Las trampas

- Sincronizar «bajar» sin pensar: sobreescribe (por eso --forzar).
- Suponer que un D es un borrado tuyo: puede ser un fichero solo remoto.
- No actualizar el catálogo cuando creas un repo nuevo.

## 6 · Ejercicio de hoy

Corre `--todos` y anota:
1. Repo con más diferencias: ______
2. ¿Es local o remoto lo que sobra? ______
3. Qué harás: subir / bajar / nada
