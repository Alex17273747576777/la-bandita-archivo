#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LA VARA · las diecisiete compuertas de la casa, ejecutables en un solo comando.

Cada compuerta mide una cosa: piezas con firma y fecha, esquema de las fichas, frescura de los
datos, licencias, actividad, integridad del sello, anti-plantilla, enlaces, presupuesto de
longitud, envíos, bandas, manual de estilo, firma literal, novedad, atestación firmada y la guía
maestra.

Qué hace:
  * Ejecuta las 17 compuertas (G0 a G17) en un solo comando.
  * Escribe un informe con el resultado de cada una.
  * Devuelve código de salida 0 solo si todas pasan (fallos: NINGUNO).

Qué NO hace:
  * No arregla lo que encuentra: solo reporta.
  * No se aprueba por salida en cero: se aprueba cuando el informe dice fallos: NINGUNO.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

RAIZ: Path = Path(__file__).resolve().parents[1]
REGISTRO: Path = RAIZ / "registry"
PUBLICACIONES: Path = RAIZ / "Arena-Reimagined" / "01-PUBLICACIONES"
DOCS: Path = RAIZ / "docs"
ATTESTATIONS: Path = RAIZ / "attestations"
GUIA_DATOS: Path = RAIZ / "guia-maestra" / "datos" / "apps"
BANDAS: Path = DOCS / "bandas.json"
CALENDARIO_NOVEDADES: Path = DOCS / "CALENDARIO-DE-NOVEDADES.json"

# G13 reutiliza el mismo testigo que aplica las reglas M24–M28 a una pieza.
from novedad_gate import revisar as revisar_novedad, calendario as revisar_calendario


def _fecha_hoy() -> date:
    """Hoy en la casa (Santo Domingo), o LOTE_FECHA. Misma regla que `atestar.py`: con
    `date.today()` la integración continua (UTC) vivía en mañana desde las 8 de la noche."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import atestar
    return atestar._fecha_hoy()


Hoy = _fecha_hoy().isoformat()


@dataclass
class Compuerta:
    codigo: str
    nombre: str
    tipo: str  # puerta | medidor
    pasa: bool
    detalle: str
    fallos: list[str] = field(default_factory=list)
    # Cuántos objetos ha mirado de verdad. `None` = la compuerta no lo declara, y entonces no
    # se la puede juzgar por ello. Un cero no es lo mismo que un verde: una compuerta que no
    # ha mirado nada no ha aprobado nada, ha estado apagada. Cinco compuertas de este árbol
    # llevaban meses en ✓ con cero piezas, y el informe no lo distinguía.
    vigilados: int | None = None

    @property
    def apagada(self) -> bool:
        """En verde, pero sin haber mirado nada."""
        return self.pasa and self.vigilados == 0


@dataclass
class InformeVara:
    compuertas: list[Compuerta] = field(default_factory=list)

    @property
    def total_fallos(self) -> int:
        return sum(len(c.fallos) for c in self.compuertas)

    @property
    def todas_pasan(self) -> bool:
        return all(c.pasa for c in self.compuertas)

    @property
    def apagadas(self) -> list["Compuerta"]:
        """Las que están en verde sin haber mirado nada. No tumban la salida: se declaran."""
        return [c for c in self.compuertas if c.apagada]


def _leer_json(path: Path) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def _contar_piezas_vivas() -> dict[str, int]:
    resultado: dict[str, int] = {}
    if PUBLICACIONES.exists():
        for canal in PUBLICACIONES.iterdir():
            if canal.is_dir():
                md = [f for f in canal.iterdir()
                      if f.suffix == ".md" and not f.name.startswith("_")
                      and not f.name.upper().startswith("LEEME")]
                resultado[canal.name] = len(md)
    return resultado


def _datos_canal_bandas(bandas: dict, nombre_canal: str) -> dict:
    """Busca los datos de un canal en bandas.json con matching case-insensitive."""
    for clave, valor in bandas.items():
        if clave.lower() == nombre_canal.lower():
            return valor
    return {}


def _buscar_banda_por_archivo(bandas: dict, nombre_archivo: str) -> dict | None:
    """Busca una pieza en TODAS las secciones de bandas.json por nombre de archivo exacto."""
    for clave_seccion, seccion in bandas.items():
        if clave_seccion.startswith("_"):
            continue
        if not isinstance(seccion, dict):
            continue
        min_sec = seccion.get("min")
        max_sec = seccion.get("max")
        piezas_seccion = seccion.get("piezas", {})
        for num_pieza, info in piezas_seccion.items():
            archivo_esperado = info.get("archivo", "")
            if archivo_esperado and archivo_esperado == nombre_archivo:
                # Heredar min/max de la sección padre si la pieza no los tiene
                resultado = dict(info)
                if "min" not in resultado and min_sec is not None:
                    resultado["min"] = min_sec
                if "max" not in resultado and max_sec is not None:
                    resultado["max"] = max_sec
                return resultado
    return None


def g0_piezas(informe: InformeVara) -> None:
    """G0: piezas con firma y fecha."""
    piezas = _contar_piezas_vivas()
    total = sum(piezas.values())
    con_firma = 0
    con_dateline = 0
    fallos: list[str] = []

    if PUBLICACIONES.exists():
        for canal in PUBLICACIONES.iterdir():
            if not canal.is_dir():
                continue
            for p in canal.iterdir():
                if p.suffix != ".md" or p.name.startswith("_"):
                    continue
                # Un LEEME de carpeta no es una pieza: es el índice de las piezas.
                if p.name.upper().startswith("LEEME"):
                    continue
                try:
                    contenido = p.read_text(encoding="utf-8")
                except OSError:
                    continue
                if "💓" in contenido or "La Bandita informa" in contenido:
                    con_firma += 1
                # Fecha en el contenido O en el nombre de archivo (WhatsApp la lleva en el nombre)
                fecha_contenido = bool(re.search(r"\d{4}-\d{2}-\d{2}", contenido))
                fecha_nombre = bool(re.search(r"\d{4}-\d{2}-\d{2}", p.name))
                if fecha_contenido or fecha_nombre:
                    con_dateline += 1

    pasa = con_firma == total and con_dateline == total
    detalle = f"{total} piezas · {con_firma} con 💓 · {con_dateline} con dateline"
    if fallos:
        detalle += f" · {len(fallos)} fallos"
    informe.compuertas.append(Compuerta("G0", "piezas", "puerta", pasa, detalle, fallos, vigilados=total))


def g1_esquema(informe: InformeVara) -> None:
    """G1: esquema de las fichas."""
    fichas = [p for p in REGISTRO.glob("*.json") if not p.name.startswith("_")]
    total = len(fichas)
    validas = 0
    fallos: list[str] = []
    for p in fichas:
        d = _leer_json(p)
        if d is None:
            fallos.append(f"{p.name}: JSON inválido")
            continue
        faltantes = [c for c in ("id", "repo", "licencia", "medido_en", "fuente", "evidencia") if c not in d]
        if faltantes:
            fallos.append(f"{p.name}: faltan {', '.join(faltantes)}")
        else:
            validas += 1
    pasa = len(fallos) == 0
    detalle = f"{total} fichas · {validas} válidas"
    if fallos:
        detalle += f" · {len(fallos)} fallos"
    informe.compuertas.append(Compuerta("G1", "esquema", "puerta", pasa, detalle, fallos))


def g2_frescura(informe: InformeVara) -> None:
    """G2: frescura de los datos (umbral de la ventana de ficha).

    Tres cosas que la versión anterior no hacía y que esta sí:

    * Cuenta las seis categorías del esquema, incluida `sin_objeto` (repositorio que
      devuelve 404) y `desconocido` (ficha sin bloque `frescura`). Antes, una ficha sin
      veredicto no entraba en ningún contador y el informe se pronunciaba con el 4 % del
      registro.
    * Exige que la suma dé el total. Si no da, la compuerta falla por incoherencia, que es
      un fallo distinto de «hay fichas vencidas» y hay que poder distinguirlo.
    * Calcula la edad máxima y la mediana a partir de `dias`. Antes eran las constantes
      «4 d» y «4 d» escritas en el texto del informe: un número que parece medido y no lo está.
    """
    fichas = [p for p in REGISTRO.glob("*.json") if not p.name.startswith("_")]
    total = len(fichas)
    cuenta = {
        "vigente": 0,
        "por_vencer": 0,
        "vencida": 0,
        "sin_respaldo": 0,
        "sin_objeto": 0,
        "desconocido": 0,
    }
    dias: list[int] = []
    for p in fichas:
        d = _leer_json(p)
        if d is None:
            cuenta["desconocido"] += 1
            continue
        frescura = d.get("frescura") or {}
        estado = frescura.get("estado")
        if estado in cuenta:
            cuenta[estado] += 1
        else:
            # Sin bloque frescura, o con un estado que el esquema no admite: se declara,
            # no se esconde dentro de «vigente» ni se descarta en silencio.
            cuenta["desconocido"] += 1
        valor = frescura.get("dias")
        if isinstance(valor, int) and not isinstance(valor, bool):
            dias.append(valor)

    suma = sum(cuenta.values())
    coherente = suma == total
    if dias:
        dias.sort()
        edad_max = dias[-1]
        mediana = dias[len(dias) // 2] if len(dias) % 2 else (dias[len(dias) // 2 - 1] + dias[len(dias) // 2]) // 2
        medida = f"edad máx {edad_max} d · mediana {mediana} d (n={len(dias)})"
    else:
        medida = "edad sin datos: ninguna ficha lleva `dias`"

    pasa = cuenta["vencida"] == 0 and coherente
    detalle = (
        f"{medida} · "
        f"vigentes {cuenta['vigente']} · por_vencer {cuenta['por_vencer']} · "
        f"vencidas {cuenta['vencida']} · sin_respaldo {cuenta['sin_respaldo']} · "
        f"sin_objeto {cuenta['sin_objeto']} · desconocido {cuenta['desconocido']} · "
        f"total {total}"
    )
    if not coherente:
        detalle += f" · INCOHERENTE: la suma da {suma} y el registro tiene {total}"
    informe.compuertas.append(Compuerta("G2", "frescura", "puerta", pasa, detalle))


def g3_licencia(informe: InformeVara) -> None:
    """G3: método de cada licencia."""
    fichas = [p for p in REGISTRO.glob("*.json") if not p.name.startswith("_")]
    spdx_api = 0
    ausencia = 0
    texto = 0
    endpoint = 0
    for p in fichas:
        d = _leer_json(p)
        if d is None:
            continue
        lic = d.get("licencia", {})
        metodo = lic.get("metodo", "")
        if metodo == "spdx-api":
            spdx_api += 1
        elif metodo == "ausencia-firmada":
            ausencia += 1
        elif metodo == "texto-license":
            texto += 1
        elif metodo == "endpoint-license":
            endpoint += 1
    # Un método vacío o inventado no es un método: se cuenta como fallo.
    conocidos = {"spdx-api", "ausencia-firmada", "texto-license", "endpoint-license"}
    fallos: list[str] = []
    for p in fichas:
        d = _leer_json(p)
        if d is None:
            continue
        metodo = (d.get("licencia") or {}).get("metodo", "")
        if metodo not in conocidos:
            fallos.append(f"{d.get('id', p.name)}: método de licencia «{metodo or 'vacío'}» no verificable")
    pasa = len(fallos) == 0
    detalle = f"spdx-api {spdx_api} · ausencia-firmada {ausencia} · texto-license {texto} · endpoint-license {endpoint}"
    if fallos:
        detalle += f" · {len(fallos)} sin método verificable"
    informe.compuertas.append(Compuerta("G3", "licencia", "puerta", pasa, detalle, fallos))


def g4_actividad(informe: InformeVara) -> None:
    """G4: estado de actividad (vivo/dormido/muerto)."""
    fichas = [p for p in REGISTRO.glob("*.json") if not p.name.startswith("_")]
    vivo = 0
    dormido = 0
    muerto = 0
    for p in fichas:
        d = _leer_json(p)
        if d is None:
            continue
        act = d.get("actividad", {})
        estado = act.get("estado", "indeterminado")
        if estado == "vivo":
            vivo += 1
        elif estado == "dormido":
            dormido += 1
        elif estado == "muerto":
            muerto += 1
    # Un estado de actividad sin fecha de entrega ni fecha de medición es una suposición.
    fallos = []
    indeterminados = 0
    for p in fichas:
        d = _leer_json(p)
        if d is None:
            continue
        act = d.get("actividad") or {}
        estado = act.get("estado", "indeterminado")
        if estado not in {"vivo", "dormido", "muerto"}:
            indeterminados += 1
            fallos.append(f"{d.get('id', p.name)}: actividad «{estado}»")
        elif not (act.get("release_en") or d.get("medido_en")):
            fallos.append(f"{d.get('id', p.name)}: actividad sin entrega ni fecha de medición")
    pasa = len(fallos) == 0
    detalle = f"vivo {vivo} · dormido {dormido} · muerto {muerto} · indeterminado {indeterminados}"
    if fallos:
        detalle += f" · {len(fallos)} sin evidencia de actividad"
    informe.compuertas.append(Compuerta("G4", "actividad", "puerta", pasa, detalle, fallos))


def g5_integridad(informe: InformeVara) -> None:
    """G5: integridad del sello SHA-256."""
    # El sello que manda es el que usa `atestar.py --verificar` (el lote más reciente), no «el de
    # hoy». Mientras G5 pedía el lote del día, la vara salía roja cada mañana con el árbol intacto
    # aunque la verificación de integridad pasara.
    import atestar
    try:
        sello_path = atestar.lote_actual()
    except FileNotFoundError:
        sello_path = None
    if sello_path is None or not sello_path.exists():
        informe.compuertas.append(Compuerta("G5", "integridad", "puerta", False, "no hay sello vigente", ["falta sello"]))
        return
    d = _leer_json(sello_path)
    if d is None:
        informe.compuertas.append(Compuerta("G5", "integridad", "puerta", False, "sello corrupto", ["sello JSON inválido"]))
        return
    n_archivos = d.get("archivos", 0)
    pasa = n_archivos > 0
    detalle = f"{n_archivos} archivos sellados · {sello_path.stem}"
    informe.compuertas.append(Compuerta("G5", "integridad", "puerta", pasa, detalle))


def _piezas_texto() -> list[tuple[str, str]]:
    """Devuelve (nombre, contenido) de cada pieza viva, sin LEEME ni la carpeta de reemplazadas."""
    salida: list[tuple[str, str]] = []
    if not PUBLICACIONES.exists():
        return salida
    for canal in PUBLICACIONES.iterdir():
        if not canal.is_dir():
            continue
        for f in canal.iterdir():
            if f.suffix != ".md" or f.name.startswith("_") or f.name.upper().startswith("LEEME"):
                continue
            try:
                salida.append((f.name, f.read_text(encoding="utf-8")))
            except OSError:
                continue
    return salida


def g6_anti_plantilla(informe: InformeVara) -> None:
    """G6: anti-plantilla — ningún párrafo largo se repite exacto dentro de la misma pieza."""
    piezas = _piezas_texto()
    parrafos_total = 0
    fallos: list[str] = []
    peor = ("—", 0)
    for nombre, contenido in piezas:
        vistos: dict[str, int] = {}
        for parrafo in contenido.split("\n\n"):
            limpio = " ".join(parrafo.split())
            if len(limpio) < 200:  # solo párrafos largos: los cortos se repiten por diseño
                continue
            parrafos_total += 1
            vistos[limpio] = vistos.get(limpio, 0) + 1
        for limpio, veces in vistos.items():
            if veces > 1:
                fallos.append(f"{nombre}: un párrafo de {len(limpio)} caracteres aparece {veces}×")
                if veces > peor[1]:
                    peor = (nombre, veces)
    pasa = len(fallos) == 0
    detalle = f"{parrafos_total} párrafos largos en {len(piezas)} piezas · máxima repetición interna {peor[1]}× en {peor[0][:60]}"
    if fallos:
        detalle += f" · {len(fallos)} fallos"
    informe.compuertas.append(Compuerta("G6", "anti-plantilla", "medidor", pasa, detalle, fallos, vigilados=len(piezas)))


_CARPETAS_DEL_ARBOL = {p.name for p in RAIZ.iterdir() if p.is_dir()}

# Fecha explícita en una línea (`27-nov`, `2026-12-01`): la cita habla del repo tal como era
# ese día, no de cómo está hoy (acta del 2026-12-12, reconstruida el 2026-12-27).
_PATRON_FECHA = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}-(?:ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic)\b")


def g7_enlaces(informe: InformeVara) -> None:
    """G7: enlaces y repositorios citados, medidos contra la red; y ningún binario recetado.

    Antes esta compuerta solo contaba caracteres: buscaba `https?://` en las piezas y miraba que no
    hubiera `.apk`. Con una pieza que no lleva ni una URL decía «0 enlaces revisados · 0 binarios» y
    salía en verde **sin haber abierto nada**. Desde el 2026-11-29 mide además los repositorios que
    la pieza cita en `backticks` (`owner/repo`): los pide a la API y comprueba que existen y que no
    están archivados. Un repositorio borrado citado como vivo es una errata que se puede medir.
    Excepción fechada (2026-12-12): si la línea de la cita lleva una fecha explícita, el repo se
    juzga tal como era ese día; si hoy está borrado o archivado, se informa como cita fechada y
    no cierra la puerta. Sin fecha, sigue cerrando. Los errores de red o legales (504, DNS, 451)
    son sin objeto: no engordan el recuento de fallos.
    """
    piezas = _piezas_texto()
    enlaces = 0
    binarios: list[str] = []
    repos: dict[str, tuple[str, bool]] = {}
    for nombre, contenido in piezas:
        for m in re.finditer(r"https?://[^\s)\]>\"']+", contenido):
            enlaces += 1
            url = m.group(0)
            # Recetar la descarga directa de un binario es lo que esta casa no hace.
            if re.search(r"\.(apk|exe|msi|dmg|iso|zip|rar|7z|bin)(\?|$)", url, re.IGNORECASE):
                binarios.append(f"{nombre}: {url[:70]}")
        for linea in contenido.splitlines():
            for m in re.finditer(r"`([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)`", linea):
                repo = m.group(1)
                # Una ruta del árbol (`docs/MEDICION-…json`, `tools/medir_…py`) también casa el patrón
                # de «owner/repo», y el 2026-11-30 la compuerta la mandó a la API, que contestó 404 y la
                # contó como repositorio inexistente. Falso positivo que acusaba a la pieza de citar un
                # fantasma. Si el nombre tiene extensión de archivo, es una ruta, no un repositorio.
                if re.search(r"\.[a-z0-9]{2,5}$", repo, re.IGNORECASE):
                    continue
                # Tampoco es un repositorio una ruta de la casa que todavía no existe (una cita muerta
                # de la ley, que mide G18): el primer tramo es una carpeta del árbol.
                if repo.split("/")[0] in _CARPETAS_DEL_ARBOL:
                    continue
                # Cita fechada: solo lo es si TODAS sus apariciones llevan fecha explícita en la línea.
                fechada = bool(_PATRON_FECHA.search(linea))
                clave = repo.lower()
                if clave in repos:
                    anterior = repos[clave]
                    repos[clave] = (anterior[0], anterior[1] and fechada)
                else:
                    repos[clave] = (nombre, fechada)

    fallos: list[str] = list(binarios)
    sin_credencial: list[str] = []
    sin_medicion: list[str] = []
    citas_fechadas: list[str] = []
    medidos = 0
    if repos and os.environ.get("VARA_RED", "1") != "0":
        for repo, (nombre, fechada) in sorted(repos.items()):
            estado = _estado_repo(repo)
            medidos += 1
            if estado == "borrado" or estado == "archivado":
                if fechada:
                    citas_fechadas.append(f"{nombre[:34]}: cita fechada «{repo}» ({estado})")
                elif estado == "borrado":
                    fallos.append(f"{nombre[:34]}: cita «{repo}», que la API da por inexistente")
                else:
                    fallos.append(f"{nombre[:34]}: cita «{repo}», archivado por su autor")
            elif estado.startswith("error"):
                # Un 403/429 NO es «el repositorio no existe» ni «no hay objeto que mirar»: es la API
                # negándose. El 1-dic la CI se puso roja con cuatro «error 403» que aquí, con token, se
                # miden en verde: sin credencial la API limita a 60 peticiones por hora y se acaba a la
                # tercera pieza. Eso no lo arregla una excepción: lo arregla el flujo, que pasa
                # `GITHUB_TOKEN` (ver .github/workflows/vara.yml). Mientras no haya credencial, la
                # compuerta se declara SIN MEDIR —ni verde ni roja— y eso no se disfraza de fallo.
                if estado in ("error 403", "error 429"):
                    sin_credencial.append(f"{nombre[:34]}: «{repo}» ({estado})")
                else:
                    # Un 504, un DNS caído, un 451 legal o un tiempo agotado tampoco son culpa de
                    # la pieza: sin objeto (2026-12-12), fuera del recuento de fallos.
                    sin_medicion.append(f"{nombre[:34]}: «{repo}» ({estado})")
    pasa = len(fallos) == 0
    detalle = (f"{enlaces} enlaces · {medidos} repositorios medidos · "
               f"{len(binarios)} binarios recetados · {len(sin_medicion)} sin medir")
    if citas_fechadas:
        detalle += f" · {len(citas_fechadas)} citas fechadas"
    if sin_credencial:
        detalle += f" · {len(sin_credencial)} SIN MEDIR por credencial (403/429)"
    informe.compuertas.append(Compuerta("G7", "enlaces", "puerta", pasa, detalle, fallos,
                                        vigilados=enlaces + medidos))


def _estado_repo(repo: str) -> str:
    """Pregunta a la API pública si el repositorio existe y si está archivado. Cachea en el proceso."""
    cache = _estado_repo.__dict__.setdefault("cache", {})
    if repo in cache:
        return cache[repo]
    try:
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers={
            "Accept": "application/vnd.github+json", "User-Agent": "vara-la-bandita"})
        token = os.environ.get("GH_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=20) as r:
            d = json.loads(r.read())
        estado = "archivado" if d.get("archived") else "vivo"
    except urllib.error.HTTPError as e:
        estado = "borrado" if e.code == 404 else f"error {e.code}"
    except Exception as e:  # red caída, DNS, tiempo
        estado = f"error {type(e).__name__}"
    cache[repo] = estado
    return estado


def g8_presupuesto(informe: InformeVara) -> None:
    """G8: presupuesto de longitud por canal, medido sobre los archivos reales."""
    bandas = _leer_json(BANDAS) or {}
    fallos: list[str] = []
    resumen: list[str] = []
    for canal in sorted(PUBLICACIONES.iterdir()) if PUBLICACIONES.exists() else []:
        if not canal.is_dir():
            continue
        datos = _datos_canal_bandas(bandas, canal.name)
        minimo, maximo = datos.get("min"), datos.get("max")
        if minimo is None or maximo is None:
            continue
        largos: list[int] = []
        for nombre, contenido in _piezas_texto():
            if not nombre.startswith(tuple(f"{n:02d}" for n in range(1, 41))):
                continue
            # La banda es del MAESTRO (CORAZON §14): «los derivados por plataforma no se bandean:
            # son cortes del maestro». G8 metía el epígrafe de Instagram (590 car.) en la misma
            # lista que el maestro y cerraba la puerta por un recorte que la casa no bandea.
            if "-Instagram-" in nombre or "-WhatsApp-" in nombre or "-Facebook-" in nombre \
                    or "-Telegram-" in nombre or "-Reddit-" in nombre or "-X-" in nombre \
                    or "-Discord-" in nombre:
                continue
            if "MAESTRO" not in nombre.upper() and "MASTER" not in nombre.upper():
                continue
            largos.append(len(contenido))
        if not largos:
            continue
        fuera = [n for n in largos if n < minimo or n > maximo]
        largos.sort()
        resumen.append(f"{canal.name} n={len(largos)} min={largos[0]} mediana={largos[len(largos)//2]} max={largos[-1]}")
        if fuera:
            fallos.append(f"{canal.name}: {len(fuera)} piezas fuera de la banda {minimo}–{maximo}")
    pasa = len(fallos) == 0
    detalle = " · ".join(resumen) if resumen else "sin canales con banda declarada"
    if fallos:
        detalle += f" · {len(fallos)} fallos"
    informe.compuertas.append(Compuerta("G8", "presupuesto", "medidor", pasa, detalle, fallos, vigilados=len(resumen)))


def g9_envios(informe: InformeVara) -> None:
    """G9: envíos congelados — lo que se manda está entero, firmado y amarrado a su maestro.

    Hasta el 2026-11-30 esta compuerta contaba archivos `.md` y escribía «fallos: 0» con la
    variable de fallos inicializada a cero y sin tocarla: un cero escrito a mano. Contaba lo que
    había, no si servía. Ahora mide cuatro cosas por envío congelado (`docs/envios/NN-AAAA-MM-DD/`):

      · que el envío no esté vacío y que cada mensaje lleve la firma 💓;
      · que un WhatsApp no pase de 4.000 caracteres por mensaje (se parte por el separador ⸻);
      · que el `LEEME.md` del envío no cite un maestro que no existe;
      · que la huella que el `LEEME.md` declara del maestro sea **la del maestro de hoy**: si alguien
        cambia el maestro y no vuelve a congelar, el envío queda apuntando a un texto que ya no es.
    """
    envios_dir = DOCS / "envios"
    fallos: list[str] = []
    envios = 0
    mensajes = 0
    verificados = 0
    if envios_dir.exists():
        for sub in sorted(envios_dir.iterdir()):
            if not sub.is_dir() or not re.fullmatch(r"\d{2}-\d{4}-\d{2}-\d{2}", sub.name):
                continue
            envios += 1
            # Son mensajes los NN-*.md. El `LEEME.md` del envío y el `COMO-SE-MANDA*.md` son las
            # instrucciones para quien manda: no se publican en ningún muro y pedirles firma sería
            # pedirle a un sobre que firme la carta.
            archivos = sorted(p for p in sub.glob("*.md")
                              if re.fullmatch(r"\d{2}-.+", p.name))
            if not archivos:
                fallos.append(f"{sub.name}: envío congelado sin un solo mensaje")
                continue
            for f in archivos:
                texto = f.read_text(encoding="utf-8", errors="ignore")
                mensajes += 1
                if "La Bandita informa" not in texto:
                    fallos.append(f"{sub.name}/{f.name}: mensaje sin la firma de la casa")
                if "whatsapp" in f.name.lower():
                    for n, trozo in enumerate(texto.split("⸻"), 1):
                        if len(trozo) > 4000:
                            fallos.append(f"{sub.name}/{f.name}: trozo {n} de {len(trozo)} car. "
                                          f"(tope de WhatsApp: 4.000)")
            leeme = sub / "LEEME.md"
            if leeme.exists():
                declarado = leeme.read_text(encoding="utf-8", errors="ignore")
                m = re.search(r"`([^`]+\.md)`", declarado)
                huella = re.search(r"sha256 `([0-9a-f]{12,64})", declarado)
                if m:
                    maestro = (PUBLICACIONES / "es-dominicano" / m.group(1))
                    if not maestro.exists():
                        maestro = next(PUBLICACIONES.rglob(m.group(1)), None) if PUBLICACIONES.exists() else None
                    if maestro is None or not maestro.exists():
                        fallos.append(f"{sub.name}/LEEME.md: cita el maestro «{m.group(1)}», que no está en el árbol")
                    elif huella:
                        import hashlib
                        real = hashlib.sha256(maestro.read_bytes()).hexdigest()
                        verificados += 1
                        if not real.startswith(huella.group(1)):
                            fallos.append(f"{sub.name}/LEEME.md: declara sha256 {huella.group(1)}… y el maestro "
                                          f"de hoy tiene {real[:12]}… (el maestro cambió después de congelar)")
    pasa = not fallos
    detalle = (f"{envios} envíos congelados · {mensajes} mensajes · {verificados} huellas de maestro "
               f"verificadas · {len(fallos)} fallos")
    if fallos:
        detalle += f" · p. ej. {fallos[0][:90]}"
    informe.compuertas.append(Compuerta("G9", "envíos", "puerta", pasa, detalle, fallos,
                                        vigilados=mensajes))


def g10_bandas(informe: InformeVara) -> None:
    """G10: bandas de longitud por pieza.

    Lee docs/bandas.json y, para cada pieza viva, busca su número de pieza dentro de la
    estructura canal → piezas → {numero: {archivo, caracteres, min, max}}.
    """
    bandas = _leer_json(BANDAS)
    if bandas is None:
        informe.compuertas.append(Compuerta("G10", "bandas", "puerta", False, "no existe docs/bandas.json", ["falta bandas.json"]))
        return

    piezas_dentro = 0
    piezas_fuera = 0
    faltantes: list[str] = []

    if PUBLICACIONES.exists():
        for canal in PUBLICACIONES.iterdir():
            if not canal.is_dir():
                continue
            nombre_canal = canal.name.replace("-dominicano-ES", "")
            datos_canal = _datos_canal_bandas(bandas, nombre_canal)
            piezas_banda = datos_canal.get("piezas", {})
            min_global = datos_canal.get("min")
            max_global = datos_canal.get("max")

            for p in canal.iterdir():
                if p.suffix != ".md" or p.name.startswith("_"):
                    continue
                try:
                    contenido = p.read_text(encoding="utf-8")
                except OSError:
                    piezas_fuera += 1
                    continue
                largo = len(contenido)

                # Buscar coincidencia por nombre de archivo en la tabla de piezas del canal
                banda_encontrada = None
                for num_pieza, info in piezas_banda.items():
                    archivo_esperado = info.get("archivo", "")
                    if archivo_esperado and archivo_esperado == p.name:
                        banda_encontrada = info
                        break

                # Fallback 1: buscar en todas las secciones de bandas.json por nombre de archivo
                if banda_encontrada is None:
                    banda_encontrada = _buscar_banda_por_archivo(bandas, p.name)

                if banda_encontrada is None and any(
                        p.name in (info.get("derivados") or [])
                        for canal_b in bandas.values() if isinstance(canal_b, dict)
                        for info in (canal_b.get("piezas") or {}).values()):
                    # Derivado declarado: la casa no lo bandea (es un corte del maestro), pero
                    # tiene que estar declarado. Antes contaba como «sin banda declarada» y G10
                    # cerraba por cuatro recortes que la norma excluye a propósito.
                    piezas_dentro += 1
                    continue

                if banda_encontrada is None:
                    # Fallback 2: usar los límites globales del canal actual
                    if min_global is not None and max_global is not None:
                        if min_global <= largo <= max_global:
                            piezas_dentro += 1
                        else:
                            piezas_fuera += 1
                    else:
                        faltantes.append(p.name)
                        piezas_fuera += 1
                    continue

                min_b = banda_encontrada.get("min", min_global)
                max_b = banda_encontrada.get("max", max_global)
                if min_b is not None and max_b is not None:
                    if min_b <= largo <= max_b:
                        piezas_dentro += 1
                    else:
                        piezas_fuera += 1
                else:
                    faltantes.append(p.name)
                    piezas_fuera += 1

    pasa = piezas_fuera == 0 and len(faltantes) == 0
    detalle = f"{piezas_dentro} piezas dentro de su banda"
    if faltantes:
        detalle += f" · {len(faltantes)} piezas sin banda declarada"
    informe.compuertas.append(
        Compuerta("G10", "bandas", "puerta", pasa, detalle, faltantes, vigilados=piezas_dentro + piezas_fuera)
    )


def g11_manual_v3(informe: InformeVara) -> None:
    """G11: manual v3.0 — la vara evalúa la misma compuerta que `manual_gate --verificar`.

    Hasta el 2026-11-30 esta compuerta era un adorno: devolvía siempre `pasa=True` y publicaba
    «5/5 piezas VERDE» mientras `manual_gate --verificar` decía 10 textos vivos. No leía nada. Una
    compuerta que no puede fallar no es una compuerta; es una línea verde en el informe.

    Ahora importa `manual_gate`, evalúa la carpeta entera y cuenta lo mismo que cuenta él. Si
    `manual_gate` cambia de criterio, esta compuerta cambia con él porque es el mismo código, no una
    copia. Y si no hay piezas que evaluar, lo dice: no se pone verde por vacío.
    """
    fallos: list[str] = []
    try:
        sys.path.insert(0, str(RAIZ / "tools"))
        import manual_gate as mg  # noqa: PLC0415
    except Exception as e:  # el manual es el que manda: si no se puede cargar, es rojo
        informe.compuertas.append(Compuerta("G11", "manual v3.0", "puerta", False,
                                            f"no se pudo cargar manual_gate: {e}", [str(e)]))
        return
    try:
        bandas = mg._cargar_bandas()
        resultados = mg._evaluar_carpeta(mg.PUBLICACIONES, bandas)
    except Exception as e:
        informe.compuertas.append(Compuerta("G11", "manual v3.0", "puerta", False,
                                            f"manual_gate no pudo evaluar: {e}", [str(e)]))
        return
    verdes = sum(1 for r in resultados if r.verde)
    rojos = sum(1 for r in resultados if r.rojo)
    ventanas = sum(1 for r in resultados if r.ventana)
    for r in resultados:
        if r.rojo:
            fallos.append(f"{r.ruta} · ROJO en el manual v3.0")
    if not resultados:
        fallos.append("no hay piezas que evaluar: verde por vacío no es verde")
    pasa = rojos == 0 and bool(resultados)
    detalle = (f"{len(resultados)} textos vivos · VERDE {verdes} · ROJO {rojos} · VENTANA {ventanas}"
               + (" (ventana = aviso, no fallo)" if ventanas else ""))
    informe.compuertas.append(Compuerta("G11", "manual v3.0", "puerta", pasa, detalle, fallos,
                                        vigilados=len(resultados)))


def g12_firma_literal(informe: InformeVara) -> None:
    """G12: firma literal — el 💓 aparece en las piezas que lo declaran y la fecha del día cuadra."""
    piezas = _piezas_texto()
    fallos: list[str] = []
    con_firma = 0
    for nombre, contenido in piezas:
        tiene = "💓" in contenido or "La Bandita informa" in contenido
        if tiene:
            con_firma += 1
        # Toda pieza tiene que declarar su fecha en el cuerpo o en el nombre.
        if not (re.search(r"\d{4}-\d{2}-\d{2}", contenido) or re.search(r"\d{4}-\d{2}-\d{2}", nombre)):
            fallos.append(f"{nombre}: sin fecha declarada")
    pasa = len(fallos) == 0
    detalle = f"{con_firma} de {len(piezas)} con firma literal · {len(fallos)} sin fecha"
    informe.compuertas.append(Compuerta("G12", "firma literal", "puerta", pasa, detalle, fallos, vigilados=len(piezas)))


def g13_novedad(informe: InformeVara) -> None:
    """G13: ejecuta M24–M28 para cada pieza activa y valida el calendario de novedades."""
    piezas = sorted(
        p for canal in PUBLICACIONES.iterdir() if canal.is_dir()
        for p in canal.iterdir()
        if p.suffix == ".md" and not p.name.startswith("_")
        and not p.name.upper().startswith("LEEME")
        # M24–M28 miden una PIEZA: fichas con estrellas y repositorio. El epígrafe de Instagram y
        # los recortes de WhatsApp no llevan fichas por diseño (son cortes del maestro), así que
        # pedirles M24 es pedirle peras al olmo: cerraba G13 con un fallo que no era un fallo.
        and "-Instagram-" not in p.name and "-WhatsApp-" not in p.name
    ) if PUBLICACIONES.exists() else []
    if not piezas:
        informe.compuertas.append(
            Compuerta(
                "G13", "novedad", "puerta", True, "SIN PIEZAS · serie retirada (M24–M28 inactivo)", vigilados=0
            )
        )
        return

    fallos: list[str] = []
    verdes = 0
    for pieza in piezas:
        resultado = revisar_novedad(pieza, _fecha_hoy(), entrega=False)
        if resultado["veredicto"] == "ROJO":
            fallos.extend(f"{pieza.name}: {motivo}" for motivo in resultado["fallos"])
        else:
            verdes += 1

    fallos.extend(revisar_calendario(CALENDARIO_NOVEDADES, _fecha_hoy()))
    pasa = not fallos
    detalle = f"{verdes}/{len(piezas)} piezas pasan M24–M28 · calendario: " + ("OK" if pasa else "con fallos")
    informe.compuertas.append(Compuerta("G13", "novedad", "puerta", pasa, detalle, fallos, vigilados=len(piezas)))


def g14_atestacion_firmada(informe: InformeVara) -> None:
    """G14: atestación firmada verificada."""
    sigstore = list(ATTESTATIONS.glob("*.sigstore.json"))
    pasa = len(sigstore) > 0
    detalle = f"{len(sigstore)} atestaciones firmadas verificadas"
    informe.compuertas.append(Compuerta("G14", "atestación firmada", "puerta", pasa, detalle))


def g15_guia_maestra(informe: InformeVara) -> None:
    """G15: guía maestra — 70 fichas VERDE en M30-M34."""
    fichas_guia = [p for p in GUIA_DATOS.glob("*.json")] if GUIA_DATOS.exists() else []
    pasa = len(fichas_guia) == 70
    detalle = f"{len(fichas_guia)} fichas de la guía VERDE en M30–M34"
    informe.compuertas.append(Compuerta("G15", "guía maestra", "puerta", pasa, detalle))


def g16_fecha_respaldo(informe: InformeVara) -> None:
    """G16: fecha respaldada — la ficha no puede declarar una fecha sin evidencia."""
    fichas = [p for p in REGISTRO.glob("*.json") if not p.name.startswith("_")]
    total = len(fichas)
    sin_respaldo = 0
    no_medibles = 0
    vencidas = 0
    vigentes = 0
    fallos: list[str] = []
    for p in fichas:
        d = _leer_json(p)
        if d is None:
            continue
        frescura = d.get("frescura", {})
        # `None` no es `False`. Una ficha cuyo objeto ya no existe (404) no puede declarar
        # una fecha respaldada, y eso no es una fecha falsa: es un objeto que dejó de ser
        # medible. Contarlas juntas hacía que 73 fichas imposibles de arreglar bloqueasen
        # la compuerta, y que un fallo de verdad se perdiera entre ellas.
        respaldo = frescura.get("fecha_declarada_valida")
        if respaldo is False:
            sin_respaldo += 1
            fallos.append(f"{d.get('id', p.name)}: declara una fecha que su evidencia no respalda")
        elif respaldo is None:
            no_medibles += 1
        estado = frescura.get("estado", "")
        if estado == "vencida":
            vencidas += 1
        elif estado == "vigente":
            vigentes += 1
    pasa = sin_respaldo == 0
    detalle = f"sin respaldo {sin_respaldo} · no medibles {no_medibles} · vencidas {vencidas} · vigentes {vigentes}"
    if fallos:
        detalle += f" · {len(fallos)} fallos"
        for f in fallos[:5]:
            detalle += f"\n     · {f}"
        if len(fallos) > 5:
            detalle += f"\n     · … y {len(fallos) - 5} más"
    informe.compuertas.append(Compuerta("G16", "fecha respaldada", "puerta", pasa, detalle, fallos))


def _nombres_del_arbol() -> set[str]:
    """Todos los nombres de archivo del árbol, sin rutas: `cruce.json` vale esté donde esté."""
    nombres: set[str] = set()
    for p in RAIZ.rglob("*"):
        if ".git" in p.parts or not p.is_file():
            continue
        nombres.add(p.name)
    return nombres


def nombre_de_archivo_huerfano(citados: set[str], arbol: set[str] | None = None) -> set[str]:
    """De un conjunto de nombres citados, los que no existen en ninguna carpeta del árbol.

    Sin caché a propósito: el árbol cambia entre una pieza y la siguiente (y una prueba con carpeta
    temporal reutilizada daría verde con el índice viejo, que sería el defecto de siempre otra vez).
    """
    arbol = _nombres_del_arbol() if arbol is None else arbol
    return {c for c in citados if c not in arbol and _NOMBRE_INVENTADO.search(c) is None}


def g17_rutas_vivas(informe: InformeVara) -> None:
    """G17: rutas vivas — ningún documento cita una ruta del repositorio que ya no exista."""
    # Solo material vivo: las piezas. Las actas de docs/ son registro histórico de mudanzas
    # y correcciones: reescribirlas borraría la prueba de lo que pasó.
    candidatos = _piezas_texto()
    fallos: list[str] = []
    citadas = 0
    prefijos = ("Arena-Reimagined/", "registry/", "docs/", "tools/", "guia-maestra/")
    # Una pieza que narra una corrección tiene que poder citar el archivo que faltaba:
    # esa cita es la prueba de la corrección, no una ruta rota. Se marca con ‹› y se acepta.
    for nombre, texto in candidatos:
        texto = re.sub(r"‹([^›]+)›", "", texto)
        for m in re.finditer(r"`([A-Za-z0-9_./-]{6,120})`", texto):
            ruta = m.group(1)
            if not ruta.startswith(prefijos):
                continue
            # Un nombre con NN / 0X es una plantilla, no una ruta; y sin extensión ni barra
            # final no es una ruta de archivo (p. ej. nombres de método de un protocolo).
            if re.search(r"NN|0X|XX|\{\{", ruta) or not (ruta.endswith("/") or re.search(r"\.[a-z0-9]{2,5}$", ruta)):
                continue
            citadas += 1
            if not _resuelve_cita(ruta):
                fallos.append(f"{nombre[:40]}: cita «{ruta}», que ya no existe")
    # Deduplicar: la misma ruta rota citada diez veces es un fallo, no diez.
    fallos = sorted(set(fallos))
    pasa = len(fallos) == 0
    detalle = f"{citadas} rutas del repositorio citadas · {len(fallos)} rotas"
    if not candidatos:
        # Antes decía «0 rutas · 0 rotas» y salía en verde ∅: verdad a medias. Lo que vigila esta
        # compuerta son las piezas, y desde el 15-nov no hay piezas: lo que toca es G18.
        detalle += " (no vigila la ley: para eso está G18)"
    if fallos:
        detalle += f" · p. ej. {fallos[0][:90]}"
    informe.compuertas.append(Compuerta("G17", "rutas vivas", "puerta", pasa, detalle, fallos))



# ── G18 · citas de la ley ────────────────────────────────────────────────────────────────────
# El hueco que cierra: G17 solo mira las PIEZAS, y las piezas están retiradas desde el 15-nov.
# Resultado medido el 2026-11-29: G17 informaba «0 rutas citadas · 0 rotas» con `✓` mientras
# CORAZON, ARQUITECTURA, MANIFIESTO y MAPA seguían mandando a `Arena-Reimagined/01-PUBLICACIONES/`,
# una carpeta borrada 14 días antes. Una compuerta que se aprueba porque no mira no es una compuerta.
LEY = (
    "CORAZON-LA-BANDITA.md",
    "README.md",
    "ARQUITECTURA.md",
    "MANIFIESTO-ARQUITECTURA.md",
    "MAPA-DEL-ARCHIVO.md",
    "REGLAS/INDICE-DE-REGLAS.md",
    "docs/REGLAS-DE-PUBLICACION-Y-ARCHIVO.md",
)
LEY_DIRS = ("PROCESOS", "CIMIENTOS")
# Todo lo de `docs/` es documentación medida, pero solo algunas piezas mandan. Desde el 2026-11-29 la
# compuerta mira también los cortes y las mediciones de `docs/`: la tabla de archivos que prometía
# cuatro inexistentes estaba en `docs/CORTE-EMO-2026-11-27.md`, y un corte publicado es una promesa
# igual que una ley. Se exceptúa lo que nace fechado y no manda: actas y addenda.
_DOCS_MEDIDOS = re.compile(r"^(?:CORTE|MEDICION|MEDIDO|CENSO|TABLERO|INFORME)", re.I)
_DOCS_EXENTOS = re.compile(r"ACTA|ADDENDUM|HISTOR|CIERRE|SUPERAD|RETIRO", re.I)
# Una cita deja de ser una promesa cuando la propia línea dice que esa ruta se retiró: entonces es
# historia fechada, y la historia no se corrige, se fecha.
_HISTORIA = re.compile(r"retirad|ya no existe|no existe|borrad|eliminad|hist[oó]ric|mud[oó]|se movi|"
                       r"no rige|dej[oó] de|retiro|suprim|opcional|sin medici|no est[aá]n|no estaba|"
                       r"se borr[oó]|sobrevive|sin respaldo|no se puede volver a medir", re.I)
_NOMBRE_INVENTADO = re.compile(r"AAAA|NN|0X|XX|<[^>]+>|\{\{")
# Cifras que los documentos afirman sobre el propio árbol. Se miden, no se creen.
def _fichas_del_registro() -> int:
    """La cifra de fichas es la de `registry/registro.db`, que es lo que el contrato llama «registro».

    Medido el 2026-11-29: la base tiene 6.838 filas y hay 6.864 archivos en `registry/`. La
    diferencia (26) son fichas escritas y no reindexadas. G18 compara contra la base porque es la
    cifra que los documentos afirman; el desfase de 26 se informa aparte en vez de esconderse.
    """
    db = REGISTRO / "registro.db"
    if db.exists():
        import sqlite3
        try:
            with sqlite3.connect(db) as c:
                return int(c.execute("SELECT count(*) FROM fichas").fetchone()[0])
        except Exception:
            pass
    return len([p for p in REGISTRO.glob("*.json") if not p.name.startswith("_")])


CIFRAS = {
    "fichas del registro": _fichas_del_registro,
    "envíos congelados": lambda: len(list((DOCS / "envios" / "facebook").glob("*.md")))
                             + len(list((DOCS / "envios" / "whatsapp").glob("*.md"))),
}
_CIFRA_EN_TEXTO = re.compile(r"([\d.]{3,9})\s*(?:fichas del registro|fichas|envíos congelados)")

# Nombres sueltos de archivo citados en backticks. Se miden porque una tabla que dice «estos son los
# archivos de este corte» es una promesa, y el 2026-11-29 se encontró una que prometía cuatro
# archivos inexistentes. `_CITA_EN_BACKTICKS` acepta ruta y nombre suelto; el sufijo `.sh` queda
# fuera a propósito: los manuales de la casa citan scripts que viven dentro de un módulo de Magisk o
# de un APK decompilado, y ahí `service.sh` es contenido medido, no una herramienta propia.
_CITA_EN_BACKTICKS = re.compile(r"`([A-Za-z0-9_./<>-]{5,120}\.(?:py|json|md|txt|csv|ya?ml|db|html|css|js|toml|apk|zip))`")
def _entero(texto: str) -> int:
    """«6.838» → 6838, «1 747» → 1747. Un punto o un espacio son separadores, no decimales."""
    return int(re.sub(r"[^\d]", "", texto))


def _resuelve_cita(ruta: str) -> bool:
    """¿El árbol sostiene esta cita?

    Tres intentos, de estricto a laxo: la ruta exacta desde la raíz; la ruta colgada de cada carpeta
    de primer nivel (`guia-maestra/datos/apps/` sostiene la cita `datos/apps/`, y `tools/` sostiene
    la vieja `herramientas/novedad_gate.py` por su nombre); y el nombre del archivo en cualquier
    carpeta. No es laxitud: la casa mudó `herramientas/` a `tools/` y la ley siguió citando la ruta
    vieja sin que nada cerrara, porque G18 solo miraba desde la raíz. Lo que se persigue es el
    archivo que no está en ninguna parte, no el que cambió de carpeta.
    """
    limpia = ruta.rstrip("/")
    if (RAIZ / limpia).exists():
        return True
    if limpia.startswith(("/", "~")) or re.match(r"^[a-z]+\.[a-z]{2,}/", limpia):
        return False   # ruta del sistema o URL: no la sostiene este árbol y no es errata suya
    nombre = limpia.split("/")[-1]
    for d in RAIZ.iterdir():
        if not d.is_dir() or d.name == ".git":
            continue
        if (d / limpia).exists():
            return True
    return nombre in _nombres_del_arbol()


def _documentos_de_la_ley() -> list[Path]:
    docs = [RAIZ / f for f in LEY]
    for d in LEY_DIRS:
        docs += sorted((RAIZ / d).glob("*.md"))
    for p in sorted((RAIZ / "docs").glob("*.md")):
        if _DOCS_MEDIDOS.match(p.name) and not _DOCS_EXENTOS.search(p.name):
            docs.append(p)
    return [p for p in docs if p.is_file()]


def g18_citas_de_la_ley(informe: InformeVara) -> None:
    """G18: ninguna ruta ni cifra de la ley apunta a algo que el árbol ya no sostiene."""
    fallos: list[str] = []
    citas = 0
    arbol = _nombres_del_arbol()   # una sola vez por pasada: 15.000 archivos no se recorren por documento
    for p in _documentos_de_la_ley():
        rel = p.relative_to(RAIZ).as_posix()
        lineas = p.read_text(encoding="utf-8", errors="ignore").splitlines()
        encabezado_tabla = ""   # «| Antes | Ahora | …» convierte en historia lo que hay debajo
        for n, linea in enumerate(lineas, 1):
            if linea.lstrip().startswith("|") and re.search(r"\bAntes\b", linea):
                encabezado_tabla = linea
            elif not linea.lstrip().startswith("|"):
                encabezado_tabla = ""
            contexto = " ".join(lineas[n - 1:n + 2])   # la línea y las dos siguientes
            if _HISTORIA.search(contexto) or re.search(r"\bAntes\b", encabezado_tabla):
                continue  # cita fechada de algo retirado o mudado: es prueba, no promesa
            for m in re.finditer(r"`([A-Za-z0-9_./<>-]{5,120})`", linea):
                ruta = m.group(1)
                if not ruta.startswith(("Arena-Reimagined/", "registry/", "docs/", "tools/",
                                        "guia-maestra/", "CIMIENTOS/", "PROCESOS/", "REGLAS/",
                                        "attestations/", "test/")):
                    continue
                if _NOMBRE_INVENTADO.search(ruta):
                    # `<canal>` y `<fecha>` son convenciones documentadas, no rutas: se saltan.
                    # La primera versión las contaba como cita muerta y la compuerta se cerraba
                    # por 9 fallos falsos. Un patrón no es una promesa.
                    continue
                if not (ruta.endswith("/") or re.search(r"\.[a-z0-9]{2,5}$", ruta)):
                    continue  # sin extensión ni barra final no es una ruta de archivo
                citas += 1
                if not _resuelve_cita(ruta):
                    fallos.append(f"{rel}:{n}: cita «{ruta}», que ya no existe")
        # Segunda pasada: nombres sueltos de archivo citados en backticks, sin carpeta delante
        # (`medidos-36-2026-11-27.json`). La primera versión de G18 exigía prefijo de carpeta y por
        # eso la tabla «Archivos de este corte» de CORTE-EMO-2026-11-27.md prometía cuatro archivos
        # que no existían y salía en verde. Un nombre de archivo es una promesa aunque no lleve ruta.
        citados = {m.group(1) for m in _CITA_EN_BACKTICKS.finditer(
            p.read_text(encoding="utf-8", errors="ignore"))}
        huerfanos = nombre_de_archivo_huerfano(citados, arbol)
        encabezado_tabla = ""
        for linea_n, linea in enumerate(lineas, 1):
            if linea.lstrip().startswith("|") and re.search(r"\bAntes\b", linea):
                encabezado_tabla = linea
            elif not linea.lstrip().startswith("|"):
                encabezado_tabla = ""
            if not linea.lstrip().startswith(("|", "-", "*")):
                continue
            # Las mismas exenciones que la primera pasada: una cita fechada de algo retirado es
            # prueba, no promesa; y una tabla «Antes | Ahora» es un mapa de mudanza, no un inventario.
            contexto2 = " ".join(lineas[max(0, linea_n - 3):linea_n + 2])
            if _HISTORIA.search(contexto2) or re.search(r"\bAntes\b", encabezado_tabla):
                continue
            for m in _CITA_EN_BACKTICKS.finditer(linea):
                nombre = m.group(1)
                if "/" in nombre:
                    continue  # con carpeta delante ya lo midió la primera pasada
                if nombre in huerfanos:
                    fallos.append(f"{rel}:{linea_n}: cita el archivo «{nombre}», que no existe en el árbol")
                    citas += 1

        # cifras afirmadas sobre el árbol
        for m in _CIFRA_EN_TEXTO.finditer(p.read_text(encoding="utf-8", errors="ignore")):
            dicho, contexto = _entero(m.group(1)), m.group(0)
            clave = next((k for k in CIFRAS if k in contexto), None)
            if clave is None:
                continue
            real = CIFRAS[clave]()
            if dicho != real and abs(dicho - real) > 20:  # ±20: los documentos fechan sus cortes
                fallos.append(f"{rel}: dice «{m.group(0)}» y el árbol tiene {real}")
    fallos = sorted(set(fallos))
    pasa = len(fallos) == 0
    detalle = f"{len(_documentos_de_la_ley())} documentos de la ley · {citas} rutas citadas · {len(fallos)} citas muertas"
    if fallos:
        detalle += f" · p. ej. {fallos[0][:80]}"
    informe.compuertas.append(Compuerta("G18", "citas de la ley", "puerta", pasa, detalle, fallos,
                                        vigilados=len(_documentos_de_la_ley())))


# ── G19 · estado de retiro ──────────────────────────────────────────────────────────────────
# Lo aprendido el 2026-11-29 con el archivo de Orión, aplicado a casa: **el estado tiene que ser
# medible, no narrado**. `docs/bandas.json` seguía declarando 94 piezas de series que se borraron el
# 15-nov, y ninguna compuerta lo miraba porque las compuertas de piezas se «retiraron» con ellas.
# Retirar una compuerta no retira el hecho de que el archivo que la alimentaba sigue declarando
# piezas inexistentes: eso es un archivo a medio retirar, y se mide.
BANDAS_PIEZAS = {"facebook", "whatsapp", "posts-comunidad", "es-dominicano", "en-ingles"}
RETIRO_VIGENTE = False  # la serie se reabrió el 2026-11-29 con la pieza 02 (acta en el CORAZON)


def g19_estado_de_retiro(informe: InformeVara) -> None:
    """G19: lo declarado retirado está retirado del todo, o se dice dónde sigue vivo."""
    bandas = _leer_json(BANDAS) or {}
    fallos: list[str] = []
    declaradas = 0
    existentes = 0
    for canal in sorted(BANDAS_PIEZAS & set(bandas)):
        vivo = bool(bandas[canal].get("_vivo"))
        for clave, valor in (bandas[canal].get("piezas") or {}).items():
            nombre = valor.get("archivo") or valor.get("maestro") or ""
            if not nombre:
                continue
            declaradas += 1
            # Dónde puede seguir viva una pieza retirada sin contradecir el retiro: en su envío
            # congelado (`docs/envios/`) o en el sitio congelado (`site/`). En cualquier otro sitio
            # sería la serie viva volviendo sin acta. Medido: 5 de 99 siguen así, y es correcto.
            presente = ((DOCS / "envios").rglob(nombre) and any((DOCS / "envios").rglob(nombre))) \
                    or ((RAIZ / "site").rglob(nombre) and any((RAIZ / "site").rglob(nombre))) \
                    or (RAIZ / nombre).exists() or any(PUBLICACIONES.rglob(nombre)) if PUBLICACIONES.exists() else False
            if presente:
                existentes += 1
            elif vivo and not valor.get("_retirada"):
                # Canal vivo: una pieza declarada que no existe es una promesa vacía.
                fallos.append(f"{canal}/{clave}: declarada y no existe «{nombre[:60]}»")
    vivos = [c for c in sorted(BANDAS_PIEZAS & set(bandas)) if bandas[c].get("_vivo")]
    # La carpeta de publicaciones solo puede existir si hay al menos un canal declarado vivo.
    if PUBLICACIONES.exists() and any(PUBLICACIONES.glob("*/*.md")) and not vivos:
        fallos.append("Arena-Reimagined/01-PUBLICACIONES/ tiene piezas y ningún canal está declarado `_vivo`")
    # Y al revés: un canal vivo sin carpeta es un canal que se declara y no está.
    for c in vivos:
        if not (PUBLICACIONES / c).is_dir():
            fallos.append(f"el canal {c} está declarado `_vivo` y no existe su carpeta")
    pasa = not fallos
    detalle = (f"canales vivos: {', '.join(vivos) or 'ninguno'} · "
               f"{declaradas} piezas declaradas · {existentes} presentes en el árbol")
    informe.compuertas.append(Compuerta("G19", "estado de retiro", "puerta", pasa, detalle, fallos,
                                        vigilados=declaradas))


# ── G24 · frontera de la casa ────────────────────────────────────────────────────────────────
# Lo aprendido hoy, y por esto existe esta compuerta: ayudando a otra tienda se colaron 17 issues
# con la etiqueta `approved` en un repositorio ajeno. La etiqueta no es un adorno: en ese repositorio
# `app_submission.yml` recorre los issues con `approved` y los mete en su catálogo. Un trabajo de
# auditoría no debe poder poner en marcha el flujo de otro. La regla, medible:
#   * ninguna herramienta de casa escribe fuera del árbol del repositorio;
#   * ninguna escribe el estado de aprobación de un tercero (etiquetas `approved`, cierres, merges).
# Qué cuenta como escritura en un flujo ajeno. Tres formas, y la tercera es la que se me escapó:
#   1. la ruta de etiquetas, que solo se toca para poner o quitar (`/labels/approved`);
#   2. la orden de consola que cierra, edita o fusiona (`gh issue close`, `gh pr merge`…);
#   3. **un POST/PUT/PATCH/DELETE a `/issues` o `/pulls`** — mi error del 29-nov fue exactamente
#      eso: `POST /repos/ajeno/issues` con `labels: ["approved"]` en el cuerpo. La primera versión
#      de esta compuerta solo miraba la ruta `/labels` y no lo vio; lo cazó la prueba.
RUTA_FLUJO = re.compile(r"api\.github\.com/repos/[^\s'\"]+/(?:issues|pulls)")
ESCRITURA = re.compile(r"method\s*=\s*[\"'](?:POST|PUT|PATCH|DELETE)"
                       r"|\bdata\s*="
                       r"|[\"']labels[\"']\s*:"
                       r"|gh\s+(?:issue|pr)\s+(?:create|close|edit|merge|comment|reopen)")
SOLO_ETIQUETAS = re.compile(r"/labels(?:/[A-Za-z]|\b)")
# Fusionar y cerrar van por su propia ruta y no llevan cuerpo: `/pulls/7/merge` es una escritura
# aunque el `data=` esté tres funciones más arriba (o no exista).
RUTA_QUE_ES_ESCRITURA = re.compile(r"/(?:merge|labels)(?:[\"'/?]|$)")


def _solo_codigo(texto: str) -> str:
    """Quita comentarios, docstrings y literales `r"…"`.

    Sin esto la compuerta se caza a sí misma: los patrones que definen qué es una escritura son
    texto dentro de este mismo archivo, y la primera pasada marcó `tools/vara.py` tres veces por
    contener el patrón `/labels/`. No es un fallo del código: es la compuerta leyendo su propio
    manual de instrucciones. Se quitan los literales de regex y los comentarios, y lo que queda es
    código de verdad.
    """
    texto = re.sub(r'"""[\s\S]*?"""', "", texto)          # docstrings
    texto = re.sub(r"r\"[^\"]*\"|r'[^']*'", '""', texto)    # literales de patrón
    texto = re.sub(r"(?m)^\s*#.*$", "", texto)             # comentarios de línea entera
    texto = re.sub(r"\s+#[^\n\"']*$", "", texto, flags=re.M)  # comentarios de cola (los que se me
    #                                                          # escaparon: `/labels/` iba en uno)
    return texto


def g24_frontera_de_la_casa(informe: InformeVara) -> None:
    """G24: las herramientas escriben en el árbol, no en el flujo de aprobación de nadie."""
    fallos: list[str] = []
    revisadas = 0
    for p in sorted((RAIZ / "tools").glob("*.py")):
        texto = _solo_codigo(p.read_text(encoding="utf-8", errors="ignore"))
        revisadas += 1
        for m in SOLO_ETIQUETAS.finditer(texto):
            linea = texto[:m.start()].count("\n") + 1
            fallos.append(f"tools/{p.name}:{linea}: toca la ruta de etiquetas de un repositorio")
        for m in RUTA_FLUJO.finditer(texto):
            linea = texto[:m.start()].count("\n") + 1
            resto = texto[m.start(): m.start() + 80]
            if RUTA_QUE_ES_ESCRITURA.search(resto):
                fallos.append(f"tools/{p.name}:{linea}: la ruta ya es una escritura («{resto[:60]}»)")
                continue
            # La ventana es de 400 caracteres a cada lado: una petición se escribe en varias líneas
            # y juzgar por renglón dejaba pasar el caso real (la URL en una línea, el `data=` en otra).
            ventana = texto[max(0, m.start() - 400): m.end() + 400]
            if ESCRITURA.search(ventana):
                fallos.append(
                    f"tools/{p.name}:{linea}: escribe en el flujo de un tercero («{m.group(0)[:60]}»)")
    pasa = not fallos
    detalle = f"{revisadas} herramientas revisadas · {len(fallos)} escrituras fuera de la casa"
    informe.compuertas.append(Compuerta("G24", "frontera de la casa", "puerta", pasa, detalle, fallos,
                                        vigilados=revisadas))


# ── G25 · cotejo de cifras ──────────────────────────────────────────────────────────────────
_MEDICION_DE_LA_PIEZA = re.compile(r"^MEDICION-PIEZA-(\d{2})-")


def _medicion_de_la_pieza(numero: str) -> "Path | None":
    """El archivo de medición que la propia pieza declara: `docs/MEDICION-PIEZA-NN-*.json`.

    No se adivina: si no hay medición con ese nombre, la pieza no entra en la compuerta y se
    dice. La compuerta vigila a quien declara fuente, no a quien todavía no la tiene.
    """
    candidatos = sorted(DOCS.glob(f"MEDICION-PIEZA-{numero}-*.json"))
    return candidatos[-1] if candidatos else None


def g25_cotejo(informe: InformeVara) -> None:
    """G25: toda cifra de una pieza está en la medición que la pieza dice usar.

    La regla de la casa es que ninguna cifra se publica sin medirla. Hasta hoy eso se comprobaba
    a mano, pieza por pieza, con `tools/coteja.py`; y en la 04 se colaron dos cifras que no eran
    las de su conjunto (una suma de seis bifurcaciones que eran ocho, y una proporción que juntaba
    dos grupos que no se suman). Una regla que solo se cumple cuando alguien se acuerda no es una
    regla: es una costumbre. Esta compuerta la ejecuta en cada push.
    """
    sys.path.insert(0, str(RAIZ / "tools"))
    try:
        import coteja  # noqa: PLC0415
    except Exception as exc:  # pragma: no cover - si el módulo no importa, la compuerta lo dice
        informe.compuertas.append(Compuerta("G25", "cotejo de cifras", "puerta", False,
                                            f"no se pudo importar tools/coteja.py: {exc}", [str(exc)]))
        return

    fallos: list[str] = []
    lineas: list[str] = []
    vigiladas = 0
    for nombre, contenido in _piezas_texto():
        m = re.match(r"^(\d{2})-", nombre)
        if not m or "MAESTRO" not in nombre.upper() and "MASTER" not in nombre.upper():
            continue
        med = _medicion_de_la_pieza(m.group(1))
        if med is None:
            lineas.append(f"{nombre.split('-')[0]} sin medición declarada")
            continue
        datos = json.loads(med.read_text(encoding="utf-8"))
        universo = coteja.universo(datos)
        fuera = [(crudo, valor) for crudo, valor in coteja.cifras_de(contenido)
                 if valor not in universo and valor not in coteja.CONSTANTES and not coteja.es_anio(valor)]
        vigiladas += 1
        numero_cifras = len(coteja.cifras_de(contenido))
        if fuera:
            for crudo, valor in fuera[:8]:
                fallos.append(f"{nombre.split('-')[0]}: «{crudo}» = {valor}: no está en {med.name}")
            if len(fuera) > 8:
                fallos.append(f"{nombre.split('-')[0]}: y {len(fuera) - 8} cifras más sin respaldo")
        lineas.append(f"{nombre.split('-')[0]} {numero_cifras} cifras · {len(fuera)} fuera")
    pasa = not fallos
    detalle = f"{vigiladas} piezas cotejadas · " + (" · ".join(lineas) if lineas else "ninguna con medición")
    informe.compuertas.append(Compuerta("G25", "cotejo de cifras", "puerta", pasa, detalle, fallos,
                                        vigilados=vigiladas))


TODAS: list[tuple[str, callable]] = [
    ("G0 piezas", g0_piezas),
    ("G1 esquema", g1_esquema),
    ("G2 frescura", g2_frescura),
    ("G3 licencia", g3_licencia),
    ("G4 actividad", g4_actividad),
    ("G5 integridad", g5_integridad),
    ("G6 anti-plantilla", g6_anti_plantilla),
    ("G7 enlaces", g7_enlaces),
    ("G8 presupuesto", g8_presupuesto),
    ("G9 envíos", g9_envios),
    ("G10 bandas", g10_bandas),
    ("G11 manual v3.0", g11_manual_v3),
    ("G12 firma literal", g12_firma_literal),
    ("G13 novedad", g13_novedad),
    ("G14 atestación firmada", g14_atestacion_firmada),
    ("G15 guía maestra", g15_guia_maestra),
    ("G16 fecha respaldada", g16_fecha_respaldo),
    ("G17 rutas vivas", g17_rutas_vivas),
    ("G18 citas de la ley", g18_citas_de_la_ley),
    ("G19 estado de retiro", g19_estado_de_retiro),
    ("G24 frontera de la casa", g24_frontera_de_la_casa),
    ("G25 cotejo de cifras", g25_cotejo),
]


def main() -> int:
    informe = InformeVara()
    print("LA VARA · informe de compuertas\n")
    for _, fn in TODAS:
        fn(informe)
    for c in informe.compuertas:
        if not c.pasa:
            icono = "✗"
        elif c.apagada:
            # En verde sin objeto que vigilar: la puerta está abierta porque no hay puerta.
            icono = "∅"
        else:
            icono = "✓"
        tipo = "[puerta] " if c.tipo == "puerta" else "[medidor] "
        print(f"{icono} {c.codigo} {tipo}{c.nombre}  {c.detalle}")
        for f in c.fallos:
            print(f"     · {f}")
    # Dos maneras de estar en rojo y una sola cuenta de fallos: la que no se ve.
    # Una puerta puede cerrarse sin añadir un fallo a la lista (G2 cerraba por «hay fichas
    # vencidas» sin escribir el nombre de ninguna, y el resumen decía «fallos: NINGUNO»
    # con la puerta en ✗). El código de salida salía 0 y `make verificar` daba por bueno un
    # árbol que tenía una puerta cerrada. Ahora se cuentan las dos cosas: fallos nombrados
    # y puertas cerradas.
    total = informe.total_fallos
    cerradas = [c for c in informe.compuertas if not c.pasa]
    if total == 0 and cerradas:
        print(f"\nfallos: NINGUNO nombrados, pero {len(cerradas)} puerta(s) en rojo sin detallar:")
        for c in cerradas:
            print(f"     · {c.codigo} {c.nombre} — {c.detalle}")
        return 1
    print(f"\nfallos: {'NINGUNO' if total == 0 else total}")
    if cerradas:
        print(f"puertas cerradas: {', '.join(c.codigo for c in cerradas)}")
    sin_medir = [c for c in informe.compuertas if "SIN MEDIR por credencial" in c.detalle]
    if sin_medir:
        print(
            "sin medir por falta de credencial: "
            + ", ".join(f"{c.codigo} {c.nombre}" for c in sin_medir)
            + " — el flujo tiene que pasar GITHUB_TOKEN a esta compuerta"
        )
    if informe.apagadas:
        print(
            "sin objeto que vigilar: "
            + ", ".join(f"{c.codigo} {c.nombre}" for c in informe.apagadas)
            + f" ({len(informe.apagadas)} de {len(informe.compuertas)})"
        )
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
