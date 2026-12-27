# La Bandita 209 · Automatizar tu respaldo (un script de 20 líneas)

*Un respaldo manual se olvida. Uno automático, con verificación, es el que de verdad te salva.*

## 1 · El script
```bash
#!/bin/bash
set -euo pipefail
ORIGEN="$HOME/biblioteca"
DESTINO="$HOME/respaldos"
FECHA=$(date -u +%F)
mkdir -p "$DESTINO"
Z="$DESTINO/biblioteca-$FECHA.zip"
[ -f "$Z" ] && { echo "ya existe $Z"; exit 0; }
zip -q -r "$Z" "$ORIGEN"
unzip -t "$Z" > /dev/null || { echo "ZIP ROTO: no se conserva"; rm -f "$Z"; exit 1; }
sha256sum "$Z" >> "$DESTINO/sumas-$FECHA.txt"
# conserva los 7 últimos
ls -1t "$DESTINO"/biblioteca-*.zip | tail -n +8 | xargs -r rm -v
echo "OK $Z ($(du -h "$Z" | cut -f1))"
```

## 2 · Por qué está bien hecho
- `set -euo pipefail`: falla en voz alta.
- No sobrescribe: si ya existe, sale.
- **Verifica** con `unzip -t` antes de dar por bueno.
- Guarda la huella (sha256) con fecha.
- Rota: no llena el disco.

## 3 · Programarlo
- En Linux: `crontab -e` → `0 3 * * * /ruta/respaldo.sh`.
- En Android/este entorno: no hay cron; se ejecuta al inicio de sesión (o desde `retomar.sh`).
- En GitHub Actions: un workflow diario.

## 4 · Las trampas
- Confiar en que «el script corre solo» sin mirar el log.
- No probar la restauración nunca (parte 203).
- Rotar demasiado pronto (borrar el bueno antes de hacer el nuevo).
- Guardar solo en el mismo teléfono.

## 5 · En esta casa (medido)
- El backup del taller: zip 92 MB, 19.289 entradas, `unzip -t` OK, sha256 guardado.
- El clon git: segunda copia independiente.
- La regla: el respaldo se lee de vuelta.

## 6 · Ejercicio de hoy
Adapta el script a una carpeta tuya, ejecútalo y anota:
1. Tamaño: ______ 2. unzip -t: ______ 3. sha256: ______
