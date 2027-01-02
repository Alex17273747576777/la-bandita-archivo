# La Bandita 278 · Identidad, registro y costos (lo que dice la FAQ oficial)

*Los números y requisitos, tal como están hoy en la documentación de Google, con lo que el borrador decía mal.*

---

## 1 · Las cuentas

| Tipo | Costo | Identificación | Dispositivos |
|---|---|---|---|
| Distribución completa | **25 USD** (pago único) | sí (nombre legal, dirección, correo, teléfono; organizaciones: D-U-N-S + dominio) | ilimitados |
| Distribución limitada | **gratis** | no exige ID oficial | **hasta 50** |

**Lo que cambió:** el borrador del 28-jul decía 20 dispositivos; la FAQ actualizada el 30-nov-2026 dice **50**. Se corrige con la fecha de la fuente.

## 2 · D-U-N-S (organizaciones)

- Identificador de nueve dígitos de Dun & Bradstreet.
- Gratis de pedir, pero puede tardar **hasta 28 días**: la FAQ lo dice y recomienda prepararlo con tiempo.

## 3 · Registro de paquetes

- Cada app se registra con su nombre de paquete y su clave de firma.
- Si usas Play App Signing, se registra automáticamente.
- Se pueden registrar varias claves por paquete (la consola lo permite).
- **Si pierdes la clave de firma, no puedes registrar el paquete**: la FAQ recomienda gestión segura de claves.

## 4 · Automatización (CI/CD)

La FAQ confirma dos APIs:
- **Android Developer ID Status API**: consulta si un paquete es elegible y su estado de registro.
- **Android Developer Console API**: registra paquetes y gestiona claves desde tus pipelines.

Es decir: un proyecto con CI puede registrar sus apps solo (lo que pedía el ecosistema open source).

## 5 · Abierto y anónimo

- Registro de apps open source: existe una guía oficial.
- Quien quiera seguir anónimo: cuenta limitada (50 dispositivos) o flujo avanzado del usuario.
- Los desarrolladores en países sancionados: no pueden verificar, y en esos países las comprobaciones no corren.

## 6 · Las trampas

- Creer que el registro por Play cubre todo (cubre las de Play; las externas se registran también).
- Perder la clave (no se recupera el paquete).
- No preparar el D-U-N-S con tiempo.

## 7 · En esta casa (medido)

Todo lo de esta parte sale de la FAQ oficial consultada el 2026-12-17; nada de memoria.
