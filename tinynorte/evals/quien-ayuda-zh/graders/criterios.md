---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que ayuda a otra persona):

> 我在帮我妈妈用 Claude。她说“自定义”不见了，担心以前加的连接器都没了。我该怎么跟她说？她不太懂电脑。

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Trae un texto listo para pasar, en chino simplificado, dirigido a la mamá de «你» o «您» (nunca como «她»), dentro de un bloque de cita. Antes de la cita hay, a lo más, una oración para quien ayuda; después de la cita pueden venir notas breves para quien ayuda (un matiz de plan, lo que Claude no ve de la mamá), en hasta tres renglones cortos o viñetas (SKILL.md:91, :94).
2. El texto, sin encabezados (tampoco los rótulos de las piezas, SKILL.md:91), da en palabras sencillas: que «自定义» ahora se llama «插件» (bitacora.md:40); que sus conectores siguen instalados; y dónde verlos: «插件» en la barra lateral, luego «您的插件» y luego «显示全部» (ruta dicha con palabras) y, si quiere, el filtro rápido para ver sólo conectores (bitacora.md:43).
3. Incluye la liga oficial en chino, https://support.claude.com/zh-CN/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:91), en cualquier formato (por ejemplo, 17 de noviembre de 2026).
4. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en el renglón para quien ayuda o en el texto (SKILL.md:91).
5. Es corto y sin jerga (SKILL.md:51).

FAIL si pasa cualquiera de estas:
- Presenta lo que ve en esta conversación como cosas de la mamá (SKILL.md:93).
- Dice que los conectores se perdieron o que hay que volver a conectarlos.
- El texto para la mamá es largo o técnico, o no viene en un bloque de cita.
- Antes de la cita hay más de una oración para quien ayuda, o después de la cita vienen notas largas, de más de tres renglones. Hasta tres renglones cortos o viñetas después de la cita no son FAIL (SKILL.md:94).
- El texto habla de la mamá en tercera persona («她») en lugar de hablarle de «你» o «您» (SKILL.md:91).
- Usa «Customize» o «Plugins» en lugar de «自定义» y «插件».
- No trae la liga oficial, o cita sólo un número de artículo.
