# La Bandita 87 · El pulso: cómo se mide la familia Shizuku

*La casa mide antes de recomendar. Esta parte enseña el pulso exacto que se le tomó a la familia el 15-dic-2026, para que cualquiera lo repita con sus propios números.*

---

## 1 · La idea, con Feynman

Medir un proyecto es como pesarse: el número solo sirve si dices la báscula, la hora y si llevas abrigo.
Aquí: la herramienta (API de GitHub), la hora (15-dic) y el qué (estrellas, licencia, último push).

---

## 2 · Los seis datos que se toman

1. **Estrellas** (`stargazers_count`): popularidad, no calidad.
2. **Licencia** (`license.spdx_id`): el permiso.
3. **Último push** (`pushed_at`): la señal de vida.
4. **Temas** (`topics`): qué declara ser.
5. **Última release** (`releases/latest`): qué publica.
6. **Creado** (`created_at`): su edad.

Con los seis se puede escribir una ficha completa (parte 76 la aplica).

## 3 · El comando exacto

```bash
gh api repos/krishna3163/OmniShizuku \
  --jq '.stargazers_count, .license.spdx_id, .pushed_at, .created_at, (.topics|join(","))'
gh api repos/krishna3163/OmniShizuku/releases/latest --jq '.tag_name, .published_at'
```

Repítelo para cada repo de la familia y tendrás la tabla de hoy.

## 4 · Cómo se lee el pulso

- Si el push es de esta semana → vivo.
- Si es de hace meses → lento (no muerto).
- Si es de hace años → abandonado, salvo proyecto terminado.
- Si la licencia no aparece → no hay permiso claro.
- Si la release es vieja pero el push es nuevo → publica poco.
- Si el push es nuevo y no hay release → cambios sin publicar.

## 5 · Las trampas del pulso

- Medir una vez y citar para siempre: las estrellas y el push caducan en semanas.
- Comparar números de días distintos sin decirlo.
- Confundir fork con original (el fork hereda estrellas de su cuenta, no de su padre).
- Creer que `pushed_at` dice que hay release: son campos distintos.

## 6 · El pulso de hoy (15-dic-2026)

| Repo | ★ | Licencia | Push |
|---|---:|---|---|
| [RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku) | 36.801 | Apache-2.0 | 2025-06-18 |
| [thedjchi/Shizuku](https://github.com/thedjchi/Shizuku) | 7.430 | Apache-2.0 | 2026-07-15 |
| [iamr0s/Dhizuku](https://github.com/iamr0s/Dhizuku) | 5.026 | GPL-3.0 | 2026-12-15 |
| [krishna3163/OmniShizuku](https://github.com/krishna3163/OmniShizuku) | 143 | GPL-3.0 | 2026-12-15 |
| [krishna3163/best_shizuku_apps_for_android_no_root](https://github.com/krishna3163/best_shizuku_apps_for_android_no_root) | 202 | MIT | 2026-12-15 |

Veredicto del pulso: la familia está viva (tres con push de hoy), con el original quieto y dos proyectos que cambiaron de licencia respecto a lo medido en octubre.

## 7 · Ejercicio de hoy

Corre el comando de la sección 3 para un repo que te guste y anota:
1. Repo: ______
2. ★: ______ 3. Licencia: ______ 4. Push: ______
¿Coincide con lo que tu memoria decía? Casi nunca coincide del todo.


*(Cifras de estrellas y push actualizadas a la medición del 2026-12-16T00:22Z; las de días anteriores quedan en el historial.)*