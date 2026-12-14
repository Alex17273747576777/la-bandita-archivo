# La Bandita 14 · Qué NO es open source (y cómo no engañarte)

*Muchas cosas parecen open source y no lo son. Esta parte enseña a distinguirlas con tres preguntas y ejemplos reales.*

---

## 1 · La idea, con Feynman

«Open source» no significa «puedo verlo». Significa «puedo usarlo, estudiarlo, cambiarlo y repartirlo, y el autor me ha dado permiso por escrito».

Es la diferencia entre mirar la vitrina de una panadería (ves el pan) y tener la receta (puedes hacerlo tú). Ver el pan en la vitrina no te da la receta.

---

## 2 · Los cinco impostores más comunes

### Impostor 1 · «Está en GitHub, luego es libre»

Estar en GitHub es publicar. Sin `LICENSE`, el autor conserva **todos los derechos**: puedes leerlo, no usarlo ni copiarlo.

**Cómo lo detectas:** abre la raíz del repo. ¿Hay `LICENSE`? ¿Qué dice?

### Impostor 2 · «Es gratis, luego es open source»

Gratis (*freeware*) ≠ libre. Una app gratis puede ser cerrada: WhatsApp es gratis y no es open source. La palabra inglesa *free* tiene dos sentidos (gratis / libre) y ahí nace la confusión.

**Cómo lo detectas:** busca el código fuente. Si solo hay el APK, es gratis pero cerrada.

### Impostor 3 · «Su código está disponible para leer»

*Source-available* ≠ open source. Algunas empresas publican el código para mirarlo pero **prohíben** usarlo o cambiarlo (por ejemplo, licencias «non-commercial» o «evaluation only»).

**Cómo lo detectas:** lee la licencia. Si dice «solo para evaluación» o «no comercial», no es open source según la definición de la OSI.

### Impostor 4 · «Es open source el proyecto del que salió, no este»

Un fork puede cambiar la licencia (si la original lo permite) o añadir código cerrado. «Sale de un proyecto libre» no hace libre al fork.

**Cómo lo detectas:** mira la licencia del repo **concreto** que vas a usar, no la del abuelo.

### Impostor 5 · «La página de descarga dice "open source"»

Una web puede decirlo sin que sea cierto: es una afirmación, no una prueba. La prueba es el código y la licencia.

**Cómo lo detectas:** ve al repo original y compruébalo tú.

---

## 3 · Las tres preguntas que siempre funcionan

1. **¿Dónde está el código?** (Si no hay código, no es open source.)
2. **¿Qué dice su licencia?** (Nombre y versión, leída del archivo.)
3. **¿Puedo cambiarlo y repartirlo?** (Si la licencia lo prohíbe, no lo es.)

Si alguna de las tres es «no sé», todavía no es un sí.

---

## 4 · Casos reales que enseñan

- **Un repo sin licencia**: código visible, permiso inexistente → solo consulta.
- **Una app «gratis»** en una tienda con anuncios: cerrada, aunque no cueste dinero.
- **Un fork que añade componentes cerrados**: el fork no hereda la libertad del original.
- **Un proyecto con `NOASSERTION`**: GitHub no reconoce la licencia → ábrela y léela tú.

Cada uno de estos casos se resuelve con el mismo trío: código + licencia + permiso.

---

## 5 · Lo que sí es open source (para contrastar)

- F-Droid: cada app con su código y su licencia.
- Termux, Antigem, ShinKu, AniZen: repos públicos con `LICENSE` (GPL, Apache…).
- Python, Node, Git, Linux: los gigantes de siempre, también con licencia.

La diferencia no es la fama: es el permiso escrito.

---

## 6 · Cuidado con el «open» de marketing

Palabras que suenan a lo mismo pero no lo son:

| Palabra | Qué significa |
|---|---|
| Open source | código + licencia que permite usar, estudiar, cambiar y repartir |
| Open core | lo básico abierto, lo «pro» cerrado |
| Source-available | código visible, permiso restringido |
| Freeware | gratis, cerrado |
| Open standards | especificación abierta (no código) |
| Open data | datos abiertos (no el programa) |

Un «open» delante no basta: se pregunta *qué* está abierto.

---

## 7 · Ejercicio de 5 minutos

Toma una app que use un amigo y responde:
1. ¿Dónde está su código? ______
2. ¿Su licencia? ______
3. ¿Puedo cambiarlo y repartirlo? ______
4. Veredicto: open source / gratis / source-available / no se sabe

Si dudas, escribe «no se sabe»: es una respuesta honesta y ya es mejor que una suposición.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
