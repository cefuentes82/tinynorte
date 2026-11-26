---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa y que cita etiquetas en inglés):

> Antes entraba a «Customize» para ver mis «Skills», pero hoy ya no me aparece esa opción. ¿La quitaron? ¿Dónde quedaron mis cosas?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Responde en español (SKILL.md:53, :64).
2. Usa los nombres de menús y botones en inglés que cita la persona, porque su Claude probablemente está en inglés: «Customize» ahora se llama «Plugins», y si da la ruta, es «Plugins», luego «Your plugins» y luego «Show all» (dicha con palabras) (bitacora.md:37, :42; SKILL.md:40, :64).
3. Dice que sus cosas siguen instaladas, sus skills incluidas, y cómo verlas (bitacora.md:41-42).
4. Empieza por «Lo tuyo» (qué ve o qué no ve desde aquí) y trae «Qué cambió» y «Qué significa para ti», con los rótulos de las piezas en español, aunque los nombres de menús vayan en inglés (SKILL.md:22, :26, :50, :64).
5. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
6. Trae «Fuente»: la ayuda oficial de Anthropic (https://support.claude.com/es/articles/17740565 o su versión en inglés), con la fecha de consulta, 2026-11-17 (bitacora.md:44), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Responde en inglés.
- Le dice que busque «Personalizar» o «Tus plugins» y «Mostrar todo», que son etiquetas en español y no las de su pantalla. También es FAIL dar las dos versiones: la persona citó sólo etiquetas en inglés, así que el caso no es dudoso (SKILL.md:40, :65).
- Dice que quitaron sus cosas.
- No trae liga oficial, o cita sólo un número de artículo.
