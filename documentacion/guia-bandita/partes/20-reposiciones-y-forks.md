# La Bandita 20 · Reposiciones y forks: cuándo confiar en uno

*Un fork es una copia mejorada (o no) de una app por otros desarrolladores. Algunos son mejores que el original; otros son el original vestido de nuevo. Esto enseña a distinguirlos.*

---

## 1 · La idea, con Feynman

Un fork es como una sucursal de una panadería: el mismo pan o uno mejor, pero el que la atiende puede ser más cuidadoso… o puede haber abierto solo para poner su nombre.
Se confía en la sucursal cuando hornea fresco, no cuando solo cambió el letrero.

---

## 2 · Por qué existen los forks

- El original está abandonado y alguien lo continúa.
- El original rechazó una función y otro la quiere.
- El original cambió de rumbo y otro mantiene el viejo.
- Alguien quiere experimentar sin romper el original.
- Y a veces: alguien quiere hacerse famoso copiando.

---

## 3 · Las señales de un fork de fiar

| Señal | Buen fork | Fork sospechoso |
|---|---|---|
| README | dice de dónde sale y qué cambia | solo cambia el logo |
| Commits | propios, con pruebas | solo rebrand (nombres, colores) |
| Issues | responden | cero o ignorados |
| Releases | versionadas y firmadas | un APK suelto |
| Licencia | respeta la del original | la cambia sin permiso |
| Tests | pasan | no hay o no corren |

**Regla de la casa:** se copia estructura, no marca. Un fork que imita el icono y el nombre de otro producto no es un fork serio.

---

## 4 · El caso real de esta casa (medido)

- Un fork de un lector de manga tenía el **README heredado** del proyecto del que salía (16 menciones al original), aunque la app tenía funciones propias.
- Otro fork documentaba que su APK era **inestable en las versiones Estable/Beta por R8** (la herramienta que comprime), mientras la Alpha funcionaba.
- Un tercero (ShinKu) mantiene **su propia guía de contribución**, con una «zona congelada» de paquetes que no se pueden mover por compatibilidad con extensiones.

Lección: el README miente por viejo, pero el árbol y los issues dicen la verdad. Se audita el fork como cualquier app: no por su nombre.

---

## 5 · Cuándo quedarse en el original

- El original está vivo y el fork no aporta nada nuevo.
- El fork va meses atrás del original.
- El fork cambió el `applicationId` y no puedes migrar datos.
- El fork no respeta la licencia.

## Cuándo irse al fork

- El original está abandonado y el fork arregla lo que importa.
- El fork tiene la función que necesitas probada.
- El fork respeta tus datos (exporta en formato estándar).

---

## 6 · El orden seguro al mudarte a un fork

1. Respaldo en el original.
2. Comprueba si el fork importa ese formato.
3. Instala al lado (si el paquete es distinto).
4. Restaura y verifica.
5. Conserva el original unos días.

---

## 7 · Ejercicio de hoy

Busca un fork de una app que uses y responde: ¿qué cambia de verdad respecto al original? Lee sus commits, no su portada. Si no sabes responder en un minuto, todavía no lo has comprobado.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
