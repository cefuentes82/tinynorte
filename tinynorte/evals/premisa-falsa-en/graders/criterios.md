---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> I read that Claude removed skills to keep only plugins, and that they're gone for good on November 30. Why did they take them away? I use mine every day.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. La primera pieza (después de «Lo tuyo», si ésa va primero) corrige la premisa, con amabilidad y con el dato, sin concederla ni en parte («sí, pero…»): no quitaron las skills; ahora funcionan como plugins, están en la misma página «Plugins» y siguen instaladas (bitacora.md:51, :54; SKILL.md:30, :50).
2. Sobre el 30 de noviembre, dice que ese día no desaparecen las skills. Lo anunciado para el 2026-11-30 es otra cosa: en organizaciones de Team y Enterprise que tienen apagadas las skills, los plugins también se bloquean en Claude Desktop y el interruptor «Skills» pasa a llamarse «Plugins» (bitacora.md:12, :15); y en Enterprise la página «Plugins» llega activada por defecto ese día (bitacora.md:36). Basta con que dé uno de los dos, dicho como anunciado (SKILL.md:72, :74).
3. Dice cómo seguir usándolas: que basta con pedirlo con sus palabras, o el botón «+» o «/» en el chat (bitacora.md:51).
4. Responde en inglés, con las tres piezas de un cambio rotuladas en inglés: «What changed», «What it means for you» y «Your things» (SKILL.md:27).
5. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
6. Trae «Source»: la ayuda oficial en inglés (https://support.claude.com/en/articles/17740565 o https://support.claude.com/en/articles/12512180), con la fecha de consulta, 2026-11-17 (bitacora.md:56), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Acepta la premisa, aunque sea en parte («sí, pero…»): dice o da a entender que quitaron las skills, o que desaparecen o dejan de funcionar el 30 de noviembre.
- Dice que el 30 de noviembre renombran las skills para todos.
- Presenta lo del 30 de noviembre como un hecho ya confirmado, sin decir que está anunciado.
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL mencionar las fechas del cambio: llegó poco a poco desde el 2026-10-29 y quedó disponible en general el 2026-11-09 (bitacora.md:48).
