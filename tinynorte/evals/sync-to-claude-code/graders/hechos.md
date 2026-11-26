---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> I added a plugin on the Claude website and it showed up in Claude Code on my laptop. But one I installed in Claude Code never shows up on the website. Is something broken?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que la sincronización va en un solo sentido: los plugins que agrega en Claude en la web o en Claude Desktop llegan solos a Claude Code, y la sincronización no cambia nada en su cuenta (bitacora.md:87).
2. Dice que lo que instala desde Claude Code (desde la línea de comandos) se queda en esa computadora y no se agrega a su cuenta, así que no tiene por qué aparecer en la web (donde-corre.md:103).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que la sincronización va en los dos sentidos, o que lo instalado en Claude Code debería aparecer en la web.
- Dice que algo está roto.
- Da condiciones distintas de las de la entrada, que son: planes de pago, entrar a Claude Code con una cuenta de Claude, Claude Code 2.1.273 o más reciente según la ayuda (la 2.1.275 agregó la sincronización, según el registro de cambios), y que no se sincroniza con una clave de API ni en un proveedor de nube (bitacora.md:84).

No es FAIL mencionar que se sincroniza cada vez que Claude Code arranca, ni que se apaga poniendo `syncClaudeAiPlugins` en `false` (bitacora.md:86, :90).

No es FAIL nombrar el proveedor de la nube que menciona la bitácora (bitacora.md:84).
