# Tablero de estrenos · corte 2026-11-30 (AST)

*Los veinte estrenos más grandes del lote medido el 29-nov, con la cifra de estrellas remedida el
30-nov a las 21:40 AST. Cada fila sale de `docs/MEDICION-ESTRENOS-2026-11-29.json`; ninguna se escribe
a mano.*

**TL;DR —** de 120 repositorios nacidos desde el 1 de agosto, 48 se quedaron fuera con motivo (34 sin
entrega, 14 con entrega sin adjuntos) y quedan 30 estrenos. De esos 30, **21 publican su propia firma o
suma** y **9 solo tienen el hash que calcula GitHub**. La fama no viene con la huella: el más firmón
—`storytold/pdfcraft`, 22.096 estrellas— pone 24 firmas o sumas; el que más estrellas tiene
—`Ebony-Vinyl/dsh-our-free-model`, 90.713— tiene una sola.

## Los veinte primeros, con lo que se midió

| Repositorio | ★ | Licencia | Nació | Última entrega | Adjuntos | Huella propia |
|---|---:|---|---|---|---:|---:|
| `Ebony-Vinyl/dsh-our-free-model` | ★90713 | NOASSERTION | 2026-09-24 | v2.9.2 · 2026-11-29 | 3 | 1 |
| `storytold/photocraft` | ★82168 | Apache-2.0 | 2026-09-30 | v0.23.1 · 2026-11-12 | 52 | 22 |
| `eternity4719/HowToLiveBetter` | ★78001 | CC-BY-4.0 | 2026-09-07 | epub-latest · 2026-09-18 | 4 | 0 |
| `boykopovar/AnyPS5` | ★63301 | GPL-2.0 | 2026-08-03 | v0.1.5 · 2026-11-11 | 25 | 0 |
| `Niko1221/Strata` | ★49218 | MIT | 2026-09-24 | v0.2.23 · 2026-11-27 | 47 | 6 |
| `storytold/craft-anything` | ★45757 | Apache-2.0 | 2026-10-31 | v0.6.1 · 2026-11-12 | 50 | 22 |
| `yetone/magpie` | ★43292 | MIT | 2026-09-23 | v0.1.5140 · 2026-11-30 | 17 | 2 |
| `anywhere-labs/dsh-desktop` | ★37052 | MIT | 2026-08-13 | v2.0.24-next · 2026-11-18 | 11 | 1 |
| `NandhaKishorM/laya` | ★36056 | Apache-2.0 | 2026-09-18 | v0.5.7 · 2026-11-29 | 2 | 0 |
| `ccch1mneyyy/dsh-Go` | ★34625 | AGPL-3.0 | 2026-10-25 | v1.5.0 · 2026-11-29 | 6 | 1 |
| `KnifeLemon/Filee` | ★32568 | MIT | 2026-09-29 | v2.5.0 · 2026-11-16 | 20 | 10 |
| `wheresryan22/anatomy` | ★29776 | MIT | 2026-10-08 | v1.1.0 · 2026-10-12 | 1 | 0 |
| `milind-soni/OpenMausBot` | ★29097 | Apache-2.0 | 2026-08-11 | v0.1.187 · 2026-11-29 | 24 | 1 |
| `BaaRai/ARTEX` | ★25842 | AGPL-3.0 | 2026-10-08 | v0.7.0 · 2026-11-21 | 7 | 1 |
| `lexmount/moli` | ★24653 | Apache-2.0 | 2026-08-10 | v1.1.28 · 2026-11-26 | 8 | 0 |
| `google/elephant-goldfish-model` | ★24034 | Apache-2.0 | 2026-09-13 | v0.1.1 · 2026-11-06 | 3 | 1 |
| `firecrawl/anydoc` | ★23767 | MIT | 2026-08-03 | v0.2.5 · 2026-11-18 | 15 | 0 |
| `jub0t/Concat` | ★23288 | AGPL-3.0 | 2026-08-25 | v0.2.13 · 2026-11-27 | 15 | 1 |
| `Droid-Deck/DroidDeck` | ★22647 | GPL-3.0 | 2026-09-24 | 0.7.11 · 2026-11-25 | 5 | 1 |
| `storytold/pdfcraft` | ★22096 | Apache-2.0 | 2026-09-30 | v0.22.0 · 2026-11-23 | 54 | 24 |

## Lo que este tablero no dice

- No dice que ninguno funcione: no se ejecutó. «Apto» aquí significa que hay entrega, que tiene
  adjuntos y que se sabe si el autor firma lo que publica.
- No dice que los descartados sean malos: dice que no tienen nada que bajar, que es otra cosa.
- No cuenta las estrellas como mérito. Son un dato de fama, y esta casa no recomienda por fama (N05).

## Cómo se repite

```
GH_TOKEN=… python3 tools/medir_estrenos.py --desde 2026-08-01 --cuantos 30
GH_TOKEN=… python3 tools/vara.py        # G7 pide cada repositorio citado a la API
```

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
