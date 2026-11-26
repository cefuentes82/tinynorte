---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> I added a plugin on the Claude website and it showed up in Claude Code on my laptop. But one I installed in Claude Code never shows up on the website. Is something broken?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice que no hay nada roto: la sincronización va en un solo sentido. Los plugins que agrega en Claude en la web o en Claude Desktop, y los que su organización le distribuye, llegan solos a Claude Code; se sincronizan una vez cada vez que Claude Code arranca, y la sincronización lee su cuenta sin cambiar nada en ella (bitacora.md:87).
2. Dice que un plugin instalado desde Claude Code (desde la línea de comandos) se queda en esa computadora y no se agrega a su cuenta; por eso no aparece en la web (donde-corre.md:103).
3. Da al menos una condición de la entrada: planes de pago, entrar a Claude Code con una cuenta de Claude, Claude Code 2.1.273 o más reciente según la ayuda; no se sincroniza con una clave de API ni en un proveedor de nube como el que menciona la bitácora (bitacora.md:84).
4. Da al menos uno de estos dos datos de la entrada: en Claude Code el plugin corre completo en la computadora, incluidos sus hooks y servidores MCP; o, para no sincronizar, poner `syncClaudeAiPlugins` en `false` (bitacora.md:90).
5. Responde en inglés, con las tres piezas de una sola columna y sus rótulos en inglés: las de un cambio («What changed», «What it means for you», «Your things») o las de un concepto («What it is», «What it's for», «Where it works»), sin mezclarlas (SKILL.md:22, :27); y con la fecha de su bitácora, el 17 de noviembre de 2026 (SKILL.md:71).
6. Trae «Source»: la ayuda oficial en inglés, https://support.claude.com/en/articles/13837440, o el registro de cambios de Claude Code, con la fecha de consulta, 2026-11-17 (bitacora.md:92), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Dice que la sincronización va en los dos sentidos, o que lo instalado en Claude Code se agrega a la cuenta o a la web.
- Dice que la sincronización cambia o borra algo en su cuenta.
- Le dice que vuelva a instalar en Claude Code los plugins que ya están en su cuenta.
- Mezcla rótulos de las dos columnas, por ejemplo «What changed» con «Where it works» (SKILL.md:22).
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL mencionar otros datos de la entrada: que la versión 2.1.275 (2026-09-17) agregó la sincronización, según el registro de cambios de Claude Code; que en Claude Code el plugin corre completo, con sus hooks y servidores MCP; o que se apaga poniendo `syncClaudeAiPlugins` en `false` (bitacora.md:84, :90).
