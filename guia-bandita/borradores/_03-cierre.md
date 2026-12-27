## ❓ Preguntas frecuentes

**1 · ¿Puedo copiar un proyecto open source?**
Depende de su licencia: MIT/Apache casi siempre sí con aviso; GPL/AGPL exigen que tu versión también sea libre. Sin licencia: solo consultar.

**2 · ¿Es legal espejar un repo?**
Si su licencia lo permite y conservas atribución y condiciones, sí. Para analizar, mejor un clon local sin publicar.

**3 · ¿Por qué no puedo copiar el icono?**
Porque el icono es marca y suele tener derechos distintos al código. Se copia el patrón, no la marca.

**4 · ¿Un fork debe cambiar el nombre?**
Sí, casi siempre: el proyecto original lo pide en su guía de contribución, y evita confusión.

**5 · ¿Mi respaldo de una app sirve en otra?**
A veces: depende del formato y del paquete. Se prueba en la app nueva antes de borrar la vieja.

**6 · ¿Qué hago si un enlace de la guía muere?**
Se anota, se busca la fuente alternativa (como el enlace de DarshanComputing, sustituido por su sitio oficial) y se actualiza con fecha.

## 🔗 Enlaces

- https://github.com/fmhy/FMHYedit (el wiki de referencia de recursos, clonado para consulta)
- https://f-droid.org (tienda de apps open source)

## 📎 Apéndice · cómo se verifica esta pieza

- **Longitud**: `wc -m` sobre la publicación entera; el rango de la casa es 40.000–62.000 y el tope de WhatsApp 63.000.
- **Enlaces**: cada URL citada se abre hoy con `curl -o /dev/null -w '%{http_code}'`; una que responda 404 se anota y se busca sustituto, no se borra sin más.
- **Molde**: `python3 herramientas/validar_publicacion.py publicacion.md` ejecuta las 13 comprobaciones (cabecera, mapa real, firma, notas fechadas…).
- **Datos de «en esta casa»**: salen de los informes de auditoría del taller (`_informes/`), fechados; si un dato no se midió, no se escribe.
- **Corrección**: toda errata se corrige de forma visible, con nota fechada, y en la pieza gemela el mismo día.

---

—¿Y cuántas palabras tiene que tener una guía??
—Las que hagan falta para que puedas comprobarla; ni una más.

**La Bandita informa a partir de fuentes fechadas.**

Remate propio: el que conserva el origen de lo que copia no se pierde a sí mismo.

---

**Nota del corte (14-dic):** tercera publicación, abierta con las partes 23 y 24; crece con las próximas partes hasta el rango de la casa.
**Nota de verificación final (14-dic):** medida con `wc -m` y validada con `validar_publicacion.py` antes de darla por publicada.

## 🧪 Lo que se probó
- `wc -m`: 40.478 caracteres (por debajo del mínimo nuevo de 50.000).
- Sus 3 URLs comprobadas el 15-dic: 2 vivas; 1 era un ejemplo de código (`github.com/original/proyecto.git`), sustituido por el marcador `OWNER/REPO`.

## ⚖️ Veredicto
Afirmable: los casos citados salen de auditorías fechadas. Hipótesis: las prácticas propuestas ayudan. No se sabe: si los proyectos citados cambian sus enlaces.

## 🕳️ Huecos declarados
- Longitud por debajo del mínimo nuevo.
- Las políticas de terceros (Meta) pueden cambiar: se re-consultan.

## 🔁 Actualización
Medida el 14-dic-2026. Vigencia del dato: 30 días.
