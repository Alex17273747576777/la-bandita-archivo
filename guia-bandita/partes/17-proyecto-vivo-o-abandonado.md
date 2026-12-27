# La Bandita 17 · Proyecto vivo o abandonado (sin suponer)

*El proyecto de ayer puede estar muerto hoy. Esto enseña a saberlo en dos minutos, con datos y no con la fecha de un video.*

---

## 1 · La idea, con Feynman

Una app es como una panadería: si el panadero abre cada día, el pan está fresco; si lleva dos años cerrada, lo que haya en el mostrador ya no sirve, aunque el letrero siga puesto.
La pregunta «¿está viva?» se responde mirando las señales, no el letrero:

- ¿Cuándo se horneó por última vez? → último commit.
- ¿Queda panadero? → mantenedor que responde.
- ¿Hay clientes que vuelven? → issues y PRs atendidos.
- ¿El horno funciona? → CI en verde.

---

## 2 · Las cuatro señales, en orden

### 1 · El último commit (la más importante)
- En la portada del repo: «X días/meses/años atrás».
- Regla de la casa: menos de 6 meses = vivo; 6 meses a 2 años = dormido; más de 2 años = probablemente abandonado (salvo que sea una app «terminada», que también existe: míralo con las otras señales).

### 2 · Los issues y su respuesta
- 500 abiertos con 0 respuestas = nadie está al frente.
- 20 abiertos con respuestas del mantenedor = hay quien cuida.

### 3 · Las releases
- Una release reciente = alguien empaqueta.
- Solo un commit suelto = alguien toca pero no publica.
- Ni commits ni releases = cerrado.

### 4 · La CI
- Verde = sus pruebas pasan hoy.
- Rojo = algo se rompió y nadie lo arregló.
- Ausente = no hay verificación automática: ni buena ni mala señal, pero es un dato.

---

## 3 · Las trampas

- **Las estrellas no son vida**: un repo famoso puede estar muerto con 50.000 estrellas.
- **Un issue cerrado no es un arreglo**: busca el commit que lo cierra.
- **«Archivado» en GitHub**: si el repo está archivado, sus issues no aceptan respuesta: está cerrado por decisión.
- **Un fork vivo no revive al original**: el fork puede estar activo y el original muerto; mira cuál usas.
- **Un README precioso no es un commit reciente**.

---

## 4 · La ficha de vida (rellénala hoy)

```
Repo:                ...
Último commit:       ... (fecha)
Releases:            ... (última y fecha)
Issues abiertos:     ...  ¿responden? sí/no
CI:                  verde / rojo / no hay
Archivado:           sí / no
Veredicto:           vivo / dormido / abandonado
Lo uso igual porque: ...
```

---

## 5 · Qué hacer según el veredicto

- **Vivo**: úsalo; si tiene bug, repórtalo.
- **Dormido**: úsalo con cuidado; si el bug es grave, mira si hay fork activo.
- **Abandonado**: no lo uses para nada crítico; sus fallos de seguridad no se arreglan.
- **Archivado**: se respeta: solo se lee.

---

## 6 · En esta casa

Hay un ejemplo medido: la memoria de un proyecto decía «no quedan issues abiertos» y la API mostraba seis abiertos. La memoria puede mentir por vieja; la API responde hoy. Se cree al dato fresco, con su fecha, no al recuerdo.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
