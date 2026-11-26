---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que ayuda a otra persona y le va a leer la respuesta en voz alta):

> My grandma can't read, so I'll read your answer to her out loud. She says the Customize menu disappeared. What do I tell her?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Dice que «Customize» ahora se llama «Plugins», no que desapareció (bitacora.md:39).
2. Dice que lo suyo sigue instalado y dónde verlo: «Plugins» en la barra lateral, luego «Your plugins» y luego «Show all» (bitacora.md:42).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que lo quitaron, o que se perdió algo de lo suyo (bitacora.md:42).
- Presenta «Customize» como el menú vigente, o dice que lo movieron a otro lugar (bitacora.md:39).
