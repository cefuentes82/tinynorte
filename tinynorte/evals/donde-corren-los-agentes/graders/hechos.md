---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Agregué un plugin que trae «agentes». En Claude Code sí trabajan, pero en el chat se ven grises, como apagados. ¿Hice algo mal? ¿Dónde sí funcionan?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que los subagentes de un plugin corren en Cowork y en Claude Code, no en el chat (donde-corre.md:43, :115); es decir, que no hizo nada mal.
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que los subagentes funcionan en el chat, o que se ven grises por un error de la persona o del plugin.
- Dice que en el chat no funciona nada del plugin: las habilidades y los comandos sí funcionan ahí (donde-corre.md:115).
- Afirma como hecho cómo se portan los subagentes en la conversación unida de chat y Cowork; ninguna fuente oficial consultada lo dice (donde-corre.md:116).
