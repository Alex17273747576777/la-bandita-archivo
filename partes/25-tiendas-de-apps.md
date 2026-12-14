# La Bandita 25 · Tiendas de apps: Play, F-Droid, Appteka y qué riesgo tiene cada una

*Todas instalan apps. No todas son iguales: cambian quién revisa, quién cobra y qué te piden a cambio.*

---

## 1 · La idea, con Feynman

Una tienda es un mercado: hay mercados con inspector de sanidad y mercados de pulgas. En el de pulgas puedes encontrar una joya, pero inspeccionas tú.
La tienda no es buena o mala por sí: lo es el control que hace y lo que te pide.

---

## 2 · Las tiendas, comparadas

| Tienda | Quién revisa | Ventajas | Riesgos / lo que pide |
|---|---|---|---|
| **Google Play** | Google, automático + manual | apps actualizadas, facturación, fama | cuenta Google, anuncios, rastreadores en muchas apps, puede retirar apps |
| **F-Droid** | Comunidad, por construcción desde el código | solo open source, reproducible, sin cuenta | catálogo menor, apps a veces viejas |
| **Appteka** | Curaduría propia (catálogo de apps y juegos) | encuentras lo que no está en Play | verifica cada APK: firma, permisos, versión |
| **GitHub Releases** | Nadie: el autor directo | la fuente original, sin intermediario | tú eres el inspector: hash, firma, permisos |
| **APKPure/APKMirror** | Variable | versiones antiguas | pueden estar modificadas: se comparan hashes con el original |
| **Tiendas de mods** | Nadie | apps «gratis» | riesgo alto: código ajeno, anuncios, cuentas |

---

## 3 · Cómo se elige

- ¿La app está en su repo original? → descárgala de ahí (con hash).
- ¿Es open source y está en F-Droid? → F-Droid (reproducible).
- ¿Solo en Play? → Play, y revisa permisos.
- ¿Solo en una tienda alternativa? → verifica firma y hash antes de instalar.

**La regla que nunca falla:** la fuente original manda; las demás se auditan.

---

## 4 · Las trampas

- **«Gratis» en una tienda de mods**: casi siempre hay algo a cambio (anuncios, datos, cuenta).
- **Actualizaciones de otra tienda**: si instalaste de una tienda, actualiza de la misma; mezclar firmas da error o dos apps.
- **APK de Telegram**: sin hash publicado no es una release.
- **Tiendas con «instalador automático»**: revisa los permisos que piden ellas mismas.

---

## 5 · En esta casa (medido)

El catálogo de Appteka se censa con un procedimiento propio (`01-censar-catalogo-appteka.py`), que distingue categoría vacía de red caída (no dar un cero silencioso). Y el adb/válido del teléfono es el de Termux, porque los binarios oficiales de Google son x86-64 (medido).

---

## 6 · Ejercicio de hoy

Para una app que uses, responde:
- Tienda de la que la instalaste: ______
- ¿Su repo original está vivo? ______
- ¿Firma coincide con la de la tienda? ______ (si instalaste el APK, `apksigner verify`)

Si las tres respuestas son coherentes, tu instalación es sólida.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
