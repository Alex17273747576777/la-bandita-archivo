#!/usr/bin/env python3
"""Verificación byte a byte: hash descargado vs hash publicado.

Tres fuentes de "hash publicado", de más fuerte a más débil:
  1. archivo de checksums del propio proyecto (independiente de GitHub)   → prueba real
  2. digest que la API de GitHub calcula al servir el asset              → prueba de transporte
  3. nada                                                               → no verificable
"""
import json, hashlib, subprocess, sys, os

TMP = "/var/tmp/descargas"
os.makedirs(TMP, exist_ok=True)

CASOS = [
    ("Suwayomi/Suwayomi-Server", "Suwayomi-Server-v2.4.2373-linux-assets.tar.gz", "checksums-file"),
    ("mihonapp/mihon", "mihon-arm64-v8a-v0.21.3.apk", "api-digest"),
    ("Predidit/Kazumi", "Kazumi_android_2.4.7.apk", "api-digest"),
    ("Kareadita/Kavita", "kavita-linux-x64.tar.gz", "api-digest"),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def api(rel):
    out = subprocess.run(["curl", "-sS", f"https://api.github.com/repos/{rel}/releases/latest"],
                         capture_output=True, text=True).stdout
    return json.loads(out)


def descarga(url, dest):
    subprocess.run(["curl", "-sSL", "-o", dest, url], check=True)
    return os.path.getsize(dest)


filas = []
for repo, asset, modo in CASOS:
    d = api(repo)
    rel = next(a for a in d["assets"] if a["name"] == asset)
    publicado_api = (rel.get("digest") or "").replace("sha256:", "") or None
    dest = os.path.join(TMP, asset)

    # fuente 1: archivo de checksums del proyecto
    publicado_proyecto = None
    if modo == "checksums-file":
        chk = next((a for a in d["assets"] if "hecksum" in a["name"]), None)
        if chk:
            p = os.path.join(TMP, chk["name"])
            descarga(chk["browser_download_url"], p)
            for linea in open(p, encoding="utf-8", errors="replace"):
                partes = linea.split()
                if len(partes) >= 2 and asset in partes[-1]:
                    publicado_proyecto = partes[0]

    tam = descarga(rel["browser_download_url"], dest)
    calculado = sha256(dest)
    filas.append({
        "repo": repo,
        "asset": asset,
        "bytes_descargados": tam,
        "bytes_declarados": rel["size"],
        "bytes_coinciden": tam == rel["size"],
        "sha256_calculado": calculado,
        "sha256_api": publicado_api,
        "sha256_proyecto": publicado_proyecto,
        "coincide_api": calculado == publicado_api if publicado_api else None,
        "coincide_proyecto": calculado == publicado_proyecto if publicado_proyecto else None,
        "fuente_mas_fuerte": "archivo del proyecto" if publicado_proyecto else "digest API",
    })
    os.remove(dest)  # no acumular: el hash ya está calculado
    print(json.dumps(filas[-1], ensure_ascii=False))

json.dump(filas, open("/home/user/entorno/emo/checksums-byte-a-byte-2026-11-28.json", "w"),
          ensure_ascii=False, indent=1)

ok = sum(1 for f in filas if f["coincide_api"] and f["bytes_coinciden"])
print(f"\nRESUMEN: {ok}/{len(filas)} con bytes y sha256 coincidentes contra el hash de la API; "
      f"{sum(1 for f in filas if f['coincide_proyecto'])}/{len(filas)} contra archivo propio del proyecto")
