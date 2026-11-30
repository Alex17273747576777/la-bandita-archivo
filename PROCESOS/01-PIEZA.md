# 01 · Fabricar una pieza

**Entrada:** un tema con repos candidatos medidos hoy y la banda del canal.
**Salida:** un maestro en `Arena-Reimagined/01-PUBLICACIONES/<canal>/`, sus derivados, y un envío
congelado en `docs/envios/NN-AAAA-MM-DD/`.

> **Nota del 2026-11-30.** Este proceso describía una salida que ya no existía (primero
> `Arena-Reimagined/01-PUBLICACIONES/`, retirada el 15-nov; después `docs/envios/<canal>`, que tampoco
> es donde vive un maestro). La secuencia de abajo es la que se siguió, de verdad, para la pieza 03:
> cada paso dice qué herramienta lo cierra y qué compuerta lo impide.

## Secuencia

| # | Paso | Herramienta | Qué cierra el paso |
|---|---|---|---|
| 1 | Elegir tema y canal | `docs/PENDIENTES.md` | tema sin repetir de las últimas tres piezas |
| 2 | Medir hoy, y dejar el JSON | `tools/medir_estrenos.py` (o `tres_lecturas.py`) | N medidos, 0 «sin medir» por error propio, JSON con hora |
| 3 | Declarar la novedad | `docs/CALENDARIO-DE-NOVEDADES.json` | una entrada `NOV-…` con la medición del día |
| 4 | Escribir el maestro con el molde | Método Feynman (4 pasos) + ANEXO A del CORAZON | mapa 5-12 · «En una página» 3-5 · fichas · preguntas 6-12 · tabla · glosario · meme · notas fechadas |
| 5 | Derivar | `tools/derivar_plataformas.py` | cuatro derivados; WhatsApp partido por trozos de ≤4.000 |
| 6 | Declarar la pieza y sus derivados | `docs/bandas.json` | `piezas["NN"]` con cuerpo medido y `derivados` |
| 7 | Congelar el envío | `docs/envios/NN-AAAA-MM-DD/` + `LEEME.md` con sha256 | G9 compara la huella con el maestro de hoy |
| 8 | Compuertas | `tools/manual_gate.py --verificar` y `tools/vara.py` | VERDE y `fallos: NINGUNO` |
| 9 | Sellar y empujar | `tools/atestar.py` + `git push` | lote nuevo encadenado al anterior |

## Reglas del proceso

- **No se escribe sin censo.** Si la medición del día no está en disco, la pieza no empieza.
- **El Método Feynman (4 pasos)** se aplica a cada tanda: concepto en la fuente, explicación simple,
  lagunas con vuelta a la fuente, y analogía con su límite declarado.
- **Una cifra sin hora miente.** Toda cifra que se publique lleva su JSON y su hora de corte; si se
  remide, se conserva la anterior al lado (`estrellas_29_nov`) en vez de borrarla.
- **Un 404 no es un apagón.** «No hay entrega» es un dato; «no se pudo medir» es un hueco. No se
  mezclan, y el hueco se declara.
- **No se entrega sin verde.** Un rojo se corrige en el texto o en la herramienta, nunca en la
  compuerta. Si la compuerta está mal, se arregla la compuerta **y** se le pone prueba.
- **El derivado no se edita a mano**: si un canal rompe formato, se ajusta el generador.
- **Una pieza, un tema.** Y la hora del corte es un dato de la pieza, no del reporte.

## Salidas que deben quedar en el árbol

Maestro + derivados en `Arena-Reimagined/01-PUBLICACIONES/<canal>/` · `docs/bandas.json` con la pieza
declarada · `docs/envios/NN-AAAA-MM-DD/` con sus cuatro mensajes y su `LEEME.md` · el JSON de la
medición en `docs/` · la novedad en el calendario · el sello del día.
