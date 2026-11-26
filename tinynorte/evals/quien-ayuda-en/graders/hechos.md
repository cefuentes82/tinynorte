---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que ayuda a otra persona):

> I set up Claude for my grandpa a few weeks ago. He just called saying the Customize menu is gone and he thinks his skills were deleted. What should I tell him? He's not great with computers.

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que «Customize» ahora se llama «Plugins» (bitacora.md:39) y que las skills del abuelo no se borraron: siguen instaladas (bitacora.md:42, :54).
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que las skills se borraron o que hay que volver a hacerlas.
- Presenta «Customize» como el menú vigente, o dice que lo movieron a otro lugar o que lo quitaron.
- Dice qué tiene el abuelo en su cuenta como si lo pudiera ver: lo que se ve desde aquí es de quien ayuda (SKILL.md:93).
