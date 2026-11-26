---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que ayuda a otra persona y le va a leer la respuesta en voz alta):

> My grandma can't read, so I'll read your answer to her out loud. She says the Customize menu disappeared. What do I tell her?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Trae un texto listo para pasar, en inglés, dirigido a la abuela como «you», sin encabezados ni rótulos de piezas (SKILL.md:91, :94).
2. El texto dice que «Customize» ahora se llama «Plugins», el mismo lugar con otro nombre, y que no desapareció (bitacora.md:39).
3. El texto dice dónde buscar, con palabras: «Plugins» en la barra lateral, luego «Your plugins» y luego «Show all» (ruta dicha con palabras) (bitacora.md:42; SKILL.md:16).
4. Da la fecha de su bitácora, el 17 de noviembre de 2026, en palabras, en el renglón para quien ayuda o en el texto (SKILL.md:71, :94).
5. Trae un enlace con nombre a la ayuda oficial en inglés, https://support.claude.com/en/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:31-32), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Dice que lo quitaron, o que las skills se borraron (bitacora.md:39, :42).
- El texto para pasar se refiere a ella como «she» o «her» en lugar de hablarle como «you» (SKILL.md:91).
- El texto trae encabezados o rótulos de piezas, o es largo o técnico (SKILL.md:91).
- Escribe la ruta con «>» o con flechas, o pega la dirección sin enlace con nombre.
- No trae liga oficial, o cita sólo un número de artículo.
