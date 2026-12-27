# La Bandita 91 · El futuro de la familia: qué observar en los próximos meses

*Un proyecto vivo cambia. Esta parte dice qué señales mirar para saber si la familia Shizuku sigue sana dentro de tres meses, sin depender de esta pieza.*

---

## 1 · La idea, con Feynman

Una foto envejece; una lista de lo que hay que mirar no. Esto es la lista: si vuelves en marzo y miras las cinco señales, sabrás lo que pasó sin repetir todo el trabajo.

---

## 2 · Las cinco señales (y dónde se miran)

1. **El original sigue quieto o se movió** → `RikkaApps/Shizuku`, último push. Si lleva dos años quieto, el fork es la vía.
2. **El fork publica releases** → `thedjchi/Shizuku`, releases. Un fork sin releases es solo código.
3. **Dhizuku sigue activo** → `iamr0s/Dhizuku`, push. Es la otra llave (Device Owner).
4. **OmniShizuku sigue vivo** → `krishna3163/OmniShizuku`, push y release. Y su licencia (hoy GPL-3.0).
5. **La lista curada no muere** → `best_shizuku_apps…`, push y que sus enlaces sigan vivos (su contenido se re-mide, parte 78).

Con las cinco tienes el pulso completo en dos minutos.

## 3 · Las señales de alarma

- Un repo desaparece o se archiva.
- Cambia de licencia a algo más restrictivo sin aviso.
- Meses sin push en todos a la vez.
- Releases sin changelog (¿qué cambió?).
- El APK cambia de firma entre versiones.

## 4 · Qué haría la casa si pasa

| Si pasa… | La casa… |
|---|---|
| el original se archiva | lo declara y sigue con el fork |
| una licencia se restringe | revisa qué versión usaba y con qué permiso |
| todo se para | migra a alternativas o mantiene lo que funciona |
| una app desaparece | la conserva en el archivo con su fecha |

## 5 · Un consejo para ti

No te ates a una app: ata tu método (respaldo, permiso mínimo, libreta del taller) a ti. Las apps cambian; el método se queda.

## 6 · En esta casa (medido el 15-dic)

- Original: quieto desde 2025-06-18.
- Fork: 2026-07-15.
- Dhizuku y OmniShizuku: hoy.
- La familia está viva hoy; la próxima medición dirá si sigue.

## 7 · Ejercicio de hoy

Anota tu próxima revisión (una fecha, no «algún día»): ____
Y las cinco señales con su valor de hoy para comparar después:
1. ____ 2. ____ 3. ____ 4. ____ 5. ____

---

## 8 · La medición completa en un bloque (cópiala)

```bash
for r in RikkaApps/Shizuku thedjchi/Shizuku iamr0s/Dhizuku krishna3163/OmniShizuku; do
  echo "$r: $(gh api repos/$r --jq '.stargazers_count') estrellas · $(gh api repos/$r --jq '.license.spdx_id') · push $(gh api repos/$r --jq '.pushed_at[:10]')"
done
```

Ese bloque es todo el pulso: cinco líneas (con la lista curada, cinco repos) y su fecha. Guárdalo con la fecha al lado (`$(date -u +%F)`) y en marzo compara: lo que cambió, cambió con nombre y número, no con sensación.

---

## 9 · Qué NO mirar (y por qué)

- Las **estrellas** solas: la popularidad no es salud; un repo famoso puede estar quieto.
- La **portada del README**: puede describir otra versión (pasó: un fork con el README heredado del original).
- Los **comentarios de la tienda**: los escribe cualquiera.
- El **número de forks**: hereda la fama del padre sin decir nada del hijo.

Mira push, licencia y release: los tres datos que no se maquillan fácil.

## 10 · Resumen en una línea

La familia está sana hoy (tres repos con push del 15-dic): el original descansa, un fork empuja, Dhizuku ofrece la otra llave y OmniShizuku reúne las tres. Mide tú mismo con el bloque de arriba y compara en marzo con la fecha al lado, porque lo que no se fecha no se puede auditar.
