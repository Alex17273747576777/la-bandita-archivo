# La Bandita 301 · Tres decisiones del desarrollador antes de registrarse

*Si mantienes una app, esto te ahorra una tarde de dudas: las tres decisiones que hay que tomar, con sus consecuencias.*

---

## 1 · Decisión 1: ¿completa o limitada?

| | Completa | Limitada |
|---|---|---|
| Coste | 25 USD único | gratis |
| ID | sí | no |
| Dispositivos | ilimitados | 50 |
| Público | todos | pruebas y cerca

Se elige por el uso: si distribuyes a desconocidos, completa; si pruebas con amigos, limitada.

## 2 · Decisión 2: ¿desde dónde se registra?

- Play Console (si ya publicas en Play: un solo sitio para todo).
- Android Developer Console (si distribuyes fuera de Play).
- API (CI/CD, automatizado).

## 3 · Decisión 3: ¿cómo se documenta?

- En el README: qué camino tomaste y qué espera el usuario.
- En el release: el paquete registrado.
- En la clave de firma: respaldo seguro (sin ella no hay registro).

## 4 · El árbol

```
¿Distribuyes a desconocidos? ──sí──► completa (25 USD)
        │no                               │
        ▼                                  ▼
   limitada (50)                  registrar en Play/ADC
        │                                  │
        ▼                                  ▼
   pruebas y amigos              documentarlo en el README
```

## 5 · Las trampas

- Elegir completa sin querer gastar: se puede empezar limitada y migrar (sí se puede de limitada a completa).
- Perder la clave.
- No documentar: los usuarios no sabrán por qué su instalación pide pasos.

## 6 · En esta casa (medido)

La tabla sale de la FAQ oficial del 2026-12-17: los 25 USD, los 50 dispositivos, la migración de limitada a completa y la (no) inversa.
