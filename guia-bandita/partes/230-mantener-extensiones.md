# La Bandita 230 · Mantener extensiones a largo plazo (para quien hereda una)

*Una extensión vive más de lo que su autor imagina. Esto es la guía de mantenimiento para quien se hace cargo de una.*

---

## 1 · Primero, el inventario

- ¿Qué sitios cubre?
- ¿Qué versiones de la API usa?
- ¿Tiene pruebas?
- ¿Quién la mantiene ahora?

## 2 · El ciclo de vida

1. **Activa**: el sitio no cambió.
2. **Rota**: el sitio cambió → se arregla.
3. **Sin autor**: hay que decidir (continuar o retirar).
4. **Retirada**: el sitio murió → se declara.

## 3 · Cómo se arregla una rota

1. Abrir el sitio (el que entiendas).
2. Ver qué HTML da.
3. Comparar con el selector de la extensión.
4. Cambiar el selector mínimo.
5. Probar con 3 series y 3 capítulos.
6. Publicar versión nueva.

## 4 · Cómo se retira

- Se declara (README + issue).
- Se quita del índice.
- Se conserva el código como historia.
- No se deja una extensión que miente («funciona» y no carga).

## 5 · Las trampas

- Arreglar el sitio A rompiendo el B.
- Publicar sin subir la versión (nadie actualiza).
- Cambiar la firma (todo el mundo reinstala).
- Mantener una extensión muerta por cariño.

## 6 · En esta casa (medido)

- El proyecto congeló paquetes para no romper las extensiones viejas.
- Un catálogo con dos filas por paquete se propuso a una fila: el mantenimiento también es catálogo.
- La regla: una extensión retirada se declara, no se deja fingiendo.

## 7 · Ejercicio de hoy

Elige una extensión sin autor activo:
1. ¿Sitio vivo? ______ 2. ¿La continuarías? ______ 3. ¿O la declararías retirada? ______
