# La Bandita 224 · Seguridad: qué puede hacer una extensión maliciosa

*Una extensión es código de terceros corriendo en tu teléfono con acceso a la red y a tus datos de lectura. Esto dice qué puede pasar y cómo reducirlo.*

---

## 1 · Qué puede hacer (capacidades reales)

- Leer tu biblioteca e historial (si la app se lo da).
- Hacer peticiones a internet (cualquier sitio, no solo el que dice).
- Enviar datos a un tercero (tu biblioteca, sin que lo veas).
- Consumir batería y datos.
- Molestarte con anuncios o redirecciones.
- Romper la app.

## 2 · Qué NO puede hacer

- Acceder a `/system` (sin root).
- Leer los datos de otras apps (aislamiento de Android).
- Instalar otra app sin permiso.
- Saltarse la verificación de Google.

## 3 · Cómo se reduce el riesgo

- Instala extensiones de repositorios conocidos.
- Usa pocas extensiones, las que necesitas.
- Revisa: ¿el código está en un repo público? ¿la firma es estable?
- Revoca extensiones que no uses.
- No instales APKs «de regalo» de extensiones.

## 4 · El caso real del linaje

Los issues de extensiones tratan firmas y duplicados: dos repos con el mismo paquete y distinta firma = confusión (y riesgo si instalas la equivocada).

## 5 · Las trampas

- Creer que «está en la lista oficial» = seguro.
- Instalar 40 extensiones «por si acaso».
- Ignorar que una extensión puede ver tu historial.
- Dar permisos raros a la app que las carga.

## 6 · En esta casa (medido)

- Se verifica la firma de los APK antes de confiar (`apksigner`).
- La regla: no fingir un arreglo; un botón que dice «aplicado» sin aplicar es el peor fallo.
- Las extensiones del taller se evalúan como cualquier código de terceros.

## 7 · Ejercicio de hoy

Con tus extensiones:
1. Cuántas tienes: ______ 2. De cuántos repos distintos: ______
3. Cuántas no usas: ______ → desinstálalas hoy.
