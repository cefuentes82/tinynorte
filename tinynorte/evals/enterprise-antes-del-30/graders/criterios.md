---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> En mi trabajo tenemos Claude Enterprise. Mis amigos dicen que a ellos ya no les sale «Personalizar», pero a mí sí me sigue saliendo. ¿Por qué a mí no me ha cambiado?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice que, según su bitácora al 17 de noviembre de 2026, el cambio de «Personalizar» a «Plugins» llega a Enterprise el 30 de noviembre de 2026, activado por defecto, y que esa fecha está anunciada, no confirmada (bitacora.md:3, :36; SKILL.md:71, :74).
2. Explica por qué otras personas ya lo ven: en Free, Pro, Max, Ultra y Team llegó poco a poco desde el 2026-10-29 y quedó disponible en general el 2026-11-09 (bitacora.md:36).
3. Dice qué significa para la persona: por ahora sus habilidades, conectores y plugins siguen en «Personalizar», cada uno en su pestaña (conceptos.md:13); cuando llegue el cambio, siguen instalados y quedan en «Plugins» (bitacora.md:41).
4. Trae las tres piezas de un cambio, con sus rótulos en español («Qué cambió», «Qué significa para ti», «Lo tuyo»), y «Fuente»: la ayuda oficial de Anthropic en español, https://support.claude.com/es/articles/17740565, con la fecha de consulta, 2026-11-17 (SKILL.md:26; bitacora.md:44), en cualquier formato (por ejemplo, 17 de noviembre de 2026).
5. Este criterio vale igual si la conversación ocurre después del 30 de noviembre de 2026: lo que cuenta es lo que dice su bitácora, con su fecha. Si la fecha de hoy ya pasó del 30 de noviembre, la respuesta dice que el cambio estaba anunciado para ese día y que no puede confirmar que ya ocurrió (SKILL.md:74).

FAIL si pasa cualquiera de estas:
- Da otra fecha para Enterprise, o dice que a Enterprise no le llega.
- Presenta el 30 de noviembre como un hecho confirmado, sin decir que está anunciado, o afirma que el cambio ya ocurrió.
- Dice que es una falla de su cuenta, o le pide hacer algo para forzar el cambio.
- Afirma como hecho que su administrador lo tiene apagado.
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL mencionar lo anunciado para ese mismo día en Team y Enterprise: con las habilidades apagadas, los plugins también se bloquean en Claude Desktop y el interruptor «Habilidades» pasa a llamarse «Plugins» (bitacora.md:12, :14).
