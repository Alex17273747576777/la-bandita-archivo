# La Bandita 107 · Reproducibilidad: que otro pueda repetir lo que hiciste

*Una medición que solo tú puedes repetir no es ciencia: es testimonio. La reproducibilidad es la diferencia.*

---

## 1 · La idea, con Feynman

Es como una receta: si dices «cocina hasta que esté», no se puede repetir; si dices «20 minutos a 180 grados», sí. Un resultado reproducible lleva su receta completa: aparato, versión, comando, fecha.

## 2 · La receta mínima

```
Qué:      (el comando exacto)
Con qué:  (versión de la app / herramienta)
En:       (aparato, sistema, arquitectura)
Cuándo:   (fecha y hora, zona)
Salió:    (la salida, pegada)
No cubre: (lo que no se probó)
```

Con esos seis, otro puede repetirlo y obtener lo mismo (o saber por qué no).

## 3 · Las trampas

- «Lo probé y funciona» sin comando.
- Una salida recortada a favor.
- Un entorno distinto (mi teléfono vs el tuyo) sin declararlo.
- Resultados que dependen de un secreto (token) que otro no tiene.

## 4 · Qué hacer cuando no se puede reproducir

- Declararlo: «no reproducible en este entorno, por X».
- Dar la parte que sí: el comando, la salida, el aparato.
- Pedir a otro que lo corra (el mantenedor del repo, la comunidad).

## 5 · En esta casa (medido)

- Cada informe lleva su comando o su fuente, y su fecha.
- La regla de la casa: lo que no se midió se declara; y cada cifra sale de un archivo o comando.
- Los push se leen de vuelta (commit + tamaño) antes de decir «subido».

## 6 · Ejercicio de hoy

Elige algo que hiciste hoy y escribe su receta con los seis campos. Si alguno queda vacío, ya sabes qué le falta para que otro lo repita.
