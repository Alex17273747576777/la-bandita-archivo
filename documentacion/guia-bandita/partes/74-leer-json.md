# La Bandita 74 · Leer un JSON sin ser programador

*Casi todos los datos que ves en una app (tu lista, una extensión, un respaldo) viajan en JSON: texto con llaves. Leerlo es más fácil de lo que parece, y sirve para comprobar cualquier dato.*

---

## 1 · La idea, con Feynman

JSON es una manera de escribir una lista ordenada, como una libreta con apartados:
- `{ }` = una caja (objeto) con etiquetas.
- `[ ]` = una lista de cosas.
- `"clave": valor` = una etiqueta y lo que lleva.
- `,` separa; `:` asigna.

Ejemplo:
```json
{
  "nombre": "ShinKu",
  "version": "2.8.9",
  "modulos": ["app", "domain", "data"],
  "descargas": 5
}
```
Se lee como una ficha: nombre ShinKu, versión 2.8.9, tres módulos, cinco descargas.

---

## 2 · Las cuatro formas que hay dentro

1. Texto (entre comillas): `"app"`.
2. Número (sin comillas): `5`.
3. Verdadero/falso: `true` / `false`.
4. Nulo (vacío): `null`.
Y las anidadas: listas `[]` y objetos `{}` dentro.

## 3 · Para qué lo usas sin saberlo

- Ver el estado de un espejo (`estado.json`).
- Leer la respuesta de una API (`gh api`).
- Comprobar un respaldo (a veces es JSON dentro de un zip).
- Entender el índice de extensiones (`index.min.json`).

## 4 · Cómo mirar un JSON enorme

- Con `jq` en el terminal:
```bash
jq '.repos | length' estado.json        # cuántos repos
jq '.repos[0]' estado.json              # el primero
jq '.repos[] | select(.fallos) | .repo' estado.json   # los que fallaron
```
- O con un editor de texto: buscar `"clave"` y seguir las comillas.

`jq` es el cuchillo suizo del JSON: filtra, cuenta, transforma. Sin él, se lee a ojo.

## 5 · Las trampas

- **Comillas tipográficas** («» o “”) en vez de rectas: no es JSON válido.
- **Coma final** antes del cierre: error clásico.
- **Confiar en el orden**: las claves no tienen orden obligatorio.
- **Confundir `null` con ausente**: null es «existe y está vacío»; ausente es «no está».
- **Leer 1.000 líneas a ojo**: usa `jq`.

## 6 · En esta casa (medido)

- `estado.json` del espejo: un objeto con la lista de repos, cada uno con su cabeza, issues, releases y fecha de lectura.
- El informe de enlaces: `{"fichas": 70, "repos": {...}, "urls": {...}}`, 70 repos todos `vivo`.
- El error de un lector propio: se leía `release-group` cuando la clave es `release-groups`; con `jq` se habría visto en un segundo.

## 7 · Ejercicio de hoy

```bash
echo '{"app":"marea","version":1,"modulos":["a","b"],"vivo":true}' > "$TMPDIR/p.json"
jq '.app, .modulos | length' "$TMPDIR/p.json"
```
1. ¿Qué imprime? ______
2. Y `jq '.vivo'`? ______

---

## 8 · JSON frente a los otros formatos que verás

| Formato | Aspecto | Se usa para |
|---|---|---|
| JSON | `{"clave": valor}` | APIs, estado, índices, respaldos |
| YAML | `clave: valor` con sangría | configuración, workflows de GitHub |
| CSV | `a,b,c` por líneas | tablas, catálogos |
| TSV | `a\tb\tc` | datos con texto que lleva comas |
| XML | `<etiqueta>valor</etiqueta>` | Android (manifest, recursos) |
| TOML | `clave = valor` | configuración (gradle versions a veces) |
| Protobuf | binario | respaldos de la familia Tachiyomi |

Sabes leer JSON → sabes leer casi todo: los demás son variantes con el mismo espíritu (clave y valor, o fila y columna).

Dos consejos que valen en todos:
1. Los espacios y saltos de línea en JSON no importan (menos dentro de las comillas).
2. Si un fichero se ve binario (`�`), no es texto: usa la herramienta de su formato (`protoc --decode`, `unzip`, `jq` si es JSON comprimido con gzip).

Y el rescate universal: cuando algo no parsea, la primera línea del error suele decir la línea y la columna exacta del fallo. Ve allí antes de buscar en todo el fichero.

Un último truco honesto: si un dato te importa, guárdalo con su fecha al lado. Un JSON sin fecha es una foto sin pie: en un mes no sabrás si sigue siendo cierto. En esta casa cada informe lleva su `fecha` y cada espejo su `leidoEn`, justo por eso.

## 9 · Resumen en una línea

JSON se lee como una libreta: cajas `{}` con etiquetas, listas `[]`, comas que separan, comillas para el texto y números sin comillas. Con `jq` se consulta, con la fecha al lado se conserva, y con la primera línea del error se depura. Con eso puedes comprobar cualquier dato de cualquier app sin ser programador: abrir, contar, filtrar y decidir.

Y si un día el dato no cuadra, no lo maquilles: anota la diferencia, busca la causa y publica las dos cifras. Eso es lo que separa un dato de un adorno, y lo que hace que se pueda confiar en la siguiente cifra que escribas.
