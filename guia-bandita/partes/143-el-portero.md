# La Bandita 143 · El portero: prevenir, no solo registrar

*Sexta herramienta. Un registro dice lo que pasó; un portero impide que pase lo que no debe. Es la diferencia entre un diario y una puerta.*

---

## 1 · La idea, con Feynman

El portero de un edificio no apunta quién entra: decide quién entra. Un portero del taller comprueba que el entorno está apto **antes** de trabajar y se niega si no lo está.

## 2 · Qué comprueba el portero del taller (12 comprobaciones)

- Java 21 o superior (no «hay java», sino la versión).
- Gradle en el PATH.
- La plataforma android-37 con `ApiLevel=37.1` y `android.jar` válido (se abre como ZIP).
- `kotlinc`, `d8`, `aapt2`, `adb` responden (con el argumento que cada uno acepta).
- Disco ≥ 1 GB.
- Sin residuos (`*.tgz`, `*.zip` sueltos) ni candados huérfanos.
- Credenciales con permisos 600/700.
- Ninguna publicación con fallos del molde (salvo el mínimo pendiente).

## 3 · Su primera pasada cazó un falso positivo propio

`aapt2 --version` no existe (es `aapt2 version`): el portero marcaba FALLA por preguntar mal. Se corrigió el portero, no la herramienta. Lección: un chequeo también puede estar mal.

## 4 · Por qué previene y no solo registra

- Un registro te dice después «faltaba Java».
- El portero te dice antes «no empieces, falta Java» (y ahorra la hora perdida).

## 5 · Las trampas

- Un portero que nunca se ejecuta (igual que un acta que nadie lee).
- Un portero que todo lo perdona (no es portero).
- Ejecutarlo y desobedecerlo.

## 6 · En esta casa (medido)

`python3 portero-taller.py` → **VEREDICTO: LISTO · 0 errores · 0 avisos** (12 comprobaciones).

## 7 · Ejercicio de hoy

Escribe tu portero personal de arranque (3 comprobaciones antes de empezar algo importante):
1. ______
2. ______
3. ______
Y promete: si alguna falla, no empiezo.
