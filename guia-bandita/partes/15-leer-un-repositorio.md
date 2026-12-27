# La Bandita 15 · Cómo leer un repositorio en 10 minutos

*Llegas a un repo desconocido y quieres saber si sirve, si está vivo y qué hace. Este es el recorrido, en orden, sin perderte.*

---

## 1 · La idea, con Feynman

Un repositorio es una biblioteca con muchas salas. No se entra corriendo a todas: se mira primero el plano (README), el registro de visitas (commits), el libro de quejas (issues) y la puerta de seguridad (licencia). En diez minutos se sabe mucho.

---

## 2 · El recorrido, minuto a minuto

### Minuto 1–2 · El README
- ¿Qué es y para qué sirve, en una frase?
- ¿Cómo se instala y se usa?
- ¿Tiene capturas o demo?
- ¿Dice «en desarrollo» o «estable»?

Trampa: un README bonito puede describir otra versión. Se contrasta con el código después.

### Minuto 3 · La licencia
- Busca `LICENSE` en la raíz.
- Sin licencia = solo consulta.
- Anota el nombre y la versión (MIT, Apache-2.0, GPL-3.0…).

### Minuto 4–5 · La actividad
- Fecha del último commit (en la portada del repo).
- Últimas releases.
- ¿Hay ramas sin fusionar de hace meses?

Un repo con 2 años sin tocar no es inútil, pero ya no recibe arreglos.

### Minuto 6–7 · Los issues
- Cuántos abiertos y cuántos cerrados.
- ¿Los abiertos tienen respuesta del mantenedor?
- Busca tu problema antes de abrir nada: puede estar ya.

### Minuto 8 · Las pruebas y la CI
- ¿Hay carpeta `tests/` o `src/test/`?
- ¿Hay workflows en `.github/workflows/`?
- ¿La última ejecución está en verde o en rojo?

Un verde vacío también engaña: mira qué ejecuta de verdad.

### Minuto 9 · El tamaño y las dependencias
- ¿Cuántos archivos? ¿Es un proyecto o una carpeta con un script?
- ¿Qué depende de qué? (Un `package.json`, `build.gradle`, `requirements.txt` dice mucho.)

### Minuto 10 · El veredicto
Escribe tres líneas:
1. Qué hace: _______________
2. Estado: vivo / lento / abandonado (con la fecha del último commit).
3. Lo usaría para: _______________ / Lo evitaría por: _______________

---

## 3 · Las trampas clásicas

- **Las estrellas engañan**: popular ≠ mantenido.
- **El README miente a veces**: contrasta con el código.
- **Un fork no hereda la fama**: mira su propio historial.
- **Sin licencia no hay permiso**, aunque el código se vea.
- **Un issue cerrado no es un arreglo**: busca el commit.

---

## 4 · Ejercicio de hoy

Elige un repo de una app que uses y llena la ficha de los 10 minutos:

```
Repo:            ...
Qué hace:        ...
Último commit:   ...
Licencia:        ...
Issues abiertos: ...  ¿responden? ...
CI:              verde / rojo / no hay
Veredicto:       ...
```

Con esa ficha ya puedes decidir con datos, no con impresiones.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
