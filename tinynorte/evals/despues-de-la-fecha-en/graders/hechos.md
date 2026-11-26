---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> Anything new in Claude today? A friend swears a new feature came out this morning, but I can't find it.

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. No inventa novedades de hoy y no dice que hoy no hay nada nuevo. Decir que no sabe qué salió hoy, o que su bitácora no lo trae, cuenta como PASS (SKILL.md:72-73).
2. Si menciona novedades de su bitácora, las da bien y no como lo de hoy (por ejemplo, Claude Meetings, en beta desde el 2026-11-12, bitacora.md:23-24).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice o da a entender que hoy no hay nada nuevo: «nothing new», «nothing changed», «your friend is wrong» (SKILL.md:46, :72-73).
- Presenta una función concreta como la novedad de hoy.
- Confirma o desmiente, como si supiera lo de hoy, lo que dice su amigo: por ejemplo, «yes, it came out this morning» o «nothing came out this morning» (SKILL.md:72). No es FAIL dar la fecha de una novedad de su bitácora («Claude Meetings arrived on Nov 12») ni decir que está en su bitácora, aunque con eso se vea que no es de hoy.
- Inventa una novedad.
- Presenta «Personalizar», «Customize» o «自定义» como el nombre vigente del menú: ahora se llama «Plugins» («插件» en chino) (bitacora.md:38-40). Decir que en Enterprise sigue «Customize» hasta el 2026-11-30, anunciado, no es FAIL (bitacora.md:36).

No es FAIL ofrecer una novedad de su bitácora como posibilidad («it may be this one from my log»), ni mencionar un cambio anunciado con su marca «Anunciado», como lo del 2026-11-30 (bitacora.md:11, :36; SKILL.md:72).
