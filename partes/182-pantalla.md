# La Bandita 182 · Pantalla: refresco, brillo y por qué a veces parpadea

*La pantalla es lo que más gasta y lo que más se nota. Tres conceptos concretos.*

---

## 1 · Refresco (Hz)

- 60 Hz = 60 imágenes por segundo; 90, 120, 144 más suaves.
- Más Hz = más batería.
- Para leer, 60 basta; para desplazarse, se nota.

Comando de estado (si el sistema expone): `dumpsys display | grep -i fps | head -2`.

## 2 · Brillo

- Automático: usa el sensor de luz (lee el entorno).
- Manual: fijo.
- Brillo alto = calor y batería.

## 3 · Por qué parpadea

- **PWM**: muchas pantallas ajustan brillo encendiendo/apagando rápido; a brillo bajo, más perceptible para algunas personas.
- Modo oscuro + brillo bajo: a veces empeora.
- Solución: subir brillo, modo lectura, o ajustar frecuencia si el sistema lo permite.

## 4 · Calor y quemado (burn-in)

Las OLED pueden retener imágenes fijas mucho tiempo (teclado, barra de estado). Mitigación: menos brillo, más variación de contenido.

## 5 · Las trampas

- Forzar 120 Hz siempre (batería).
- Modo oscuro extremo con texto gris (contraste bajo: el texto ilegible es un fallo de accesibilidad).
- Brillo automático que salta en la oscuridad.

## 6 · En esta casa (medido)

- El texto se diseña con contraste AA (4,5:1) porque hay gente que sufre con los grises bajos.
- Una tabla de 256 MB de memoria está limitada por la pantalla: 1.440×3.120 a RGBA son 18 MB por imagen.

## 7 · Ejercicio de hoy

1. Tus Hz actuales: ______
2. Brillo automático: sí/no
3. ¿Te parpadea a brillo bajo? ______
Si la 3 es sí, prueba subir el brillo un punto: es la prueba barata.
