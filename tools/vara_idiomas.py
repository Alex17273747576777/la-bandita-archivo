#!/usr/bin/env python3
# vara_idiomas.py — compuertas de las banditas por idioma (es-dominicano / en-ingles).
# G20 banda del maestro · G21 derivados completos · G22 formato por canal · G23 misión.
# Uso: python3 tools/vara_idiomas.py [ruta-a-01-PUBLICACIONES]
# Sale 1 si hay algún rojo. No toca ficheros: sólo mide.
import pathlib
import re
import sys

RUTA_DEFECTO = pathlib.Path("Arena-Reimagined/01-PUBLICACIONES")
TIENE_ARG = len(sys.argv) > 1
RAIZ = pathlib.Path(sys.argv[1]) if TIENE_ARG else RUTA_DEFECTO
CANALES = {
    "es-dominicano": ("Facebook", "WhatsApp", "Instagram", "Telegram"),
    "en-ingles": ("Reddit", "X", "Discord", "Telegram"),
}
MOLDES_CANONICOS = (
    pathlib.Path("ENTORNO-DE-TRABAJO/moldes/maestra-01-ejemplo-es-dominicano.md"),
    pathlib.Path("ENTORNO-DE-TRABAJO/moldes/master-01-ejemplo-en-ingles.md"),
)
SPDX = re.compile(r"\b(MIT|Apache-2\.0|GPL-[23]\.0|AGPL-3\.0|MPL-2\.0|BSD-[23]-Clause|NOASSERTION)\b")


def g20(texto):
    n = len(texto)
    return (6000 <= n <= 45000, f"cuerpo {n} car.")


def g21(carpeta, base, plats):
    faltan = []
    for p in plats:
        hits = list(carpeta.glob(f"{base}-{p}-*.md"))
        if not hits or hits[0].stat().st_size == 0:
            faltan.append(p)
    return (not faltan, f"derivados {len(plats)-len(faltan)}/{len(plats)}" + (f" faltan {faltan}" if faltan else ""))


def g22(carpeta, base, canal):
    probs = []
    for p in CANALES[canal]:
        hit = list(carpeta.glob(f"{base}-{p}-*.md"))
        if not hit:
            continue
        t = hit[0].read_text(encoding="utf-8")
        if canal == "es-dominicano" and p == "Facebook":
            if re.search(r"^\.?\|.*\|$", t, re.M):
                probs.append("Facebook con tabla")
            if "```" in t:
                probs.append("Facebook con vallas")
        if canal == "es-dominicano" and p == "Instagram":
            cap = t.split("#LaBandita")[0]
            if len(cap) > 2200:
                probs.append(f"Instagram epígrafe {len(cap)}>2200")
        if canal == "en-ingles" and p == "X":
            largos = [l for l in t.splitlines() if re.match(r"\d+/\d+", l) and len(l) > 280]
            if largos:
                probs.append(f"X con {len(largos)} tweets >280")
        if canal == "es-dominicano" and p == "WhatsApp":
            # Tope de casa 4.000 por mensaje (docs/envios/COMO-SE-MANDA.md). Se mide por mensaje,
            # no por archivo: un archivo de 8.600 con dos mensajes de 4.300 sigue estando mal.
            trozos = [t for t in t.split("\n\n⸻\n\n") if t.strip()]
            if len(trozos) == 1 and len(t) > 4000:
                probs.append(f"WhatsApp sin partir ({len(t)} car. en un mensaje)")
            for t in trozos:
                if len(t) > 4000:
                    probs.append(f"WhatsApp mensaje de {len(t)}>4000")
                if "💓" not in t:
                    probs.append("WhatsApp mensaje sin la firma 💓")
        if canal == "en-ingles" and p == "Discord":
            chunks = re.split(r"― mensaje \d+/\d+ ―", t)[1:]
            if chunks and max(len(c) for c in chunks) > 2000:
                probs.append("Discord con mensaje >2000")
    return (not probs, "formatos limpios" if not probs else "; ".join(probs))


def g23(texto):
    stars = texto.count("★") + texto.lower().count("estrellas") + texto.lower().count("stars")
    urls = texto.count("github.com")
    repos = len(re.findall(r"\brepositorios?\b|\brepos?\b|\brepositories\b", texto, re.I))
    lic = len(SPDX.findall(texto))
    ok = stars >= 3 or urls >= 1 or repos >= 3 or lic >= 2
    return (ok, f"★/{stars} urls/{urls} repos/{repos} lic/{lic}")


def verificar_retiro_vigente(base_repo: pathlib.Path | None = None) -> int:
    raiz_repo = base_repo or pathlib.Path(".")
    faltantes = [str(m) for m in MOLDES_CANONICOS if not (raiz_repo / m).is_file()]
    if faltantes:
        for f in faltantes:
            print(f"ROJO molde ausente: {f}")
        print(f"vara_idiomas: {len(faltantes)} ROJOS")
        return 1
    for m in MOLDES_CANONICOS:
        texto = (raiz_repo / m).read_text(encoding="utf-8")
        ok20, det20 = g20(texto)
        ok23, det23 = g23(texto)
        print(f"  molde {m.name}: G20 {'OK' if ok20 else 'ROJO'} ({det20}) · G23 {'OK' if ok23 else 'ROJO'} ({det23})")
        if not (ok20 and ok23):
            print("vara_idiomas: 1 ROJOS")
            return 1
    print("SIN PUBLICACIONES (retiro vigente 2026-11-15) · moldes canónicos OK")
    print("vara_idiomas: NINGUN ROJO")
    return 0


def main():
    if not TIENE_ARG and not RAIZ.exists():
        sys.exit(verificar_retiro_vigente())
    if TIENE_ARG and not RAIZ.is_dir():
        # Una ruta que se pide a mano y no existe no es «un canal sin piezas»: es una ruta mal
        # puesta. Decir «NINGUN ROJO» ahí es aprobar una medición que no se hizo. Lo encontró la
        # prueba que ya existía para este caso: la primera versión de la exención la tapaba.
        print(f"ROJO ruta inexistente: {RAIZ}")
        print("vara_idiomas: 1 ROJOS")
        sys.exit(1)

    rojos = 0
    for canal, plats in CANALES.items():
        carpeta = RAIZ / canal
        if not carpeta.is_dir():
            # Un canal declarado y vacío no es un rojo: es un canal sin piezas. Marcarlo rojo
            # obligaba a crear una carpeta vacía para contentar a la herramienta, que es la
            # definición de compuerta mal puesta. El estado de cada canal lo manda `docs/bandas.json`
            # (`_vivo`) y lo vigila G19; aquí solo se dice lo que hay.
            print(f"{canal}: sin carpeta (canal sin piezas)")
            continue
        for m in sorted(carpeta.glob("*MAESTRO-*.md")) + sorted(carpeta.glob("*MASTER-*.md")):
            texto = m.read_text(encoding="utf-8")
            base = m.name.split("-MAESTRO-")[0].split("-MASTER-")[0]
            filas = [
                ("G20", g20(texto)),
                ("G21", g21(carpeta, base, plats)),
                ("G22", g22(carpeta, base, canal)),
                ("G23", g23(texto)),
            ]
            for g, (ok, det) in filas:
                if not ok:
                    rojos += 1
                print(f"  {canal} {m.name[:2]}… {g} {'OK  ' if ok else 'ROJO'} · {det}")
    print(f"vara_idiomas: {'NINGUN ROJO' if rojos == 0 else str(rojos) + ' ROJOS'}")
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
