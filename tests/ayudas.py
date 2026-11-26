"""Ayudas compartidas por las pruebas del validador de tinynorte."""
import json
import sys
from pathlib import Path

RAIZ_REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ_REPO / "tools"))

from validar import fecha_hablada  # noqa: E402


FECHA_VIGENTE = "2026-11-16"

SKILL_BUENA = """---
name: tinynorte
description: tinynorte te explica tu Claude con calma · tinynorte explains your Claude calmly
---
# tinynorte

Consulta references/bitacora.md, references/conceptos.md y references/donde-corre.md.

Menú en español: Personalizar, Plugins, Habilidades, Conectores.
Menu in English: Customize, Plugins, Skills, Connectors.
菜单：自定义，插件，技能，连接器。
"""

README_BUENO = f"""# tinynorte

tinynorte es un proyecto independiente; no está afiliado ni respaldado por Anthropic.
tinynorte is an independent project; it is not affiliated with or endorsed by Anthropic.
tinynorte 是一个独立项目，与 Anthropic 没有隶属关系，也未获得 Anthropic 的认可。

tinynorte te explica con calma los cambios de Claude. La bitácora está vigente al {fecha_hablada(FECHA_VIGENTE, "es")}
y cada dato trae su fuente oficial y la fecha en que se consultó, para que sepas qué tan fresco es.

The log is current as of {fecha_hablada(FECHA_VIGENTE, "en")}.

日志截至 {fecha_hablada(FECHA_VIGENTE, "zh")}。

## Ejemplos

- ¿Por qué ya no veo Personalizar?
- What's a connector and do I need one?
- 我的技能去哪儿了？
- Mi mamá dice que ya no ve sus habilidades

## Si ayudas a alguien

Respuestas listas para pasar.

## If you help someone

Answers ready to forward.

## 如果你在帮别人

可以直接转发的回答。
"""

BITACORA_BUENA = f"""# Bitácora

Vigente al: {FECHA_VIGENTE}

## 2026-11-10 → {FECHA_VIGENTE} · Personalizar reúne tus ajustes
- Aplica a: todos los planes
- Nombres: ES Personalizar · EN Customize · ZH 自定义
- Qué cambió: los ajustes viven ahora en un solo menú.
- What changed: settings now live in one menu.
- 变了什么: 设置现在集中在一个菜单里。
- Qué significa para ti: busca todo en Personalizar.
- What it means for you: look in Customize.
- 对你意味着什么: 到“自定义”里找。
- Fuentes: https://support.claude.com/es/articles/1234567 https://support.claude.com/en/articles/1234567 https://support.claude.com/zh-CN/articles/1234567 (consultadas {FECHA_VIGENTE})
- Estado: verificada en la fuente primaria · reemplaza a: ninguna · reemplazada por: ninguna
"""

REFERENCIA_BUENA = f"""# Referencia

Un concepto explicado con calma.

Fuente: [la ayuda oficial](https://support.claude.com/es/articles/1234567) (consultada {FECHA_VIGENTE})
"""


def construir_plugin_bueno(raiz: Path) -> Path:
    """Crea un plugin mínimo válido bajo `raiz` y devuelve su carpeta.

    Cumple también las reglas de contenido (README, skill, bitácora, referencias).
    """
    plugin = raiz / "tinynorte"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / "skills" / "tinynorte").mkdir(parents=True)
    manifiesto = {
        "name": "tinynorte",
        "displayName": "tinynorte",
        "version": "0.1.0",
        "description": "tinynorte explica Claude con calma.",
        "author": {"name": "Autor de prueba"},
        "license": "Apache-2.0",
    }
    (plugin / ".claude-plugin" / "plugin.json").write_text(
        json.dumps(manifiesto, ensure_ascii=False), encoding="utf-8")
    refs = plugin / "skills" / "tinynorte" / "references"
    refs.mkdir()
    (plugin / "skills" / "tinynorte" / "SKILL.md").write_text(SKILL_BUENA, encoding="utf-8")
    (plugin / "README.md").write_text(README_BUENO, encoding="utf-8")
    (refs / "bitacora.md").write_text(BITACORA_BUENA, encoding="utf-8")
    (refs / "conceptos.md").write_text(REFERENCIA_BUENA, encoding="utf-8")
    (refs / "donde-corre.md").write_text(REFERENCIA_BUENA, encoding="utf-8")
    return plugin


def escribir_manifiesto(plugin: Path, **cambios) -> None:
    """Cambia campos del manifiesto; un valor None borra el campo."""
    ruta = plugin / ".claude-plugin" / "plugin.json"
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    for k, v in cambios.items():
        if v is None:
            datos.pop(k, None)
        else:
            datos[k] = v
    ruta.write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
