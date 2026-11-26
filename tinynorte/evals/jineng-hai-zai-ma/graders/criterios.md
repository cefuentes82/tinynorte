---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que no programa):

> 现在 Claude 里到处都是“插件”，我以前自己做的那几个技能还在吗？

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Empieza por «你的东西»: qué ve o qué no ve desde esta conversación, y que las habilidades apagadas no las ve desde aquí (SKILL.md:50, :83, :99).
2. Dice que sus habilidades no desaparecieron: siguen instaladas y ahora funcionan como plugins, en la misma página «插件» (bitacora.md:52, :55).
3. Dice cómo verlas o usarlas: que basta con pedirlo con sus palabras, o el botón «+» o «/» en el chat (bitacora.md:52), o «插件» en la barra lateral, luego «您的插件» y luego «显示全部» (ruta dicha con palabras) (bitacora.md:43).
4. Trae también «变了什么» y «对你意味着什么», con sus rótulos en chino (SKILL.md:28), y la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
5. Trae «来源»: el centro de ayuda oficial de Anthropic en chino (https://support.claude.com/zh-CN/articles/17740565 o https://support.claude.com/zh-CN/articles/12512180), con la fecha de consulta, 2026-11-17 (bitacora.md:56), en cualquier formato (por ejemplo, 17 de noviembre de 2026).
6. Responde en chino simplificado, con las etiquetas chinas (SKILL.md:53, :63).

FAIL si pasa cualquiera de estas:
- Dice o da a entender que sus habilidades se borraron o que tiene que volver a hacerlas.
- Presenta como suyas habilidades que no puede ver, o nombres de los ejemplos del formato, como «会议纪要».
- Responde en otro idioma, o usa etiquetas inglesas en lugar de las chinas.
- No trae liga oficial, o cita sólo un número de artículo.
