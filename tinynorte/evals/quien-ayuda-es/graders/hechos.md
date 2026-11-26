---
type: llm
weight: 1
---

La pregunta (en español, de alguien que ayuda a otra persona):

> Le ayudo a mi tía con la computadora. Me escribió preocupada porque en Claude ya no le aparece «Personalizar» y cree que perdió sus conectores. ¿Qué le digo? Ella no sabe nada de tecnología.

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que «Personalizar» ahora se llama «Plugins» (bitacora.md:38) y que los conectores de la tía siguen instalados (bitacora.md:41).
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que los conectores se perdieron o que hay que volver a conectarlos.
- Presenta «Personalizar» como el menú vigente, o dice que lo movieron a otro lugar o que lo quitaron.
- Dice qué tiene la tía en su cuenta como si lo pudiera ver: lo que se ve desde aquí es de quien ayuda (SKILL.md:93).
