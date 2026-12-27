# Copia completa del archivo La Bandita en guia-bandita

1. Descarga los `parte-*.b64` y este LEEME.
2. Reconstruye: `cat parte-*.b64 | base64 -d > archivo.zip`
3. Verifica: `sha256sum archivo.zip` (contra sha256.txt) y `unzip -t archivo.zip`
4. El zip: 92 MB, 19.289 entradas (2026-12-15).

Cada parte es un trozo de 10 MB del zip original, en base64 (texto).
