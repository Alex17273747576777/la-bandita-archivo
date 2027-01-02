# La Bandita 83 · Preguntas de la fila

*Las dudas que aparecen cuando ya tienes el taller montado y no sabes qué instalar primero. Respuestas cortas, con criterio.*

---

## 1 · «¿Cuál instalo primero si solo puedo una?»

Del centro del problema, no del catálogo. Pregúntate qué tarea concreta quieres resolver hoy:
- si quieres quitar una app del sistema → una del piso 4;
- si quieres congelar una app que gasta batería → una del piso 2;
- si solo quieres ver qué hay instalado → una del piso 1.

Una sola, la que resuelve tu tarea de hoy. Mañana, otra.

## 2 · «¿Las que son de pago valen la pena?»

A veces: el pago suele ser por funciones avanzadas o por desarrollo. Antes de pagar: prueba la gratis, mira sus permisos (parte 29), revisa quién la mantiene (parte 17). Pagar por una app abandonada no arregla que esté abandonada.

## 3 · «¿Puedo tener dos a la vez?»

Puedes, pero deberías usar una y entenderla antes de sumar la segunda. Dos congeladores a la vez pueden pelearse por el mismo estado.

## 4 · «¿Por qué una app pide el permiso y después no hace nada?»

Tres causas típicas: (a) no diste el permiso a esa app (Shizuku lo concede por app); (b) la puerta se cerró (reinicio sin root); (c) la app es de otro piso y no encuentra lo que busca. Revisa el estado de Shizuku primero («en ejecución»).

## 5 · «¿Se pierde el permiso al reiniciar?»

Sin root, sí: se cierra la puerta. Hay que volver a abrirla por ADB inalámbrico. Con root, arranca sola.

## 6 · «¿Es seguro usar apps del piso 4?»

Es posible, con respaldo y con la reinstalación a mano (`cmd package install-existing <paquete>`). Si no sabes hacer eso, quédate en el piso 2 hasta aprenderlo.

## 7 · «¿Cómo sé que una app de Shizuku es de fiar?»

- Su repo existe y está vivo hoy (parte 17).
- Su licencia es clara (parte 13).
- Pide solo lo que usa (parte 29).
- Tiene releases versionadas (no un APK suelto).
Ninguna de las cuatro garantiza que sea buena, pero las cuatro juntas descartan lo peor.

## 8 · «¿Y si la app que necesito no existe?»

Escribe la necesidad (no la solución): «quiero ver qué apps del sistema puedo congelar sin romper nada». Con eso, busca en la lista del vecino (parte 78) o pregunta en el Discord del proyecto. Y si sabes programar, ese es un issue para el proyecto: una función pedida con caso de uso.

## 9 · «¿Se puede usar sin PC?»

Sí, si el teléfono permite emparejar depuración inalámbrica consigo mismo (Android 11+). Si no, necesitas un PC una vez para arrancar.

## 10 · «¿Qué hago si dejo el teléfono lento?»

- Revisa qué congela/descongela en bucle (el espejo de procesos: parte 59).
- Desinstala lo que no uses.
- Reinicia (se limpian los permisos delegados que no necesitas).

---

La regla de la fila: **una app, una tarea, una semana de uso antes de la siguiente.**
