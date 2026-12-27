# La Bandita 174 · Root y Shizuku a fondo: el árbol de decisión

*La pregunta más repetida: «¿necesito root?». La respuesta corta: casi nunca; la larga es este árbol.*

---

## 1 · El árbol

1. ¿La tarea se hace en Ajustes? → SÍ: no necesitas nada.
2. ¿Se hace con una app normal? → SÍ: usa esa.
3. ¿Necesitas cambiar ajustes ocultos, congelar apps, leer el sistema? → **Shizuku/ADB** (sin root).
4. ¿Necesitas gestionar el teléfono entero como administrador? → **Dhizuku** (Device Owner).
5. ¿Necesitas escribir `/system`, kernel, montar particiones? → **root** (y entonces sí: garantía fuera, riesgo real).

## 2 · Qué puedes sin root (verificado en esta casa)

Sí: identidad `ro.*`, escalas de animación, densidad, tamaño, refresco, DNS privado, congelar/descongelar, limpiar caché, leer SoC/GPU/apps/pantalla.
No: `/system`, kernel, SELinux, driver OpenGL, Vulkan real, falsificar IMEI/MAC (y prohibido además).

## 3 · Los riesgos, por nivel

- Shizuku: medio (se puede revocar; no sobrevive al reinicio).
- Dhizuku: alto (administra el dispositivo).
- Root: el más alto (todo, y cualquier error afecta todo).

## 4 · Las trampas

- Instalar una app «que pide root» para una tarea de Shizuku.
- Creer que Shizuku es root.
- Usar root para algo que Ajustes hace.
- Dar permisos delegados a apps desconocidas.

## 5 · En esta casa (medido)

- El título de la app no puede decir «root» cuando solo hay Shizuku.
- Una casilla gris explicada («necesita root») es mejor que una que miente.

## 6 · Ejercicio de hoy

Tu tarea de hoy: ______
Paso del árbol al que llegaste: ______
Herramienta que necesitas: ______
