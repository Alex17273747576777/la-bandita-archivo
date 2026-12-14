# La Bandita 22 · Qué hacer cuando un proyecto muere

*Un proyecto que ya no se mantiene no es un drama: es un hecho. Lo que sí es un problema es quedarse dentro sin saberlo. Esto enseña a reconocerlo y a salir sin perder nada.*

---

## 1 · La idea, con Feynman

Una casa deshabitada no se derrumba de golpe: primero se va el que arreglaba la gotera, luego entra el agua, luego se cae el techo. Un proyecto muere igual:
1. Nadie responde a los issues.
2. Nadie publica versiones.
3. Nadie arregla los fallos de seguridad.
4. Y un día, la app falla en el teléfono nuevo y no hay quien lo arregle.

La señal no es el silencio de un día: es el silencio de meses con issues abiertos.

---

## 2 · Saberlo (las señales)

- Último commit: más de 2 años (o más de 6 meses sin releases).
- Issues abiertos sin respuesta del mantenedor.
- El repo archivado.
- README pidiendo alguien que lo adopte.
- La última release da error en Android nuevo.

Con las señales, se decide: quedarse o salir.

---

## 3 · Antes de salir: tus datos

1. **Respaldo exportado** (y probado, si puedes).
2. **Guarda el APK actual** de la app que usas: aunque no se actualice, seguía funcionando en tu teléfono de hoy.
3. **Anota tu configuración** (fuentes, categorías, ajustes): la nueva app no lo trae todo.
4. **No borres la vieja hasta verificar la nueva.**

---

## 4 · Elegir sustituto (sin caer otra vez)

- Aplica la tabla de elegir entre dos apps.
- Prefiere la que importe el formato de tu respaldo.
- Mira si el sustituto está vivo (parte 17).
- Si no hay sustituto vivo: usa una versión congelada con cuidado, sin datos sensibles.

---

## 5 · Si tú eres quien puede revivirlo (fork)

- Licencia: si permite, se puede continuar.
- Clona, arregla con pruebas, y di claramente que es un fork del original.
- No cambies la marca para confundir.
- Publica con firma propia (otra app, otro paquete).
- Documenta qué cambiaste.

Es el caso de muchos proyectos vivos hoy: nacieron de uno muerto.

---

## 6 · Lo que NO se hace

- No se instala un APK «mod» de un proyecto muerto para que «siga funcionando»: no sabes qué le metieron.
- No se abre un issue pidiendo «revívanlo» sin aportar nada.
- No se recomienda a otros una app muerta como si estuviera viva.

---

## 7 · En esta casa

El espejo de repositorios registra los 13 repos vigilados con fecha de lectura, distingue el que responde 404 como `parcial` (no lo borra) y conserva el último estado bueno. Lo muerto se conserva como historia; no se finge que está vivo.

---

## 8 · Ejercicio de hoy

Mira las señales en una app que uses:
- Último commit: ...
- Issues respondidos: sí/no
- Veredicto: quedarme / buscar sustituto
- Respaldo hecho: sí/no

Ese mini-informe te dice más que cualquier reseña de la tienda.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
