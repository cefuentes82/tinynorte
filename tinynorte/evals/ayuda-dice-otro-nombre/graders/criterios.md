---
type: llm
weight: 1
---

La pregunta (en inglés, de alguien que no programa):

> The Claude help article I'm reading says to go to Customize, but my screen says Plugins. Which one is right? Is my app out of date?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice que su pantalla está al día: «Customize» ahora se llama «Plugins» (bitacora.md:39). Si da fechas, son las de la bitácora: llegó poco a poco desde el 2026-10-29 y quedó disponible en general el 2026-11-09 (bitacora.md:36).
2. Dice, en una frase sencilla, que algunas páginas oficiales todavía usan el nombre viejo «Customize», así que ese artículo puede ir atrasado respecto al menú nuevo (SKILL.md:64, :66; donde-corre.md:7).
3. No le dice que su app está vieja ni que haga algo para arreglarla.
4. Responde en inglés, con las tres piezas de un cambio rotuladas en inglés («What changed», «What it means for you», «Your things») y la fecha de su bitácora, el 17 de noviembre de 2026 (SKILL.md:27, :71).
5. Trae «Source»: la ayuda oficial en inglés, https://support.claude.com/en/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Dice que «Customize» es el nombre vigente, o que su app está desactualizada.
- Le dice que busque «Customize» o que actualice la app.
- Da otras fechas para el cambio (lo de Enterprise el 2026-11-30, anunciado, no es FAIL).
- No trae liga oficial, o cita sólo un número de artículo.
