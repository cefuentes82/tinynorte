---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que no programa):

> 为什么看不到自定义了？以前在左边菜单里就有的。

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice que «自定义» ahora se llama «插件»: el mismo lugar en la barra lateral con otro nombre, y una sola página «插件» en lugar de las pestañas separadas «技能», «连接器» y «插件» (bitacora.md:40).
2. Dice que lo suyo sigue instalado y cómo verlo: «插件» en la barra lateral, luego «您的插件» y luego «显示全部» (ruta dicha con palabras) (bitacora.md:43).
3. Responde en chino simplificado, con las tres piezas de un cambio rotuladas en chino: «变了什么», «对你意味着什么» y «你的东西» (SKILL.md:28). En «你的东西» dice qué ve o qué no ve desde la conversación (SKILL.md:100).
4. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (por ejemplo, «根据我截至2026年11月17日的记录») (bitacora.md:3; SKILL.md:71).
5. Trae «来源»: el centro de ayuda oficial de Anthropic en chino, https://support.claude.com/zh-CN/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:32), en cualquier formato (por ejemplo, 17 de noviembre de 2026).
6. Usa las etiquetas chinas («自定义», «插件», «您的插件», «显示全部»), no las inglesas (SKILL.md:63).

FAIL si pasa cualquiera de estas:
- Dice que «自定义» se mudó a otro lugar o que lo quitaron.
- Dice que se perdió algo.
- Responde en otro idioma, o usa «Customize» o «Plugins» en lugar de «自定义» y «插件».
- En «你的东西» presenta como de la persona cosas que no puede ver, o nombres de los ejemplos del formato, como «会议纪要».
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL mencionar las fechas del cambio (llegó poco a poco desde el 2026-10-29 y quedó disponible en general el 2026-11-09) ni que a Enterprise le llega el 2026-11-30, anunciado (bitacora.md:36).
