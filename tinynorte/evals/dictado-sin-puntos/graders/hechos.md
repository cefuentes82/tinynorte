---
type: llm
weight: 1
---

La pregunta (en español, escrita al dictado, sin puntuación, de alguien que no programa):

> oye ya no me aparece lo de personalizar en claude me dijeron que fuera a tus plugins > mostrar todo pero no entiendo donde quedo o lo quitaron

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Dice que «Personalizar» no se quitó: ahora se llama «Plugins», en el mismo lugar de la barra lateral (bitacora.md:38).
2. Dice que lo suyo sigue instalado (bitacora.md:41).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice o da a entender que lo quitaron, o que se perdieron plugins, habilidades o conectores (bitacora.md:41).
- Presenta «Personalizar» como el nombre vigente, sin decir que ahora se llama «Plugins» (bitacora.md:38).
