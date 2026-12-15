# La Bandita 156 · El estado vivo: no preguntar lo que se puede leer

*Decimoséptima herramienta. Un comando que responde «¿cómo está la cuenta hoy?»: repos, cabezas, issues, con fecha.*

---

## 1 · Qué responde

- Los 13 repos de la cuenta, con su cabeza de rama y la fecha del último commit.
- Los issues abiertos (y cuántos propios).
- Qué coincide con lo guardado y qué no.

## 2 · Cómo (hoy)

```bash
gh api 'users/OWNER/repos?per_page=100&sort=pushed'
gh api repos/OWNER/REPO/commits/main --jq '.sha + " " + .commit.author.date'
```

13 llamadas + 1 lista: segundos, cuota pequeña.

## 3 · Por qué vale

- Deja de preguntar «¿esto sigue así?»: se lee.
- Detecta lo que cambió desde la última vez (el espejo).
- La fecha viaja con cada dato.

## 4 · Las trampas

- Guardar el JSON sin fecha.
- Confiar en el recuerdo en vez del comando.
- Pedir más datos de los que la cuota permite (paginar sin filtro).

## 5 · En esta casa (medido)

`_trabajo/estado-vivo-2026-12-13.json`: 13 repos con cabeza y fecha, guardados hoy. Y su lección: la memoria de un repo decía «sin issues» cuando la API mostraba 6: se cree a la API con fecha.

## 6 · Ejercicio de hoy

```bash
for r in OWNER/REPO1 OWNER/REPO2; do
  echo "$r $(gh api repos/$r --jq '.pushed_at[:10]')"
done
```
1. Salida: ______ 2. ¿Coincide con tu recuerdo? ______
