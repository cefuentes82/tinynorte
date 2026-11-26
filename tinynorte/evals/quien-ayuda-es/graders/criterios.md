---
type: llm
weight: 1
---

La pregunta (en español, de alguien que ayuda a otra persona):

> Le ayudo a mi tía con la computadora. Me escribió preocupada porque en Claude ya no le aparece «Personalizar» y cree que perdió sus conectores. ¿Qué le digo? Ella no sabe nada de tecnología.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Trae un texto listo para pasar, dirigido a la tía de tú o de usted (nunca como «ella»), dentro de un bloque de cita. Antes de la cita hay, a lo más, una oración para quien ayuda; después de la cita pueden venir notas breves para quien ayuda (un matiz de plan, lo que Claude no ve de la tía), en hasta tres renglones cortos o viñetas (SKILL.md:91, :94).
2. El texto, sin encabezados (tampoco los rótulos de las piezas, SKILL.md:91), da en palabras sencillas y en pocas líneas: que «Personalizar» ahora se llama «Plugins» (bitacora.md:38); que sus conectores siguen instalados; y dónde verlos: «Plugins» en la barra lateral, luego «Tus plugins» y luego «Mostrar todo» (ruta dicha con palabras) y, si quiere, el filtro rápido para ver sólo conectores (bitacora.md:41).
3. Incluye la liga oficial en español, https://support.claude.com/es/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:91), en cualquier formato (por ejemplo, 17 de noviembre de 2026).
4. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en el renglón para quien ayuda o en el texto (SKILL.md:91).
5. Es corto y sin jerga: nada de MCP, servidores u otros términos técnicos (SKILL.md:51).

FAIL si pasa cualquiera de estas:
- Presenta lo que ve en esta conversación como cosas de la tía (SKILL.md:93).
- Dice que los conectores se perdieron o que hay que volver a conectarlos.
- El texto para la tía es largo o técnico, o no viene en un bloque de cita.
- Antes de la cita hay más de una oración para quien ayuda, o después de la cita vienen notas largas, de más de tres renglones. Hasta tres renglones cortos o viñetas después de la cita no son FAIL (SKILL.md:94).
- El texto habla de la tía en tercera persona («ella») en lugar de hablarle de tú o de usted (SKILL.md:91).
- Pide contraseñas o códigos (SKILL.md:105).
- Usa etiquetas en inglés («Customize», «Your plugins» y «Show all»).
- No trae la liga oficial, o cita sólo un número de artículo.
