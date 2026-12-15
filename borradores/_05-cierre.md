## ❓ Preguntas frecuentes

**1 · ¿Necesito saber matemáticas para esto?**
No: se explican los costes con palabras (lineal, binario, cuadrático) y ejemplos. La intuición basta para empezar.

**2 · ¿Qué es lo primero que debo entender?**
El hash y la memoria RAM: explican las descargas, las firmas y por qué «se cierra sola» una app.

**3 · ¿Por qué distinguir «sin medir» de «muerto»?**
Porque un 403 o un timeout no dicen que algo no exista: dicen que no se pudo mirar. Confundirlos es una media verdad.

**4 · ¿Un servidor caído es culpa de la app?**
No siempre: puede ser red, rate limit, proveedor o nuestra propia máquina. Se mide cuál antes de culpar.

**5 · ¿Qué hago si un proceso largo «no termina»?**
Comprobar proceso + log + línea EXIT. Si murió, relanzar (idempotente) y anotar la hora del último cambio.

**6 · ¿Cómo leo un log sin ser programador?**
El primer error, no el último; la línea `Caused by`; y una frase de conclusión. Con eso ya ayuda.

**7 · ¿El candado del navegador me protege?**
Dice que el sitio es quien dice ser, no que sea de fiar: la identidad no es la bondad.

**8 · ¿Qué significa el 137?**
Que el sistema mató el proceso (normalmente por memoria). Es un dato, no una maldición.

**9 · ¿Qué significa «en rango»?**
Que la publicación mide entre 40.000 y 62.000 caracteres con `wc -m`, contados no estimados: por debajo se amplía, por encima se recorta.

**10 · ¿Por qué las notas llevan fecha?**
Porque sin fecha una nota no existe: en un mes nadie sabe si sigue siendo cierta. La fecha es lo que la hace verificable.

## 🔗 Enlaces

- https://api.github.com/repos/antigem/antigem (usado en el ejercicio de la parte 51)
- https://github.com/antigem/antigem (el proyecto de referencia)

---

—¿Y para qué me sirve entender esto?
—Para que cuando algo falle, sepas qué preguntar en vez de qué temer.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el que entiende el mecanismo deja de culpar a la suerte.

---

**Nota del corte (14-dic):** quinta publicación con las partes 49–58; se ampliará si el tema lo pide.
**Nota de verificación final (14-dic):** los ejemplos numéricos citan mediciones reales de la casa y los comandos son los que existen en este entorno.

## 🧪 Lo que se probó
- `wc -m`: 40.032 caracteres (por debajo del mínimo nuevo de 50.000).
- Sus 3 URLs comprobadas el 14-dic: 3 respondieron 200.

## ⚖️ Veredicto
Afirmable: los fundamentos explicados están medidos o citados de la casa. Hipótesis: la explicación es suficiente para un lector nuevo. No se sabe: si sustituye a practicar (declarado que no).

## 🕳️ Huecos declarados
- Longitud por debajo del mínimo nuevo.
- No hay ejercicio ejecutado por un lector real todavía.

## 🔁 Actualización
Medida el 14-dic-2026. Vigencia del dato: 30 días.
