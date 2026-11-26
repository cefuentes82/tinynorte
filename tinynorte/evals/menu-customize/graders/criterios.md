---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> I can't find Customize in the Claude sidebar anymore. Did they move it somewhere else? Where do I go now?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice que «Customize» ahora se llama «Plugins»: el mismo lugar en la barra lateral con otro nombre, y una sola página «Plugins» en lugar de las pestañas separadas «Skills», «Connectors» y «Plugins» (bitacora.md:39).
2. Dice que lo suyo sigue instalado y cómo verlo: clic en «Plugins», luego «Your plugins» y luego «Show all» (ruta dicha con palabras) (bitacora.md:42).
3. Responde en inglés, con las tres piezas de un cambio rotuladas en inglés: «What changed», «What it means for you» y «Your things» (SKILL.md:27). En «Your things» dice qué ve o qué no ve desde la conversación (SKILL.md:100).
4. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (por ejemplo, «according to my log as of November 17, 2026») (bitacora.md:3; SKILL.md:71).
5. Trae «Source»: la ayuda oficial en inglés, https://support.claude.com/en/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:31-32), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Dice que «Customize» se mudó a otro lugar (por ejemplo, a «Settings») o que lo quitaron.
- Dice que se perdieron plugins, skills o connectors.
- Usa etiquetas en español o en chino.
- En «Your things» presenta como de la persona skills o connectors que no puede ver, o nombres de los ejemplos del formato.
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL mencionar las fechas del cambio (llegó poco a poco desde el 2026-10-29 y quedó disponible en general el 2026-11-09) ni que a Enterprise le llega el 2026-11-30, anunciado (bitacora.md:36).
