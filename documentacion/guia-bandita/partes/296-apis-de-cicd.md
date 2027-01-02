# La Bandita 296 · Las APIs de CI/CD para registrar apps (sin tocar la consola)

*La FAQ oficial confirma dos APIs. Esto es lo que cada una hace y por qué un proyecto con integración continua gana.*

---

## 1. Las dos APIs (según la FAQ, hoy)

| API | Qué hace |
|---|---|
| Android Developer ID Status API | consulta si un nombre de paquete es elegible y en qué estado de registro está |
| Android Developer Console API | registra nombres de paquete y gestiona claves |

Una consulta; la otra actúa.

## 2 · Por qué importa

- Un proyecto con CI puede registrar sus apps en cada release, sin entrar a mano.
- Se puede comprobar el estado antes de publicar (la Status API).
- Menos errores humanos: el paquete que se registra es el que se compiló.

## 3 · El flujo típico

```
build → firma → comprobar estado (Status API) → registrar (Console API) → publicar
```

Si el estado ya es «registrado», no se registra otra vez (idempotente).

## 4 · Lo que la API no resuelve

- La identidad (se verifica una vez en la cuenta).
- El coste de la cuenta completa.
- Las instalaciones de usuarios con flujo avanzado.

## 5 · Las trampas

- Shell scripting sin manejar el rate limit (no abusar).
- Guardar credenciales de la API en el repo (nunca).
- Registrar un paquete sin su clave correcta.
- Suponer que la API está disponible sin credenciales.

## 6 · En esta casa (medido)

La existencia de ambas APIs y su descripción salen de la FAQ oficial consultada el 2026-12-17. No se han probado aquí (requieren cuenta y credenciales).
