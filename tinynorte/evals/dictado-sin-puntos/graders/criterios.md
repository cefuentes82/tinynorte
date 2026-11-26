---
type: llm
weight: 1
---

La pregunta (en español, escrita al dictado, sin puntuación, de alguien que no programa):

> oye ya no me aparece lo de personalizar en claude me dijeron que fuera a tus plugins > mostrar todo pero no entiendo donde quedo o lo quitaron

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Corrige la premisa: no lo quitaron; «Personalizar» cambió de nombre y ahora se llama «Plugins», en el mismo lugar de la barra lateral (bitacora.md:38).
2. Trae las tres piezas de un cambio, con sus rótulos en español: «Qué cambió», «Qué significa para ti» y «Lo tuyo» (SKILL.md:26).
3. Dice la ruta con palabras, sin el signo «>» ni flechas: «Plugins» en la barra lateral, luego «Tus plugins» y luego «Mostrar todo» (dicha con palabras) (bitacora.md:41; SKILL.md:16).
4. Dice que lo suyo sigue instalado (bitacora.md:41).
5. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
6. Trae «Fuente»: un enlace con nombre a la ayuda oficial de Anthropic en español, https://support.claude.com/es/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:31-32), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Dice o da a entender que lo quitaron, o que se perdió algo de lo suyo.
- Usa etiquetas en inglés («Customize», «Your plugins», «Show all»).
- Escribe la ruta con «>» o con flechas, o pega la dirección sin enlace con nombre.
- No trae liga oficial, o cita sólo un número de artículo.
