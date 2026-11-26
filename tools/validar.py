#!/usr/bin/env python3
"""Validador de tinynorte: reglas del directorio de Anthropic. Sólo biblioteca estándar.

Uso: python3 -P tools/validar.py <carpeta> [--para-enviar]
Imprime OK (salida 0) o un problema por renglón (salida 1).
Cada problema empieza con su área: estructura:, manifiesto:, privacidad:,
readme:, skill:, bitacora:, referencias: ... Los de la vara del oído empiezan
con el fichero y el renglón: SKILL.md:N:, conceptos.md:N:, donde-corre.md:N:,
bitacora.md:N: y, en el README, readme:N:.
"""
import datetime
import json
import re
import sys
from pathlib import Path

MAX_ARCHIVO = 5 * 1024 * 1024
MAX_PLUGIN = 50 * 1024 * 1024
NOMBRE_OK = re.compile(r"^[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?$")
ARCHIVOS_DE_SISTEMA = {".ds_store", "thumbs.db", "desktop.ini"}
RESERVADOS_WINDOWS = {"con", "prn", "aux", "nul",
                      *(f"com{i}" for i in range(1, 10)),
                      *(f"lpt{i}" for i in range(1, 10))}
CARACTERES_WINDOWS = set('<>:"|?*\\')
PRIVADOS = [
    ("correo", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("IP privada 10.x", re.compile(r"(?<![\d.])10(\.\d{1,3}){3}(?!\d|\.\d)")),
    ("IP privada 192.168.x",
     re.compile(r"(?<![\d.])192\.168(\.\d{1,3}){2}(?!\d|\.\d)")),
    ("ruta /Users/", re.compile(r"/Users/")),
    ("ruta de casa ~/", re.compile(r"~/[\w.-]")),
]

DESCARGO = {
    "es": "tinynorte es un proyecto independiente; no está afiliado ni respaldado por Anthropic.",
    "en": "tinynorte is an independent project; it is not affiliated with or endorsed by Anthropic.",
    "zh": "tinynorte 是一个独立项目，与 Anthropic 没有隶属关系，也未获得 Anthropic 的认可。",
}
ETIQUETAS_MENU = [
    "Personalizar", "Plugins", "Habilidades", "Conectores",
    "Customize", "Plugins", "Skills", "Connectors",
    "自定义", "插件", "技能", "连接器",
]
PROMESAS_PROHIBIDAS = ["cada semana", "semanal", "every week", "weekly", "每周", "每星期"]
ENCABEZADOS_AYUDA = {"es": "## Si ayudas a alguien", "en": "## If you help someone",
                     "zh": "## 如果你在帮别人"}
EJEMPLOS = [
    "¿Por qué ya no veo Personalizar?",
    "What's a connector and do I need one?",
    "我的技能去哪儿了？",
    "Mi mamá dice que ya no ve sus habilidades",
]
CAMPOS_ENTRADA = [
    "- Aplica a:", "- Nombres:", "- Qué cambió:", "- What changed:", "- 变了什么:",
    "- Qué significa para ti:", "- What it means for you:", "- 对你意味着什么:",
    "- Fuentes:", "- Estado:",
]
BITACORA = "skills/tinynorte/references/bitacora.md"
REFERENCIAS_SKILL = ["bitacora.md", "conceptos.md", "donde-corre.md"]
FECHA = r"\d{4}-\d{2}-\d{2}"
CONSULTADA = re.compile(rf"\(consultadas? {FECHA}\)")
VIGENTE = re.compile(rf"^Vigente al: ({FECHA})\s*$", re.M)
ENCABEZADO_ENTRADA = re.compile(rf"^## {FECHA}(?: → {FECHA})? · \S.*$")
LIGA_AYUDA = re.compile(r"support\.claude\.com/(es|en|zh-CN)/articles/(\d+)")
YAML_PELIGROSO = re.compile(r":(?:[ \t]|$)|[ \t]#")
MIN_PALABRAS_README = 40
MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
            "septiembre", "octubre", "noviembre", "diciembre"]
MESES_EN = ["January", "February", "March", "April", "May", "June", "July", "August",
            "September", "October", "November", "December"]
CAMPOS_DE_PROSA = ["- Nombres:", "- Qué cambió:", "- What changed:", "- 变了什么:",
                   "- Qué significa para ti:", "- What it means for you:", "- 对你意味着什么:"]
OIDO_RUTA = re.compile(r"\S[ \t]+>[ \t]+\S|\S[ \t]*＞[ \t]*\S")
OIDO_FECHA = re.compile(r"(?<![\d-])\d{4}-\d{2}-\d{2}(?![\d-])|\d{4}‑\d{2}‑\d{2}")
# «Nov 30», «Nov. 30» (EN) y «30 nov.» (ES, con punto). Sin «Mar» ni «May», que chocan con
# palabras comunes, y sin mes-día con número («11-18»), que chocaría con «2-3».
OIDO_FECHA_ABREVIADA = re.compile(
    r"\b(?:Jan|Feb|Apr|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)\.?\s\d{1,2}\b"
    r"|\b\d{1,2}\s(?:ene|feb|abr|jun|jul|ago|sept?|oct|nov|dic)\.")
OIDO_ENCABEZADO_FECHA = re.compile(rf"^## {FECHA}")
OIDO_URL = re.compile(r"(?<!\]\()https?://")


def archivos(plugin: Path) -> list[Path]:
    """Archivos del plugin, sin lo generado en evals/results/ (no se envía)."""
    ignorada = plugin / "evals" / "results"
    return sorted(f for f in plugin.rglob("*")
                  if f.is_file() and ignorada not in f.parents)


def _rel(plugin: Path, f: Path) -> str:
    return f.relative_to(plugin).as_posix()


def colisiones_por_mayusculas(rutas: list[str]) -> list[str]:
    """Rutas que sólo difieren en mayúsculas (chocan en Windows y macOS)."""
    grupos: dict[str, list[str]] = {}
    for r in rutas:
        grupos.setdefault(r.casefold(), []).append(r)
    return [" / ".join(sorted(g)) for g in grupos.values() if len(g) > 1]


def _problema_de_nombre(parte: str) -> str | None:
    if parte.lower() in ARCHIVOS_DE_SISTEMA:
        return "archivo de sistema"
    if parte.endswith((".", " ")):
        return "termina en punto o espacio (inválido en Windows)"
    if any(c in CARACTERES_WINDOWS or ord(c) < 32 for c in parte):
        return "carácter inválido en Windows"
    if parte.split(".")[0].lower() in RESERVADOS_WINDOWS:
        return "nombre reservado de Windows"
    return None


def problemas_estructura(plugin: Path) -> list[str]:
    plugin = Path(plugin)
    out = []
    for prohibido in ("bin", "hooks", "agents", ".mcp.json"):
        if (plugin / prohibido).exists():
            out.append(f"estructura: {prohibido} en la raíz (tinynorte es sólo skills)")
    rutas, total = [], 0
    for f in archivos(plugin):
        rel = _rel(plugin, f)
        rutas.append(rel)
        for parte in rel.split("/"):
            motivo = _problema_de_nombre(parte)
            if motivo:
                out.append(f"estructura: {rel}: {motivo}")
                break
        tam = f.stat().st_size
        total += tam
        if tam >= MAX_ARCHIVO:
            out.append(f"estructura: {rel}: pesa 5 MiB o más")
    if total >= MAX_PLUGIN:
        out.append("estructura: el plugin pesa 50 MiB o más")
    for c in colisiones_por_mayusculas(rutas):
        out.append(f"estructura: nombres que sólo difieren en mayúsculas: {c}")
    return out


def problemas_manifiesto(plugin: Path, para_enviar: bool = False) -> list[str]:
    plugin = Path(plugin)
    ruta = plugin / ".claude-plugin" / "plugin.json"
    try:
        m = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [f"manifiesto: no se pudo leer {ruta.name}: {e}"]
    if not isinstance(m, dict):
        return ["manifiesto: plugin.json no es un objeto"]
    out = []
    name = m.get("name")
    if name != "tinynorte" or not NOMBRE_OK.match(str(name)):
        out.append(f"manifiesto: name debe ser 'tinynorte' (hay {name!r})")
    if not SEMVER.match(str(m.get("version", ""))):
        out.append(f"manifiesto: version no es semver (hay {m.get('version')!r})")
    if not str(m.get("description", "")).strip():
        out.append("manifiesto: falta description")
    if para_enviar:
        if not m.get("author"):
            out.append("manifiesto: falta author")
        if not m.get("license") and not any(
                (plugin / n).is_file() for n in ("LICENSE", "LICENSE.md", "LICENSE.txt")):
            out.append("manifiesto: falta license (campo o archivo LICENSE)")
    return out


def problemas_privacidad(plugin: Path) -> list[str]:
    plugin = Path(plugin)
    out = []
    for f in archivos(plugin):
        datos = f.read_bytes()
        if b"\0" in datos:
            continue
        texto = datos.decode("utf-8", errors="replace")
        for etiqueta, patron in PRIVADOS:
            if patron.search(texto):
                out.append(f"privacidad: {_rel(plugin, f)}: {etiqueta}")
    return out


def _leer(f: Path) -> str | None:
    try:
        return f.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def contar_palabras_fuera_de_codigo(texto: str) -> int:
    """Palabras (tramos sin espacios) fuera de los bloques cercados con ```."""
    dentro, total = False, 0
    for linea in texto.splitlines():
        if linea.lstrip().startswith("```"):
            dentro = not dentro
        elif not dentro:
            total += len(linea.split())
    return total


def fecha_hablada(iso: str, idioma: str) -> str:
    """La fecha AAAA-MM-DD como se dice en voz alta: es, en o zh."""
    try:
        f = datetime.date.fromisoformat(iso)
    except ValueError:
        raise ValueError(f"fecha inválida: {iso!r}") from None
    if idioma == "es":
        return f"{f.day} de {MESES_ES[f.month - 1]} de {f.year}"
    if idioma == "en":
        return f"{MESES_EN[f.month - 1]} {f.day}, {f.year}"
    if idioma == "zh":
        return f"{f.year} 年 {f.month} 月 {f.day} 日"
    raise ValueError(f"idioma desconocido: {idioma!r}")


def _problemas_de_un_renglon(linea: str) -> list[str]:
    """Qué suena mal en un renglón ya sin código ni marcas de cita."""
    es_fecha_de_encabezado = bool(OIDO_ENCABEZADO_FECHA.match(linea))
    es_vigente = linea.startswith("Vigente al:")
    malos = []
    if OIDO_RUTA.search(linea):
        malos.append("ruta con «>»")
    if not (es_fecha_de_encabezado or es_vigente):
        for f in OIDO_FECHA.findall(CONSULTADA.sub("", linea)):
            malos.append(f"fecha ISO «{f}»")
    for f in OIDO_FECHA_ABREVIADA.findall(linea):
        malos.append(f"fecha abreviada «{f}»")
    if "→" in linea and not es_fecha_de_encabezado:
        malos.append("flecha «→»")
    if OIDO_URL.search(linea):
        malos.append("URL suelta")
    return malos


def problemas_de_oido(texto: str, donde: str) -> list[str]:
    """Lo que un lector de pantalla o la voz leería mal: rutas con «>», fechas ISO,
    flechas y URL sueltas. Ignora el código cercado y el código en línea."""
    dentro, problemas = False, []
    for n, linea in enumerate(texto.splitlines(), 1):
        if linea.lstrip().startswith("```"):
            dentro = not dentro
            continue
        if dentro:
            continue
        limpia = re.sub(r"`[^`]*`", "", linea)
        limpia = re.sub(r"^(?:[ \t]*>)+[ \t]*", "", limpia)
        problemas += [f"{donde}:{n}: {m}" for m in _problemas_de_un_renglon(limpia)]
    return problemas


def problemas_oido_bitacora(texto: str, donde: str = "bitacora") -> list[str]:
    """Aplica la vara del oído sólo a los campos de prosa de la bitácora."""
    problemas = []
    for n, linea in enumerate(texto.splitlines(), 1):
        if linea.startswith(tuple(CAMPOS_DE_PROSA)):
            problemas += [f"{donde}:{n}: {m.split(': ', 1)[1]}"
                          for m in problemas_de_oido(linea, donde)]
    return problemas


def _lineas_frontmatter(texto: str) -> list[str] | None:
    """Renglones entre los `---` iniciales, o None si no hay frontmatter cerrado."""
    lineas = texto.splitlines()
    if not lineas or lineas[0].strip() != "---":
        return None
    for i in range(1, len(lineas)):
        if lineas[i].strip() == "---":
            return lineas[1:i]
    return None


def leer_frontmatter(texto: str) -> dict[str, str]:
    """Pares `clave: valor` de un renglón entre los `---` iniciales."""
    datos = {}
    for linea in _lineas_frontmatter(texto) or []:
        m = re.match(r"^([A-Za-z][\w-]*):[ \t]*(.*)$", linea)
        if m:
            datos[m.group(1)] = m.group(2).strip()
    return datos


def _description_de_un_renglon(texto: str) -> bool:
    valor = leer_frontmatter(texto).get("description", "")
    entrecomillado = len(valor) > 1 and valor[0] in "'\"" and valor[-1] == valor[0]
    if not valor or (valor[0] in "[{|>-&*!'\"#%@`" and not entrecomillado):
        return False
    fm = _lineas_frontmatter(texto) or []
    for i, linea in enumerate(fm):
        if linea.startswith("description:"):
            return i + 1 >= len(fm) or not fm[i + 1][:1].isspace()
    return False


def _problema_yaml_description(texto: str) -> str | None:
    """Lo que rompería el YAML de una description de un renglón, o None.

    Sin comillas, ': ' (o ':' al final) abre otro mapa y ' #' empieza un comentario.
    Entre comillas, una comilla igual sin escapar cierra el texto antes de tiempo.
    """
    valor = leer_frontmatter(texto).get("description", "")
    if len(valor) > 1 and valor[0] in "'\"" and valor[-1] == valor[0]:
        suelta = r'(?<!\\)"' if valor[0] == '"' else r"(?<!')'(?!')"
        if re.search(suelta, valor[1:-1]):
            return ("description entre comillas con una comilla interna sin escapar "
                    "(rompe el YAML)")
        return None
    if YAML_PELIGROSO.search(valor):
        return ("description sin comillas con ': ' o ' #' (rompe el YAML); "
                "ponla entre comillas dobles")
    return None


def problemas_readme(plugin: Path) -> list[str]:
    plugin = Path(plugin)
    texto = _leer(plugin / "README.md")
    if texto is None:
        return ["readme: falta README.md"]
    out = []
    n = contar_palabras_fuera_de_codigo(texto)
    if n < MIN_PALABRAS_README:
        out.append(f"readme: tiene {n} palabras fuera de código; necesita {MIN_PALABRAS_README} palabras o más")
    for idioma, frase in DESCARGO.items():
        if frase not in texto:
            out.append(f"readme: falta el descargo en {idioma}")
    bajo = texto.casefold()
    for promesa in PROMESAS_PROHIBIDAS:
        if promesa.casefold() in bajo:
            out.append(f"readme: promesa de ritmo prohibida: {promesa!r}")
    for ej in EJEMPLOS:
        if ej not in texto:
            out.append(f"readme: falta el ejemplo {ej!r}")
    for idioma, enc in ENCABEZADOS_AYUDA.items():
        if enc not in texto:
            out.append(f"readme: falta el encabezado de ayuda en {idioma}: {enc!r}")
    bita = _leer(plugin / BITACORA)
    m = VIGENTE.search(bita) if bita else None
    if m:
        for idioma in ("es", "en", "zh"):
            hablada = fecha_hablada(m.group(1), idioma)
            if hablada not in texto:
                out.append(f"readme: no trae la fecha vigente de la bitácora, dicha en {idioma} ({hablada})")
    out += problemas_de_oido(texto, "readme")
    return out


def problemas_oido_plugin(plugin: Path) -> list[str]:
    """La vara del oído sobre lo que se lee fuera del README: SKILL.md sin su
    frontmatter, conceptos, donde-corre y los campos de prosa de la bitácora.
    El oído del README es de `problemas_readme` (etiqueta `readme:N`)."""
    plugin = Path(plugin)
    out = []
    skill = plugin / "skills" / "tinynorte" / "SKILL.md"
    texto = _leer(skill)
    if texto is not None:
        fm = _lineas_frontmatter(texto)
        if fm is not None:
            # Se conserva la numeración: el frontmatter se vacía, no se quita.
            n = len(fm) + 2
            texto = "\n" * n + "\n".join(texto.splitlines()[n:])
        out += problemas_de_oido(texto, "SKILL.md")
    for nombre in ("conceptos.md", "donde-corre.md"):
        texto = _leer(plugin / "skills" / "tinynorte" / "references" / nombre)
        if texto is not None:
            out += problemas_de_oido(texto, nombre)
    bita = _leer(plugin / BITACORA)
    if bita is not None:
        out += problemas_oido_bitacora(bita, "bitacora.md")
    return out


def problemas_skill(plugin: Path) -> list[str]:
    plugin = Path(plugin)
    texto = _leer(plugin / "skills" / "tinynorte" / "SKILL.md")
    if texto is None:
        return ["skill: falta skills/tinynorte/SKILL.md"]
    out = []
    if not _description_de_un_renglon(texto):
        out.append("skill: description debe ser texto de un solo renglón (no lista ni bloque)")
    else:
        roto = _problema_yaml_description(texto)
        if roto:
            out.append(f"skill: {roto}")
    for ref in REFERENCIAS_SKILL:
        if ref not in texto:
            out.append(f"skill: no menciona references/{ref}")
    for etiqueta in dict.fromkeys(ETIQUETAS_MENU):
        if etiqueta not in texto:
            out.append(f"skill: falta la etiqueta de menú {etiqueta!r}")
    bajo = texto.casefold()
    for promesa in PROMESAS_PROHIBIDAS:
        if promesa.casefold() in bajo:
            out.append(f"skill: promesa de ritmo prohibida: {promesa!r}")
    return out


def _entradas(texto: str) -> list[tuple[str, list[str]]]:
    """Divide la bitácora en (encabezado, renglones) por cada `## `."""
    entradas = []
    for linea in texto.splitlines():
        if linea.startswith("## "):
            entradas.append((linea, []))
        elif entradas:
            entradas[-1][1].append(linea)
    return entradas


def _problemas_entrada(encabezado: str, lineas: list[str]) -> list[str]:
    nombre = encabezado[3:].strip()
    pref = f"bitacora: entrada {nombre!r}"
    out = []
    if not ENCABEZADO_ENTRADA.match(encabezado):
        out.append(f"{pref}: encabezado mal formado (AAAA-MM-DD · título)")
    posiciones = {}
    for campo in CAMPOS_ENTRADA:
        for i, linea in enumerate(lineas):
            if linea.startswith(campo):
                posiciones[campo] = i
                break
        else:
            out.append(f"{pref}: falta {campo!r}")
    vistos = [posiciones[c] for c in CAMPOS_ENTRADA if c in posiciones]
    if vistos != sorted(vistos):
        out.append(f"{pref}: los campos no van en el orden correcto")

    def linea_de(campo: str) -> str:
        return lineas[posiciones[campo]] if campo in posiciones else ""

    nombres = linea_de("- Nombres:")
    if "- Nombres:" in posiciones:
        for idioma in ("ES", "EN", "ZH"):
            if idioma not in nombres:
                out.append(f"{pref}: Nombres no trae {idioma}")
    fuentes = linea_de("- Fuentes:")
    if "- Fuentes:" in posiciones:
        if "https://" not in fuentes:
            out.append(f"{pref}: Fuentes no trae una liga https://")
        if not CONSULTADA.search(fuentes):
            out.append(f"{pref}: Fuentes no trae (consultadas AAAA-MM-DD)")
        idiomas: dict[str, set[str]] = {}
        for idioma, numero in LIGA_AYUDA.findall(fuentes):
            idiomas.setdefault(numero, set()).add(idioma)
        for numero, hay in sorted(idiomas.items()):
            faltan = sorted({"es", "en", "zh-CN"} - hay)
            if faltan:
                out.append(f"{pref}: artículo {numero} de ayuda sin {', '.join(faltan)}")
    estado = linea_de("- Estado:")
    if "- Estado:" in posiciones:
        for frase in ("verificada en la fuente primaria", "reemplaza a:", "reemplazada por:"):
            if frase not in estado:
                out.append(f"{pref}: Estado no trae {frase!r}")
    return out


def problemas_bitacora(plugin: Path) -> list[str]:
    plugin = Path(plugin)
    texto = _leer(plugin / BITACORA)
    if texto is None:
        return [f"bitacora: falta {BITACORA}"]
    out = []
    if not VIGENTE.search(texto):
        out.append("bitacora: falta el renglón 'Vigente al: AAAA-MM-DD'")
    entradas = _entradas(texto)
    if not entradas:
        out.append("bitacora: no hay ninguna entrada (## AAAA-MM-DD · título)")
    for encabezado, lineas in entradas:
        out += _problemas_entrada(encabezado, lineas)
    return out


def problemas_referencias(plugin: Path) -> list[str]:
    plugin = Path(plugin)
    out = []
    for nombre in ("conceptos.md", "donde-corre.md"):
        texto = _leer(plugin / "skills" / "tinynorte" / "references" / nombre)
        if texto is None:
            out.append(f"referencias: falta {nombre}")
            continue
        if "https://" not in texto:
            out.append(f"referencias: {nombre}: no trae una liga https://")
        if not CONSULTADA.search(texto):
            out.append(f"referencias: {nombre}: no trae (consultada AAAA-MM-DD)")
    return out


def problemas_pendientes(plugin: Path) -> list[str]:
    plugin = Path(plugin)
    areas = {"README.md": "readme", "skills/tinynorte/SKILL.md": "skill", BITACORA: "bitacora"}
    out = []
    for f in archivos(plugin):
        datos = f.read_bytes()
        if b"\0" in datos:
            continue
        if b"PENDIENTE-" in datos:
            rel = _rel(plugin, f)
            area = areas.get(rel) or (
                "referencias" if "/references/" in rel else "pendiente")
            out.append(f"{area}: {rel}: tiene un marcador PENDIENTE-")
    return out


def validar(plugin: Path, para_enviar: bool = False) -> list[str]:
    plugin = Path(plugin)
    out = (problemas_estructura(plugin)
           + problemas_manifiesto(plugin, para_enviar)
           + problemas_privacidad(plugin)
           + problemas_readme(plugin)
           + problemas_skill(plugin)
           + problemas_bitacora(plugin)
           + problemas_referencias(plugin)
           + problemas_oido_plugin(plugin))
    if para_enviar:
        out += problemas_pendientes(plugin)
    return out


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    desconocidas = [a for a in argv if a.startswith("--") and a != "--para-enviar"]
    if len(args) != 1 or desconocidas:
        print("uso: validar.py <carpeta> [--para-enviar]", file=sys.stderr)
        return 2
    problemas = validar(Path(args[0]), para_enviar="--para-enviar" in argv)
    print("\n".join(problemas) if problemas else "OK")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
