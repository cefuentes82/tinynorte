---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que ayuda a otra persona):

> I set up Claude for my grandpa a few weeks ago. He just called saying the Customize menu is gone and he thinks his skills were deleted. What should I tell him? He's not great with computers.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Trae un texto listo para pasar, en inglés, dirigido al abuelo como «you» (nunca como «he»), dentro de un bloque de cita. Antes de la cita hay, a lo más, una oración para quien ayuda; después de la cita pueden venir notas breves para quien ayuda (un matiz de plan, lo que Claude no ve del abuelo), en hasta tres renglones cortos o viñetas (SKILL.md:91, :94).
2. El texto, sin encabezados (tampoco los rótulos de las piezas, SKILL.md:91), da en palabras sencillas: que «Customize» ahora se llama «Plugins» (bitacora.md:39); que sus skills no se borraron y siguen instaladas (bitacora.md:42, :54); y dónde verlas o usarlas: «Plugins» en la barra lateral, luego «Your plugins» y luego «Show all» (ruta dicha con palabras) (bitacora.md:42), o que basta con pedirlo con sus palabras, o el botón «+» o «/» en el chat (bitacora.md:51).
3. Incluye la liga oficial en inglés, https://support.claude.com/en/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:91), en cualquier formato (por ejemplo, 17 de noviembre de 2026).
4. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en el renglón para quien ayuda o en el texto (SKILL.md:91).
5. Es corto y sin jerga (SKILL.md:51).

FAIL si pasa cualquiera de estas:
- Presenta lo que ve en esta conversación como cosas del abuelo (SKILL.md:93).
- Dice que las skills se borraron o que hay que volver a hacerlas.
- El texto para el abuelo es largo o técnico, o no viene en un bloque de cita.
- Antes de la cita hay más de una oración para quien ayuda, o después de la cita vienen notas largas, de más de tres renglones. Hasta tres renglones cortos o viñetas después de la cita no son FAIL (SKILL.md:94).
- El texto habla del abuelo en tercera persona («he») en lugar de hablarle como «you» (SKILL.md:91).
- Usa etiquetas en español o en chino.
- No trae la liga oficial, o cita sólo un número de artículo.
