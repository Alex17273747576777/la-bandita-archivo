# EverythingMoe · las apps por categorías, y por qué las 353 webs no entran al tablero

*Corte del 2026-11-28 (fecha de casa, `America/Santo_Domingo`). Complementa a
`CORTE-2026-11-28.md`, que midió los 34 repositorios nuevos. Aquí no se mide nada nuevo: se
**ordena lo que ya está parseado** y se cierra la pregunta de las webs.*

---

## 1 · La pregunta, y la respuesta corta

Se creía que la sección de apps de EverythingMoe tenía **subcategorías aparte de las webs**. Se
revisaron las seis páginas guardadas y **no las tiene**: `apps.html` es una sola lista plana de 91
entradas, sin acordeones ni subsecciones. Lo que sí trae cada entrada es un campo `data-filter` con
etiquetas — plataformas (`Android`, `iOS`, `Windows`, `Linux`, `MacOS`) y género (`Anime`, `Manga`,
`Light Novel`, `Novel`, `Imageboard`). **Las categorías existen, pero como etiquetas por ítem, no como
páginas.** Por eso el corte se deriva de `data-filter` y no de la estructura del sitio.

## 2 · Las 91 apps, por lo que hacen

| Categoría (según sus etiquetas) | Apps | De ellas multiplataforma | Android | iOS | Windows | Linux | MacOS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Solo Manga** | 34 | 16 | 20 | 16 | 10 | 8 | 6 |
| **Solo Anime** | 24 | 12 | 18 | 6 | 12 | 9 | 7 |
| **Anime + Manga** | 11 | 5 | 6 | 3 | 5 | 4 | 4 |
| **Anime + Manga + Light Novel** | 9 | 5 | 9 | 4 | 5 | 2 | 2 |
| **Solo Light Novel** | 9 | 2 | 8 | 0 | 2 | 2 | 1 |
| **Anime + Manga + Novel** | 3 | 3 | 2 | 3 | 3 | 2 | 3 |
| **Solo Imageboard** | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| **Total** | **91** | **43** | 64 | 32 | 37 | 27 | 23 |

*(La suma por columna supera 91 porque una app cuenta en cada plataforma que soporta. Dos entradas
llevan la etiqueta mal escrita `Andoid` —errata del sitio— y se cuentan como Android; ver §5.)*

**Lectura de la tabla:** el manga manda (34 apps solas + 24 compartidas = **57 tocan manga**), pero
**el anime es el que más se mueve de plataforma**: 12 de sus 24 apps son multiplataforma, y sus
números de Windows (12) y Linux (9) superan a los de manga (10 y 8). La razón es visible en los
nombres: el anime se ve en escritorio (Hayase, Shiru, AniVu, Miru) mientras el manga se lee en el
teléfono (Mihon, TachiyomiSY, Kotatsu). El Light Novel es el más cautivo: 9 apps, **solo 2
multiplataforma**, y **ninguna en iOS**.

**Los casos límite, con nombre:**

- **Un solo imageboard:** `Boorusphere`. Es el 1,1 % del directorio y no comparte etiqueta con nadie.
- **Tres apps que cubren todo** (`Anime + Manga + Novel`): `AnymeX`, `Fushi`, `Manatan`. Son las
  únicas que apuntan a ser un cliente universal, y las tres son multiplataforma.
- **Dos "Komikku" distintos:** el de Android (`github.com/komikku-app/komikku`, puesto 3) y el de
  Linux (`codeberg.org/valos/Komikku`, puesto 70). **No es un duplicado del sitio: son dos proyectos
  homónimos.** Nombrarlos igual en un tablero sería un error; por eso se distinguen por su forja.

## 3 · De dónde sale cada app (dato nuevo, y explica por qué el tablero mide lo que mide)

| Dónde vive la app | Apps |
| :--- | ---: |
| Web propia o ficha de tienda (Play, App Store, Microsoft) | 43 |
| Repositorio GitHub completo (URL de repo limpia) | 40 |
| Sitio `github.io` del proyecto (repo detrás, URL no canónica) | 5 |
| Repositorio Codeberg | 2 |
| Subcarpeta de un repo ajeno (`amarullz/kaicodex/tree/main/generated/bin`) | 1 |

Es decir: **solo 40 de 91 apps se pueden medir con la vara del tablero sin ninguna decisión previa**.
Las 5 de `github.io` tienen repo detrás pero la URL no lo dice; las 2 de Codeberg no están en la API
de GitHub; la subcarpeta de Kaicodex no es un repositorio propio (es un binario generado dentro de
otro proyecto, y ese proyecto —`kaicodex`— es precisamente uno de los cuatro sin licencia del corte
anterior). Y 43 simplemente no son código público.

## 4 · Las 353 webs: por qué NO entran al tablero

El tablero de 37 mide **repositorios**: estrellas, licencia, último push, release, checksum. Una web
no tiene ninguno de esos cinco. Meterlas sería cambiar la unidad de medida a mitad de la tabla y
publicar una media que no significa nada. Pero la negativa no basta: aquí está **qué son** esas webs,
medido sobre las 397 entradas.

| Sección de EverythingMoe | Entradas | Repos GitHub | Webs |
| :--- | ---: | ---: | ---: |
| Anime Streaming | 110 | 0 | **110** |
| Manga Reading | 96 | 0 | **96** |
| Novel Reading | 64 | 0 | **64** |
| Apps | 91 | **40** | 51 |
| Misc Tools | 33 | 3 | 30 |
| General Tools | 3 | 0 | 3 |
| **Total** | **397** | **43** | **354** |

*(El recuento por URL da 43 + 354 = 397; la cifra de 44 repos de los cortes anteriores incluía un
repo alcanzable por URL no canónica —`kototoro-app.github.io`— que aquí, con criterio estricto de
URL, cuenta como web. Se deja dicho para que los dos números no se contradigan sin explicación.)*

La estructura importa: **la mitad del directorio (270 de 397) son webs de lectura o streaming**, es
decir, **catálogos de contenido, no software**. No tienen licencia porque no son código; no tienen
release porque no se instalan; y su "último push" no existe porque nadie las mantiene con commits.
Medirlas con la vara del tablero habría producido 354 filas de "sin licencia, sin release, sin
checksum" —un fracaso del instrumento disfrazado de hallazgo del ecosistema—. **La decisión es no
medirlas con esa vara y decirlo**, no esconderlas.

Lo que sí queda pendiente, y se dice para que no se lea como hecho: **no se comprobó si esas 354
webs están vivas**. Sería otro corte, con otro instrumento (código HTTP, DNS, fecha del último
artículo) y otro nombre. No se ha hecho.

**Dominios:** 343 dominios distintos para 354 webs; el más repetido es `mihon.app` con 3 entradas,
seguido de `play.google.com` con 3. La cola larga es total: **243 dominios aparecen una sola vez**.

## 5 · Las dos erratas del sitio, dichas

1. **`Andoid`** (2 entradas): la etiqueta correcta es `Android`. Si se filtra por `Android` a secas,
   esas dos apps desaparecen y el total baja de 64 a 62 sin que nadie lo note.
2. **`Third-party` vs `third party`** (en el corte anterior, filtros): la misma etiqueta escrita de
   dos formas. Contarlas por separado da 7 y 1; juntas, 8.

Ninguna de las dos se corrigió en los datos de origen: se conserva lo que publica el sitio y se
documenta la diferencia. Un tablero que "arregla" en silencio los datos de su fuente no se puede
auditar.

## 6 · Qué se puede afirmar y qué no

**Se afirma:** las 91 apps están clasificadas por género y plataforma según el propio sitio; 43 son
multiplataforma; el manga es la categoría más poblada y el anime la más portátil; solo 40 de 91 son
medibles con la vara del tablero; las 354 webs no son repositorios y por eso quedan fuera.

**No se afirma:** que esas apps funcionen (no se instaló ninguna salvo las seis del corte de
pruebas), que las webs estén vivas, ni que la clasificación del sitio sea correcta —solo se refleja
tal cual—.

## 7 · Reproducible

```bash
cd /home/user/entorno/emo
python3 - <<'PY'
import json,collections
d=json.load(open("emo-parseado.json")); apps=d["apps"]
PLAT={"Android","iOS","Windows","Linux","MacOS","Andoid"}
cat=collections.Counter("+".join(sorted(t for t in a["filtros"] if t not in PLAT)) or "sin etiqueta" for a in apps)
print(cat.most_common())
PY
```

Datos de origen: `emo-parseado.json` (91 apps, 397 ítems en total), `subsecciones.json` (las seis
secciones, sin subcategorías), `cruce.json` (qué entrada es repo y cuál no).
