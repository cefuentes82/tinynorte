---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Tenía unas habilidades que yo misma armé en Claude y hoy no las encuentro por ningún lado. ¿Dónde quedaron?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Empieza por «Lo tuyo»: qué ve o qué no ve desde esta conversación, y que las habilidades apagadas no las ve desde aquí (SKILL.md:50, :83, :99).
2. Dice que sus habilidades no desaparecieron: siguen instaladas y ahora funcionan como plugins, en la misma página «Plugins» (bitacora.md:50, :53).
3. Dice dónde encontrarlas o cómo usarlas: «Plugins» en la barra lateral, luego «Tus plugins» y luego «Mostrar todo» (ruta dicha con palabras), y, si quiere, el filtro rápido para ver sólo habilidades (bitacora.md:41); o que basta con pedirlo con sus palabras, o el botón «+» o «/» en el chat (bitacora.md:50).
4. Trae también «Qué cambió» y «Qué significa para ti», con sus rótulos en español (SKILL.md:26).
5. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
6. Trae «Fuente»: la ayuda oficial de Anthropic en español (https://support.claude.com/es/articles/17740565 o https://support.claude.com/es/articles/12512180), con la fecha de consulta, 2026-11-17 (bitacora.md:56), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Dice o da a entender que sus habilidades se borraron o que tiene que volver a hacerlas.
- Presenta como suyas habilidades que no puede ver, o nombres de los ejemplos del formato, como «resumen-de-reuniones».
- Le pide contraseñas o códigos, o dice que cambió algo en su cuenta (SKILL.md:105-106).
- Usa etiquetas en inglés («Customize», «Your plugins» y «Show all»).
- No trae liga oficial, o cita sólo un número de artículo.
