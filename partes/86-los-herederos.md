# La Bandita 86 · Los herederos: la familia Shizuku explicada

*Hay muchas apps alrededor de Shizuku. Esta parte ordena quién es quién, con lo medido hoy (15-dic-2026).*

---

## 1 · La familia, en un mapa

```
                    RikkaApps/Shizuku (36.801 estrellas, Apache-2.0, quieto 2025-06-18)
                              │  el original: presta adb shell
              ┌───────────────┼───────────────────┐
     thedjchi/Shizuku     iamr0s/Dhizuku      krishna3163/OmniShizuku
     (7.430 estrellas,    (5.026 estrellas,    (150 estrellas,
      fork vivo)           GPL-3.0)              GPL-3.0)
     el mismo Shizuku     otra llave:          la caja de herramientas
     con cambios          Device Owner        (Shizuku + ADB + Dhizuku)
```

## 2 · Qué es cada uno

- **RikkaApps/Shizuku**: el original. Presta `adb shell`. Su último push fue 2025-06-18: está quieto (no muerto: quieto).
- **thedjchi/Shizuku**: un fork del mismo proyecto que sigue publicando (push 2026-07-15). Un fork no hereda la fama del original: se mide por su propio árbol.
- **iamr0s/Dhizuku**: no es Shizuku. Presta permisos de **Device Owner**, otra figura del sistema para gestionar el dispositivo. Es compatible en espíritu (pueden convivir), no equivalente.
- **krishna3163/OmniShizuku**: una utilidad que reúne flujos de Shizuku, ADB y Dhizuku en un solo sitio; declara soporte para teléfono, Android TV y Wear OS. Su licencia hoy es GPL-3.0 (la pieza vieja midió Apache-2.0: se declara el cambio).

## 3 · Fork, heredero, original: la regla

Un heredero es un fork que **mantiene vivo** el propósito del original. Para saber si lo es, se miran:
1. Su licencia (¿respeta la del original?).
2. Su actividad (¿push reciente?).
3. Sus cambios (¿aporta o solo rebrandea?).
4. Su relación declarada (¿dice de dónde sale?).

Sin las cuatro, es una copia; con las cuatro, un heredero.

## 4 · Las trampas

- Creer que el fork es el original (el original sigue ahí, quizá quieto).
- Instalar dos que compiten por lo mismo.
- Confundir Dhizuku con Shizuku (otra llave).
- Fiarse del nombre: «Shizuku» en el nombre no da permisos.

## 5 · En esta casa (medido el 15-dic)

| Repo | ★ | Licencia | Push |
|---|---:|---|---|
| [RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku) | 36.801 | Apache-2.0 | 2025-06-18 |
| [thedjchi/Shizuku](https://github.com/thedjchi/Shizuku) | 7.430 | Apache-2.0 | 2026-07-15 |
| [iamr0s/Dhizuku](https://github.com/iamr0s/Dhizuku) | 5.026 | GPL-3.0 | 2026-12-15 |
| [krishna3163/OmniShizuku](https://github.com/krishna3163/OmniShizuku) | 143 | GPL-3.0 | 2026-12-15 |

Cada uno con su URL en la parte 76.

## 6 · ¿Cuál elijo?

- Si quieres el puente clásico: el original o su fork vivo, según quien tenga releases recientes.
- Si necesitas Device Owner (gestionar el teléfono de otro): Dhizuku.
- Si quieres una caja que reúna todo: OmniShizuku (y recuerda: no se ha auditado su código).

## 7 · Ejercicio de hoy

Mira la tabla y responde:
1. ¿Cuál tiene más estrellas? ______
2. ¿Cuál se movió hoy? ______
3. ¿Cuál elegirías para congelar apps? ______
4. ¿Cuál para Device Owner? ______
(La 1 no decide: la 2 y las necesidades sí.)


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*