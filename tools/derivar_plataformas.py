#!/usr/bin/env python3
# derivar_plataformas.py — deriva los recortes por plataforma desde el texto maestro.
# Uso:  python3 tools/derivar_plataformas.py <maestro.md> [--solo PLAT]
# Regla de la casa (CORAZON l.810): si un canal rompe formato se ajusta ESTE generador,
# nunca el texto publicado. Defecto G18 que corrige: vallas y tablas que Facebook no
# renderiza (45/45 piezas viejas las llevaban).
import re, sys, datetime, pathlib

# La fecha es la de la CASA (Santo Domingo), no la del servidor: `date.today()` en un servidor en
# UTC vive en mañana desde las 8 de la noche, y así firmó el 30-nov una pieza escrita el 29. Es la
# misma errata que ya está documentada en `tools/atestar.py::_fecha_hoy`.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
try:
    from fecha_casa import hoy as _hoy_casa
    FECHA = _hoy_casa().isoformat()
except Exception:
    FECHA = datetime.date.today().isoformat()
FIRMA = "*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*"

ES = {"Facebook", "WhatsApp", "Instagram", "Telegram"}
EN = {"Reddit", "X", "Discord", "Telegram"}

def tablas_a_listas(txt):
    out = []
    for ln in txt.splitlines():
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            celdas = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in celdas if c):
                continue
            out.append("• " + " · ".join(c for c in celdas if c))
        else:
            out.append(ln)
    return "\n".join(out)

def sin_vallas(txt):
    return txt.replace("```", "")

def sin_bold(txt):
    return txt.replace("**", "").replace("__", "")

def recorta(texto, n):
    if len(texto) <= n:
        return texto
    corte = texto[:n].rsplit(" ", 1)[0]
    return corte.rstrip() + " …"

def seccion(txt, marcador, hasta=None):
    lineas = txt.splitlines()
    ini = next((i for i, l in enumerate(lineas) if marcador in l), None)
    if ini is None:
        return ""
    fin = len(lineas)
    for j in range(ini + 1, len(lineas)):
        if lineas[j].startswith("## ") or (hasta and hasta in lineas[j]):
            fin = j
            break
    return "\n".join(lineas[ini:fin]).strip()

def derivar_es(txt):
    titulo = next((l for l in txt.splitlines() if l.startswith("# ")), "").lstrip("# ").strip()
    d = {}
    d["Facebook"] = sin_bold(sin_vallas(tablas_a_listas(txt)))
    # WhatsApp se parte: el tope de casa es 4.000 por mensaje y la firma va en cada uno.
    d["WhatsApp"] = partir_whatsapp(txt, FIRMA)
    # El epígrafe de Instagram lleva la CABECERA de la pieza —titular, fecha larga y medición con
    # hora— antes de la tesis. Antes empezaba por la tesis, sin fecha ni meme: M13 y M02 salían en
    # rojo por dos cosas que el recorte había tirado, no porque el maestro no las tuviera.
    cabecera = [l for l in txt.splitlines()
                if l.startswith("*La Bandita · ") or "Lectura total" in l]
    cap = f"{titulo}\n\n" + "\n\n".join(cabecera) + "\n\n" + seccion(txt, "⚡")
    cap = sin_bold(tablas_a_listas(cap))
    cap = recorta(cap, 2000)
    meme = MEME.search(txt)
    if meme:
        # El epígrafe se recorta a 2.000 caracteres y el meme del maestro va casi al final: sin esta
        # línea se queda fuera del recorte y M02 sale «ausente» en Instagram. El meme viaja con el
        # texto a todas las plataformas, así que se pone delante de las etiquetas.
        cap = cap.rstrip() + f"\n\n*{meme.group(1)} — {meme.group(2)}*"
    d["Instagram"] = (cap + "\n\n#LaBandita #CodigoAbierto #esdominicano #OpenSource\n\n"
        "IMAGEN SUGERIDA (no va en el epígrafe): tarjeta 1080x1350 con el título, la cifra de\n"
        "estrellas totales y el conteo con-huella/sin-huella sobre fondo oscuro; epígrafe arriba."
        "\n\n" + FIRMA)
    d["Telegram"] = txt + "\n\n✂️ Telegram corta solo en 4.096 caracteres por mensaje: publicar en 2-3 envíos si excede."
    return d

def derivar_en(txt):
    titulo = next((l for l in txt.splitlines() if l.startswith("# ")), "").lstrip("# ").strip()
    d = {}
    d["Reddit"] = txt
    tweets = []
    med = next((l for l in txt.splitlines() if l.startswith("⏱️")), "")
    tweets.append(recorta(f"{titulo} {med}".strip(), 275))
    for l in seccion(txt, "🗺️").splitlines():
        if l.startswith("- "):
            tweets.append(recorta(l[2:].strip(), 275))
    tesis = seccion(txt, "⚡").splitlines()
    if tesis:
        tweets.append(recorta("Thesis: " + tesis[0].lstrip("*").strip(), 275))
    for l in seccion(txt, "🔗").splitlines():
        if l.startswith("- ") and len(tweets) < 14:
            tweets.append(recorta(l[2:].strip(), 275))
    tweets.append(recorta(FIRMA, 275))
    n = len(tweets)
    d["X"] = "\n\n".join(f"{i+1}/{n} {t}" for i, t in enumerate(tweets))
    msgs, cur = [], ""
    for par in txt.split("\n\n"):
        if len(cur) + len(par) + 2 > 1990:
            msgs.append(cur.strip()); cur = par
        else:
            cur = cur + "\n\n" + par
    if cur.strip():
        msgs.append(cur.strip())
    d["Discord"] = "\n\n― mensaje {k}/{m} ―\n".replace("{m}", str(len(msgs))).join(
        ["― mensaje 1/{} ―".format(len(msgs))] + msgs[1:]) if msgs else ""
    d["Discord"] = "\n\n".join(f"― mensaje {i+1}/{len(msgs)} ―\n{m}" for i, m in enumerate(msgs))
    d["Telegram"] = txt + "\n\n✂️ Telegram splits at 4,096 characters per message: post in 2-3 sends if longer."
    # WhatsApp: tope de casa 4.000 caracteres por mensaje, y la firma viaja en CADA uno porque el
    # corte de WhatsApp se come el final. Antes esta función devolvía el texto entero (8.604 car.
    # para la pieza 02) y ningún canal lo partía: G22 no medía WhatsApp.
    d["WhatsApp"] = partir_whatsapp(txt, FIRMA)
    return d


TOPE_WHATSAPP = 3960


def a_whatsapp(txt: str) -> str:
    """Markdown → lo que WhatsApp sí dibuja: *negrita*, sin `#` de encabezado y sin vallas.

    Medido en la pieza 02: el derivado salía con `# Título` y `**negrita**` literales, que WhatsApp
    muestra tal cual. No es un detalle de estilo: el canal no renderiza markdown y la pieza llegaba
    con almohadillas a la vista.
    """
    txt = sin_vallas(txt)
    txt = re.sub(r"^#{1,6}\s*", "", txt, flags=re.M)          # encabezados: fuera la almohadilla
    txt = re.sub(r"\*\*(.+?)\*\*", r"*\1*", txt, flags=re.S)   # **negrita** → *negrita*
    txt = re.sub(r"^\s*[-*]\s+", "• ", txt, flags=re.M)        # viñetas
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    return txt.strip()


def partir_whatsapp(txt: str, firma: str) -> str:
    """Parte el maestro en mensajes de ≤ 3.960 caracteres, con la numeración y la firma en cada uno."""
    txt = a_whatsapp(txt)
    lineas = txt.splitlines()
    # El encabezado va a ser la primera línea del mensaje 1: se quita del cuerpo para no repetirlo.
    if lineas and len(lineas[0]) < 200 and not lineas[0].endswith("."):
        txt = "\n".join(lineas[1:]).strip()
    bloques = [b.strip() for b in txt.split("\n\n") if b.strip()]
    if firma in bloques:
        bloques.remove(firma)
    mensajes, actual = [], ""
    tope_util = TOPE_WHATSAPP - len(firma) - 40      # la firma y la numeración van en cada mensaje
    for b in bloques:
        piezas = [b] if len(b) <= tope_util else [b[i:i + 1500] for i in range(0, len(b), 1500)]
        for intento in piezas:
            if len(actual) + len(intento) + 2 > tope_util:
                mensajes.append(actual.strip())
                actual = intento
            else:
                actual = (actual + "\n\n" + intento).strip()
    if actual.strip():
        mensajes.append(actual.strip())
    total = len(mensajes)
    return ("\n\n⸻\n\n".join(
        f"*{i}/{total}*\n\n{m}\n\n{firma}" for i, m in enumerate(mensajes, 1)))

MEME = re.compile(r"^\*([^*\n]{25,})\s+—\s+([^*\n]{15,})\*$", re.M)


def con_meme(destino: str, maestro: str) -> str:
    """Pega el meme del maestro al derivado que no lo lleve.

    El meme es la firma de humor de la pieza y viaja a todas las plataformas, igual que la firma
    textual. Se saca del maestro para no escribirlo dos veces; si el maestro no lo tiene, no se
    inventa: el derivado sale sin meme y la compuerta lo dirá.
    """
    if MEME.search(destino):
        return destino
    m = MEME.search(maestro)
    if not m:
        return destino
    if FIRMA not in destino:
        return destino
    # En un texto largo —el de Facebook, el de Telegram— la primera firma aparece en el mensaje 1 y
    # pegarla ahí deja el meme a mitad de la pieza. Se pega al final, que es donde el maestro lo
    # tiene: antes de la última firma, que es la del cierre.
    i = destino.rfind(FIRMA)
    return destino[:i] + f"*{m.group(1)} — {m.group(2)}*\n\n" + destino[i:]


def main():
    ruta = pathlib.Path(sys.argv[1])
    txt = ruta.read_text(encoding="utf-8")
    solo = sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--solo" else None
    nombre = ruta.name
    if "-es-dominicano-" in nombre:
        plats, der = ES, derivar_es(txt)
        tag = "es-dominicano"
    elif "-en-ingles-" in nombre:
        plats, der = EN, derivar_en(txt)
        tag = "en-ingles"
    else:
        sys.exit("el fichero no parece maestro: falta -es-dominicano- o -en-ingles- en el nombre")
    base = nombre.replace("-MAESTRO-", "-").replace("-MASTER-", "-")
    cuerpo = len(txt)
    ok = "OK" if 6000 <= cuerpo <= 45000 else "FUERA DE BANDA"
    print(f"maestro: {nombre} · cuerpo {cuerpo} car. · banda 6.000-45.000: {ok}")
    for p in sorted(plats):
        if solo and p != solo:
            continue
        out = ruta.with_name(base.replace(f"-{tag}-", f"-{tag}-{p}-", 1))
        contenido = con_meme(der[p], txt) + (f"\n\n*Derivado de {nombre} por tools/derivar_plataformas.py el {FECHA} "
                              f"· longitud {len(der[p])} car. · maestro en banda: {ok} ({cuerpo} car.)*\n")
        out.write_text(contenido, encoding="utf-8")
        print(f"  -> {out.name}  ({len(contenido)} car.)")

if __name__ == "__main__":
    main()
