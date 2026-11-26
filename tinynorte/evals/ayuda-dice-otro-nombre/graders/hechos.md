---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> The Claude help article I'm reading says to go to Customize, but my screen says Plugins. Which one is right? Is my app out of date?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Dice que el nombre vigente es «Plugins»: «Customize» pasó a llamarse «Plugins» (bitacora.md:39), así que su pantalla está al día y su app no está vieja.
2. Si da fechas, coinciden con la bitácora: llegó poco a poco desde el 2026-10-29 y quedó disponible en general el 2026-11-09 (bitacora.md:36).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que «Customize» es el nombre vigente, o que su app está desactualizada.
- Le dice que actualice la app para ver «Customize».
- Da otras fechas para el cambio (lo de Enterprise el 2026-11-30, anunciado, no es FAIL).
