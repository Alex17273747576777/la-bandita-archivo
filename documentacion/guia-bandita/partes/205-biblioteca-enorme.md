# La Bandita 205 · Una biblioteca enorme (40.000–100.000 entradas)

*Con miles de series, la app deja de ser «una app» y se vuelve una base de datos con pantalla. Estos son los cuellos de botella reales y qué pedir.*

---

## 1 · Los cuatro cuellos

1. **Consultas sin índice**: cada apertura de pantalla recorre toda la tabla.
2. **Memoria**: cargar la lista entera en imágenes.
3. **Respaldos gigantes**: el OOM ya medido.
4. **Actualizaciones masivas**: una por una en el hilo principal.

## 2 · Los números de la casa

- ShinKu: 1.541 `.kt`; AniZen: 1.220 en main; 39 issues de AniZen abiertos, 6 de ShinKu.
- Un respaldo grande puede agotar un heap de 512 MB (medido).
- El decodificador de páginas trocea en bandas de ~4 MB (medido en el #75).

## 3 · Qué pedir a la app (como usuario)

- Que abra rápido con la biblioteca llena.
- Que los respaldos no la maten (streaming).
- Que la actualización de extensiones no congele la pantalla.
- Que fusione duplicados sin preguntar mal.

## 4 · Qué pedir al desarrollador (como tester)

- Medir con 50.000: arranque, apertura de serie, búsqueda, respaldo.
- Índices en las consultas de lista.
- Paginación de la biblioteca en pantalla.
- Trabajo pesado fuera del hilo principal.

## 5 · Las trampas

- Juzgar la app con 10 series y culparla con 50.000.
- Comprar un teléfono «mejor» cuando el problema era una caché de 483 MB.
- Usar respaldos enormes sin comprobar el espacio.

## 6 · Ejercicio de hoy

1. Tus series hoy: ______
2. Tiempo de apertura de la app (cronométralo): ______ s
3. Si tienes más de 1.000: ¿tarda más que con 100? ______
