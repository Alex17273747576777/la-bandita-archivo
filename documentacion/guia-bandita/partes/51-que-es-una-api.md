# La Bandita 51 · Qué es una API, con ejemplos del mundo real

*API suena a cosa de programadores. Es, simplemente, la ventanilla donde un programa pide algo a otro.*

---

## 1 · La idea, con Feynman

Una API es el mostrador de un restaurante: tú (la app) pides del menú (funciones permitidas), el cocinero (el servidor) prepara, y te devuelve el plato (la respuesta).
No entras a la cocina: pides por el mostrador. Eso protege la cocina y te da un menú claro.

---

## 2 · Ejemplos reales que ya usas

- **La API de GitHub**: `gh api repos/...` pide datos y los devuelve en JSON. Es como pedir «el menú de este restaurante» y que te den exactamente ese plato.
- **La API de AniList**: la app pide tu lista y AniList contesta con tus series y episodios.
- **La API de la tienda de apps**: la app pregunta «¿qué versión hay?» y la tienda responde.
- **La API de un banco** (no pública): el cajero pide «saldo de esta cuenta» y el banco responde.

## 3 · Las piezas de una API

- **Petición**: qué quieres y a quién (`GET /repos/owner/repo`).
- **Método**: leer (GET), crear (POST), cambiar (PATCH/PUT), borrar (DELETE).
- **Parámetros**: filtros (`?state=open`).
- **Autenticación**: la llave (token) que dice quién eres.
- **Respuesta**: datos (JSON) y un código (200 bien, 404 no existe, 403 prohibido, 500 error del servidor).

## 4 · Los códigos, en lenguaje humano

| Código | Significa |
|---|---|
| 200 | bien, aquí está |
| 301/302 | se mudó, ve a la nueva dirección |
| 400 | pediste mal |
| 401/403 | no sé quién eres / no puedes |
| 404 | no existe |
| 429 | vas muy rápido, espera |
| 500/502 | el servidor falló |

Con esta tabla ya puedes leer un error sin adivinar.

## 5 · Las trampas

- **Confundir API con app**: la API es el mostrador; la app es el cliente que pide.
- **Guardar tokens en el código**: los tokens son contraseñas (ver la parte de seguridad).
- **No respetar el límite** (rate limit): te bloquean por abuso.
- **No comprobar el código**: un 200 con contenido vacío no es lo mismo que un 404.
- **Suponer la respuesta**: la API es un contrato; se lee su documentación.

## 6 · En esta casa (medido)

- el espejo de estado consulta la API de GitHub: 13 repos en ~20 s, guardando el código HTTP de cada uno (un 404 se declara `parcial`, no se borra).
- números medidos por la API hoy: 70 repos de la guía maestra vivos, 0 borrados; 87 issues abiertos en la cuenta.
- La regla de la casa: se cita la salida de la API con fecha, no de memoria.

## 7 · Ejercicio de hoy

Abre una API pública en el navegador (por ejemplo `https://api.github.com/repos/antigem/antigem`):
1. Código de respuesta: ______
2. Tres campos que traiga: ______
3. Qué pasa si pides un repo que no existe (añade `/nonexistent`) → código: ______

Con eso has visto el 200 y el 404 con tus ojos.
