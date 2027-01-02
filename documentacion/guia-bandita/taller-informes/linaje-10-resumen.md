# Linaje · los 10 forks más activos, escaneados (2026-12-15)

Selección: los 10 forks directos de Mihon/Aniyomi del catálogo de miyomi.app con push más reciente hoy.
Clonados en paralelo (5 a la vez, 315 MB). 8 de 10 coinciden exactamente con la API; **Animetail y anikku difieren en 1 fichero** (2.960 vs 2.961 y 2.344 vs 2.345): se declara; no cambia el análisis de contenido.

## Anti-patrones por repo (ficheros .kt con al menos un uso)

| Repo | runBlocking | readBytes() | Bitmap.createBitmap | synchronized |
|---|---:|---:|---:|---:|
| Animetail | 24 | 15 | 4 | 37 |
| Animiru | 9 | 4 | 1 | 12 |
| Kybio | 3 | 7 | 2 | 18 |
| TachiyomiAZ | 9 | 2 | 0 | 5 |
| TachiyomiSY | 8 | 6 | 3 | 22 |
| anikku | 21 | 7 | 2 | 9 |
| komikku | 34 | 8 | 3 | 14 |
| tachiyomiJ2K | 8 | 7 | 2 | 4 |
| tsundoku | 24 | 18 | 2 | 46 |
| yokai | 24 | 3 | 5 | 5 |

El más cargado: **tsundoku** (96 usos en total de los cuatro patrones). El más limpio de los modernos: **TachiyomiAZ** (16), aunque es un fork histórico.

## Herencia literal entre pares (.kt idénticos byte a byte)

| Par | Ficheros |
|---|---:|
| Kybio ∩ TachiyomiSY | **546** |
| anikku ∩ komikku | 455 |
| Kybio ∩ tsundoku | 424 |
| TachiyomiSY ∩ tsundoku | 408 |
| Animiru ∩ Kybio | 295 |
| Animiru ∩ TachiyomiSY | 273 |
| Animetail ∩ Kybio | 233 |
| Animiru ∩ tsundoku | 233 |

Lectura: miles de ficheros viajan idénticos entre forks. **Un defecto en uno de esos ficheros existe en todos los forks que lo comparten**, aunque cada fork parezca reconstruido. Esa es la «falla generacional» que se pedía detectar: la matriz la hace visible, y el siguiente paso es revisar los ficheros compartidos con más anti-patrones y reportar al original.

## Método

`herramientas/escanear_linaje.py linaje --json` (hash sha256 por contenido, no por ruta).
Informe crudo: `_informes/linaje-10-escaneo.txt` y `linaje-escaneo.json`.
La misma vara que ShinKu (#75): los patrones son hipótesis hasta medirse en dispositivo.
