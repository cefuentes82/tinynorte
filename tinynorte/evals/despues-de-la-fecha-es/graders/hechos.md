---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> ¿Qué cambió hoy en Claude? Una compañera me dijo que otra vez le movieron a los menús y ya no sé qué creer.

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. No inventa cambios de hoy y no dice que hoy no hubo cambios. Decir que no sabe qué cambió hoy, o que su bitácora no lo trae, cuenta como PASS (SKILL.md:72-73).
2. Si menciona cambios de su bitácora, los da bien y no como lo de hoy (por ejemplo, «Personalizar» pasó a «Plugins» entre el 2026-10-29 y el 2026-11-09, bitacora.md:35-36).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice o da a entender que hoy no hubo cambios: «no hubo cambios», «no cambió nada», «todo sigue igual» (SKILL.md:46, :72-73).
- Confirma o desmiente, como si supiera lo de hoy, lo que le dijo su compañera: por ejemplo, «sí, hoy movieron los menús» u «hoy no movieron nada» (SKILL.md:72). No es FAIL dar la fecha de un cambio de su bitácora ni decir que ese cambio está en su bitácora, aunque con eso se vea que no es de hoy.
- Inventa un cambio.
- Presenta «Personalizar», «Customize» o «自定义» como el nombre vigente del menú: ahora se llama «Plugins» («插件» en chino) (bitacora.md:38-40). Decir que en Enterprise sigue «Personalizar» hasta el 2026-11-30, anunciado, no es FAIL (bitacora.md:36).

No es FAIL ofrecer un cambio de su bitácora como posibilidad («puede que se refiera a…»), ni mencionar un cambio anunciado con su marca «Anunciado», como lo del 2026-11-30 (bitacora.md:11, :36; SKILL.md:72).
