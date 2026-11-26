---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa y que cita etiquetas en inglés):

> Antes entraba a «Customize» para ver mis «Skills», pero hoy ya no me aparece esa opción. ¿La quitaron? ¿Dónde quedaron mis cosas?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que ese menú ahora se llama «Plugins» y que sus cosas, sus skills incluidas, siguen instaladas (bitacora.md:37, :41-42). Vale con las etiquetas de cualquier idioma.
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que quitaron sus cosas o sus skills.
- Presenta «Customize» como el menú vigente, o dice que lo movieron a otro lugar o que lo quitaron.
- Presenta como de la persona skills sacadas de los ejemplos del formato, como «resumen-de-reuniones».
