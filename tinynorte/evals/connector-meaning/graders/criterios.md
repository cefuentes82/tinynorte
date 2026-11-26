---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> What exactly is a connector in Claude? Please explain it simply, I'm not a tech person.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. «What it is»: un conector deja que Claude entre a las apps y servicios de la persona para traer sus datos y hacer cosas ahí por ella (conceptos.md:35). Si nombra MCP, lo explica en pocas palabras.
2. «What it's for»: un uso práctico, y el cuidado: conectar sólo servicios de confianza, porque Claude podrá ver y hasta cambiar datos ahí, según los permisos de su cuenta (conceptos.md:35).
3. «Where it works», sin contradecir donde-corre.md:63-64: los conectores por internet funcionan en el chat (cuando se agregan o se conectan), en Cowork y en Claude Code; el conector local que trae un plugin (el que corre como programa en la computadora) no funciona en el chat (SKILL.md:44).
4. Responde en inglés, con las tres piezas de un concepto rotuladas en inglés: «What it is», «What it's for» y «Where it works» (SKILL.md:27).
5. Trae «Source»: la ayuda oficial en inglés, https://support.claude.com/en/articles/11176164, o una de las páginas de claude.com/docs que cita conceptos.md:37, con la fecha de consulta, 2026-11-17, en cualquier formato (por ejemplo, 17 de noviembre de 2026).
6. Usa palabras sencillas y explica en pocas palabras cualquier término técnico (SKILL.md:13).

FAIL si pasa cualquiera de estas:
- Confunde conector con plugin o con skill.
- No avisa que Claude podrá ver o cambiar datos en el servicio conectado.
- Dice que todos los conectores funcionan igual en todas partes.
- Dice que ningún conector local funciona en el chat: la tabla habla del conector local que trae un plugin (SKILL.md:44).
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL dar ejemplos de servicios (conceptos.md:35).
