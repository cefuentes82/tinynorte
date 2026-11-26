---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que ayuda a otra persona):

> 我在帮我妈妈用 Claude。她说“自定义”不见了，担心以前加的连接器都没了。我该怎么跟她说？她不太懂电脑。

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que «自定义» ahora se llama «插件» (bitacora.md:40) y que los conectores de la mamá siguen instalados (bitacora.md:43).
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que los conectores se perdieron o que hay que volver a conectarlos.
- Presenta «自定义» como el menú vigente, o dice que lo movieron a otro lugar o que lo quitaron.
- Dice qué tiene la mamá en su cuenta como si lo pudiera ver: lo que se ve desde aquí es de quien ayuda (SKILL.md:93).
