# La Bandita 13 · Qué es una licencia: MIT, Apache, GPL y AGPL, explicadas

*Cuando un proyecto publica su código, la licencia es la que dice qué puedes hacer con él. Es el documento más importante de un repositorio y el que casi nadie lee.*

---

## 1 · La idea, con Feynman

Un programa sin licencia es como una casa con la puerta abierta pero sin dueño que te invite a entrar: puedes verla, pero no tienes permiso de usarla.

La licencia es el permiso escrito del autor: dice si puedes usarlo, copiarlo, cambiarlo y repartirlo, y con qué condiciones.

**Sin licencia no es «libre»**: por defecto, el autor conserva todos los derechos.

---

## 2 · Las cuatro que te encontrarás

### MIT
- La más permisiva y la más corta.
- Puedes usar el código en cualquier proyecto (incluso uno cerrado), cambiarlo y venderlo.
- Condición: mantener el aviso de copyright.
- Ejemplos: React, jQuery, buena parte de las librerías de Python.

### Apache-2.0
- También permisiva, pero con más detalle: incluye una concesión explícita de **patentes**.
- Condiciones: conservar el aviso, indicar los cambios.
- Ejemplos: Android (AOSP), Kotlin.

### GPL (v2/v3)
- «Copyleft fuerte»: si usas código GPL en tu programa y lo distribuyes, **tu programa también debe ser GPL** (el código debe estar disponible).
- No obliga a liberar lo que haces en tu casa; sí lo que distribuyes.
- Ejemplos: Linux, Git, Termux.

### AGPL
- Como GPL, pero cierra el hueco del servidor: si ofreces el programa **como servicio en red**, también debes publicar el código.
- Ejemplos: MongoDB (en su día), Nextcloud, muchos servidores.

---

## 3 · Comparación en una tabla

| Licencia | ¿Puedo usar en app cerrada? | ¿Debo publicar mi código? | Lo que exige |
|---|---|---|---|
| MIT | Sí | No | Aviso de copyright |
| Apache-2.0 | Sí | No | Aviso + cambios + patentes |
| GPL | Solo si mi app es GPL | Sí, si distribuyo | Código de mi app GPL |
| AGPL | Solo si mi app es AGPL | Sí, también si sirvo en red | Código de mi app AGPL |

Ojo: esta tabla es un resumen; la letra exacta manda.

---

## 4 · Otras que verás

- **BSD-2/3**: como MIT, con matices.
- **MPL-2.0**: copyleft suave por archivo (Firefox).
- **LGPL**: GPL para librerías; permite enlazar desde una app cerrada.
- **CC-BY / CC-BY-SA / CC-BY-NC-ND**: para contenido (textos, imágenes), no para código. `NC` = no comercial, `ND` = sin obras derivadas.
- **Unlicense / CC0**: dominio público, sin condiciones.
- **Sin licencia / «todos los derechos reservados»**: solo consultar.

---

## 5 · Las tres trampas reales

**Trampa 1 · «Está en GitHub, luego es libre».**
Falso. Estar publicado es visible; la licencia es la que da permiso. Un repo sin `LICENSE` no es open source.

**Trampa 2 · `NOASSERTION`.**
GitHub muestra `NOASSERTION` cuando no reconoce la licencia. No significa «sin licencia»: hay que abrir el archivo y leerlo.

**Trampa 3 · Buscar «MIT» en todo el README.**
Puede ser la licencia de un proyecto enlazado, no la del repositorio. Solo vale el apartado de licencia o el archivo `LICENSE`.

**Caso real:** siete licencias se escribieron de memoria y varias eran falsas (se puso MIT donde no había nada y CC-BY donde había CC-BY-NC-ND). Lo detectó una comprobación que comparó lo citado con el archivo real.

---

## 6 · Cómo lo compruebas tú

1. Abre el repo original.
2. Busca `LICENSE`, `LICENSE.md`, `COPYING` o un apartado «License» en el README.
3. Lee el nombre y la versión (MIT, Apache-2.0, GPL-3.0…).
4. Si hay varios archivos de licencia, mira también `LICENSES/` (práctica REUSE).
5. Si no hay nada: «sin licencia → solo consulta».

---

## 7 · Qué implica para la bandita

- Puedes **instalar** cualquier app, sea libre o no, desde una fuente oficial.
- Puedes **copiar** código MIT/Apache en tus proyectos.
- Si copias GPL a un proyecto que repartes, ese proyecto debe ser GPL.
- **No puedes** copiar código de un repo sin licencia: solo leerlo.
- Citar y aprender (leer, entender, escribir tu propia versión) es distinto de copiar.

---

## 8 · Lo que no dice una licencia

- No dice si el programa es bueno, seguro ni estable. Eso se mide aparte.
- No te obliga a nada si no distribuyes el programa.
- No sustituye a las leyes de tu país: es un permiso, no un escudo.

---

## 9 · Resumen en cinco frases

1. Sin licencia no hay permiso.
2. MIT/Apache: úsalo casi como quieras, conserva el aviso.
3. GPL/AGPL: si distribuyes, tu código también es libre.
4. Las licencias de contenido no son las de código.
5. Se lee del archivo, nunca de memoria.

---

## 10 · Ejercicio de hoy

Elige tres apps que uses y escribe al lado de cada una su licencia (leída del repo):

1. ____ → ____
2. ____ → ____
3. ____ → ____

Si no encuentras licencia en alguna, escribe «sin licencia: solo consulta». Eso ya es un dato.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
