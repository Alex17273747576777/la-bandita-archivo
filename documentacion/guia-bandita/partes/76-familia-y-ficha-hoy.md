# La Bandita 76 · La familia y la ficha de hoy, medidas el 15-dic-2026

*Cada número de esta tabla se consultó hoy en la API oficial. El que cambió desde la pieza anterior lleva su nota.*

---

## 1 · La familia, hoy

| Repo | Estrellas hoy | Licencia (del árbol) | Último push | Nota |
|---|---:|---|---|---|
| `RikkaApps/Shizuku` (original) | 36.801 | Apache-2.0 | 2025-06-18 | https://github.com/RikkaApps/Shizuku · el original, callado desde hace un año |
| `thedjchi/Shizuku` (fork) | 7.430 | Apache-2.0 | 2026-07-15 | https://github.com/thedjchi/Shizuku · vivo; la pieza vieja lo citaba como «el original» |
| `iamr0s/Dhizuku` | 5.026 | GPL-3.0 | 2026-12-15 | https://github.com/iamr0s/Dhizuku · el apoderado; vivo hoy |
| `krishna3163/OmniShizuku` | **143** | **GPL-3.0** | 2026-12-15 | https://github.com/krishna3163/OmniShizuku · **★10 → 143 y Apache-2.0 → GPL-3.0** respecto a la pieza vieja |
| `krishna3163/best_shizuku_apps_for_android_no_root` | 202 | **MIT** | 2026-12-15 | **https://github.com/krishna3163/best_shizuku_apps_for_android_no_root · la pieza vieja decía «sin archivo; README CC BY-SA»** |

**Los dos cambios se declaran, no se esconden:** las licencias de OmniShizuku y de la lista curada no coinciden con lo medido el 31-oct. O el proyecto las cambió, o la medición vieja leía otra cosa (la propia pieza contaba que su medidor se corrigió por leer un «MIT» de una tabla). Hoy manda la lectura del árbol de hoy.

## 2 · La ficha de OmniShizuku, medida hoy

- `krishna3163/OmniShizuku` https://github.com/krishna3163/OmniShizuku · ★150 · GPL-3.0 · creado 2026-10-24 · rama `main`
- Último push: **2026-12-15** (hoy)
- Lenguaje: Kotlin · 13 temas declarados: adb, android, android-app, android-tv, device-owner, dhizuku, kotlin, shizuku, shizuku-adb, shizuku-android, shizuku-start, wear-os, wireless-adb
- Release `latest` publicada el 2026-12-10 con varios APK: `01-omnishizuku-latest-universal-release.apk`, `…arm64-v8a…`, `…armeabi-v…` (entre otros)
- Descripción: «An open-source Android utility for Shizuku, ADB, and Dhizuku workflows…»

Lo que **no** se ha auditado: su código. No se sabe qué hace exactamente con cada permiso que pide. Se dice antes de instalarlo, no después.

## 3 · Lo que cambió desde la pieza vieja (declaración de cambios)

| Dato | Pieza vieja (31-oct) | Hoy (15-dic) |
|---|---|---|
| OmniShizuku (estrellas) | 10 | **143** |
| OmniShizuku licencia | Apache-2.0 | **GPL-3.0** |
| Shizuku «original» citado | `thedjchi` 6.642 | el original real es `RikkaApps` 36.801; `thedjchi` es el fork 7.430 (URLs en la tabla de arriba) |
| Dhizuku (estrellas) | 4.066 | 5.026 |
| Lista curada (estrellas) | 158 | 202 |
| Lista curada licencia | «sin archivo; README CC BY-SA» | **MIT** |

Re-medir no es desconfiar de lo anterior: es la única forma de que lo publicado siga siendo cierto.

## 4 · Cómo lo compruebas tú

```bash
gh api repos/krishna3163/OmniShizuku --jq '.stargazers_count, .license.spdx_id, .pushed_at'
gh api repos/RikkaApps/Shizuku --jq '.stargazers_count, .pushed_at'
```

Si tus números no coinciden con los de la tabla, la tabla está vieja y se corrige: es la regla.


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*