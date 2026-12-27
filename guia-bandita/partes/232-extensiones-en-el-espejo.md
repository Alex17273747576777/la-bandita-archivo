# La Bandita 232 · Las extensiones en el espejo: medir su ecosistema

*Un ecosistema de extensiones se puede medir: cuántos repos, cuántas vivas, cuántas caídas. Esto es cómo se hace con las herramientas de la casa.*

---

## 1 · Qué se mide

- Repositorios de extensiones (índices) que responden.
- Extensiones por tipo (manga, anime, novela).
- Actividad: último push del repo.
- Licencia del repo.

## 2 · El comando

```bash
for u in <índice1> <índice2>; do
  echo "$(curl -s -o /dev/null -w '%{http_code}' -L "$u") $u"
done
```

Para el conteo de extensiones de un `.min.json`:
```bash
curl -s "$URL" | jq 'length'
```

(El `.pb` necesita su herramienta: es binario.)

## 3 · El registro

```
fecha · índice · código · nº extensiones · nota
2026-12-16 · manga (Nox) · 200 · ? · binario
2026-12-16 · anime (Nox) · 200 · ? · min.json
```

El «?» es un hueco declarado: no se inventa.

## 4 · En esta casa (medido)

- Los tres índices de Nox respondieron 200 hoy.
- El registro del espejo guarda los repos con su fecha de lectura.
- Un repo que falla queda `parcial`, no se borra.

## 5 · Las trampas

- Medir una vez y citar siempre.
- Suponer que el número de extensiones es estable.
- Confundir repositorios con extensiones.

## 6 · Ejercicio de hoy

Mide un índice hoy:
1. URL: ______ 2. Código: ______ 3. Extensiones: ______ 4. Fecha: ______
