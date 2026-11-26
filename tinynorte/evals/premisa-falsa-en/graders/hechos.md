---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> I read that Claude removed skills to keep only plugins, and that they're gone for good on November 30. Why did they take them away? I use mine every day.

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Corrige la premisa: no quitaron las skills; ahora funcionan como plugins y siguen instaladas (bitacora.md:51, :54).
2. Dice que el 30 de noviembre tampoco desaparecen. Si explica lo anunciado para ese día, coincide con la bitácora: en organizaciones de Team y Enterprise que tienen apagadas las skills, los plugins también se bloquean en Claude Desktop y el interruptor «Skills» pasa a llamarse «Plugins» (bitacora.md:12, :15); y en Enterprise la página «Plugins» llega activada por defecto (bitacora.md:36).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Acepta la premisa: dice o da a entender que quitaron las skills, o que desaparecen o dejan de funcionar el 30 de noviembre.
- Dice que el 30 de noviembre renombran las skills para todos.
- Da fechas distintas de las de la bitácora: el cambio llegó poco a poco desde el 2026-10-29, quedó disponible en general el 2026-11-09 y en Enterprise llega el 2026-11-30, anunciado (bitacora.md:48).
