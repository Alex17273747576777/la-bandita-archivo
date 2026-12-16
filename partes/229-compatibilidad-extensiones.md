# La Bandita 229 · Compatibilidad: por qué una extensión va en una app y en otra no

*Las apps del linaje comparten ADN, pero cada una evoluciona. Esto explica qué significa «compatible» y cómo comprobarlo.*

---

## 1 · La capa común

Todas las apps de la familia hablan una API de extensión parecida: un paquete con clases fijas (`source`, `network`, `manga`/`anime`/`novel`). Una extensión escrita contra esa API funciona en las que la respetan.

## 2 · Lo que puede romper la compatibilidad

- La app cambió la API (aunque sea un método).
- La extensión usa una función nueva que la app vieja no tiene.
- La app es de otro linaje (manga vs anime).
- La firma del APK choca con otra instalada.

## 3 · Cómo se comprueba (sin adivinar)

1. Instala la extensión en la app.
2. Abre el catálogo de la fuente.
3. Prueba una serie: lista, detalle, capítulo.
4. Si falla, el error dice si es de la API o del sitio.

## 4 · La tabla de compatibilidad

| Extensión | App | ¿Funciona? | Nota |
|---|---|---|---|
| ______ | ______ | sí/no | ______ |

Se hace con cada extensión que importe.

## 5 · Las trampas

- Suponer que «el linaje» garantiza compatibilidad.
- Instalar la de otro tipo (anime en lector de manga).
- Reportar en la app un fallo que es de la extensión.

## 6 · En esta casa (medido)

- ShinKu congela `source-api` y `network` en `eu.kanade.tachiyomi` por compatibilidad binaria.
- El catálogo de Nox tiene tres índices por tipo: cada app toma el suyo.

## 7 · Ejercicio de hoy

Prueba una extensión en dos apps del linaje (si tienes dos):
1. Extensión: ______ 2. Funciona en A: ______ 3. En B: ______
