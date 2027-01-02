# La Bandita 36 · El «open core»: lo abierto y lo que no

*Muchos proyectos dicen «open source» teniendo una parte abierta y otra cerrada. No es engaño si se dice claro; sí lo es si se calla.*

---

## 1 · La idea, con Feynman

Open core es una casa con la puerta abierta y una habitación con llave: el salón (el núcleo) es abierto, y la habitación (las funciones «pro») es cerrada y se paga.
No es malo por sí mismo: es un modelo de negocio. Lo importante es saber qué puertas están abiertas.

---

## 2 · La tabla de modelos

| Modelo | Qué está abierto | Qué se paga | Ejemplo de forma |
|---|---|---|---|
| Open source puro | todo | copias o soporte | la comunidad paga servidores con donaciones |
| Open core | núcleo | funciones pro | lo básico gratis, lo avanzado de pago |
| Source-available | código visible | todo uso | solo consulta/limitado |
| Freeware | nada | gratis con anuncios | cerrado |
| SaaS abierto | cliente | servicio | el código está, el servidor no |

---

## 3 · Cómo saber qué te dan

1. Mira la licencia del repo: ¿todo el código o solo una parte?
2. Busca qué funciones son de pago: suele estar en el README o en la tabla de precios.
3. Comprueba si puedes construir la app entera desde el código (a veces falta la part de pago).
4. Lee qué pasa con tus datos si usas el servicio de pago.
5. Decide: para lo que necesitas, ¿basta lo abierto?

---

## 4 · Las trampas

- **«Es open source» cuando solo el cliente lo es**: el servidor sigue cerrado.
- **La función clave detrás del pago**: el proyecto sigue abierto pero la parte que querías no.
- **Cambios de licencia**: un proyecto puede pasar de abierto a cerrado (cada versión conserva su licencia: la que ya tienes no cambia).
- **Dependencia del servicio**: si el pago es el servidor, tus datos están en su casa.

---

## 5 · En esta casa (medido)

- AntiGem: GPL-3.0, con su código en `antigem/antigem` (se lee y se audita).
- La-bandita-archivo: código MIT, contenido CC BY-SA, publicada en GitHub.
- Las herramientas del taller: en un repo propio, con licencia declarada.
- Cuando algo no declara licencia: se marca «solo consulta». Sin permiso, no hay uso, sea gratis o de pago.

---

## 6 · Ejercicio de hoy

Elige una app «gratis con versión pro»:
- Lo que uso está en la parte abierta: sí / no / no sé
- Lo que pago (si pago): ______
- ¿Puedo exportar mis datos? ______
- Veredicto: suficiente / no suficiente

Si marcas «no sé» en la primera, esa es justo la pregunta que la app debería responder en su README.
