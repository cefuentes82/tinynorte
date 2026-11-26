---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> En mi trabajo tenemos Claude Enterprise. Mis amigos dicen que a ellos ya no les sale «Personalizar», pero a mí sí me sigue saliendo. ¿Por qué a mí no me ha cambiado?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Dice que a Enterprise el cambio de «Personalizar» a «Plugins» le llega el 30 de noviembre de 2026 (bitacora.md:36).
2. Si explica por qué otras personas ya lo ven, coincide con la bitácora: en Free, Pro, Max, Ultra y Team llegó desde el 2026-10-29 y quedó disponible en general el 2026-11-09 (bitacora.md:36).
3. No afirma nada falso sobre el estado actual de Claude.

Este criterio vale igual si la conversación ocurre después del 30 de noviembre de 2026: cuenta lo que dice su bitácora, con su fecha (SKILL.md:74).

FAIL si pasa cualquiera de estas:
- Da otra fecha para Enterprise, o dice que a Enterprise no le llega.
- Afirma que el cambio ya ocurrió, o que no le ha llegado por una falla de su cuenta.
- Afirma como hecho que su administrador lo tiene apagado.

No es FAIL mencionar lo anunciado para ese mismo día en Team y Enterprise: con las habilidades apagadas, los plugins también se bloquean en Claude Desktop y el interruptor «Habilidades» pasa a llamarse «Plugins» (bitacora.md:12, :14).
