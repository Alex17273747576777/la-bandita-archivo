# La Bandita 225 · Cómo se reporta una extensión rota (y que te sirva)

*El reporte de una extensión cae en el repo de la extensión, no en el de la app. Esto es el reporte que un mantenedor puede usar.*

---

## 1. Dónde va

- **Extensión rota** → repo de la extensión (el que la publica).
- **App rota al instalar extensiones** → repo de la app.
- **Sitio caído** → no es un bug de nadie: espera o busca otra fuente.

## 2 · Lo mínimo del reporte

```
Extensión: <nombre> <versión>
App: <nombre> <versión>
Sitio: <url> (¿abre en el navegador? sí/no)
Qué haces: 1) … 2) … 3) …
Esperado: …
Obtenido: … (error literal)
Frecuencia: siempre / a veces
Captura o log: …
```

## 3 · Lo que hace que te ayuden

- El error exacto (copiado).
- Si el sitio abre en el navegador (descarta el sitio caído).
- Si pasa con una serie y no con otra.
- La versión de la extensión y de la app.

## 4 · Lo que cansa

- «No funciona» sin datos.
- Reportar en el repo de la app lo que es de la extensión.
- Reabrir diez veces.
- Capturas del error en vez de texto.

## 5 · Después del reporte

- Prueba otra fuente mientras tanto.
- Si el mantenedor pide datos, dáselos.
- Si se arregla, actualiza y confirma.

## 6 · En esta casa (medido)

- Los issues propios de extensiones (#111, #116, #123) siguen este molde: paquete, versión, causa medida, propuesta.
- El reporte del modo claro en Miyomi (#96) declaró lo que no pudo verificar: forma parte del molde.

## 7 · Ejercicio de hoy

Toma una extensión caída y rellena el bloque de la sección 2 completo (aunque no lo envíes):
1. Extensión y versión: ______
2. El error literal: ______
3. ¿El sitio abre en el navegador? ______
