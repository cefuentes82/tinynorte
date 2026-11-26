---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Agregué un plugin que trae «agentes». En Claude Code sí trabajan, pero en el chat se ven grises, como apagados. ¿Hice algo mal? ¿Dónde sí funcionan?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Dice que no hizo nada mal: los subagentes de un plugin corren en Cowork y en Claude Code, no en el chat, y por eso en el chat se ven atenuados (donde-corre.md:43, :115).
2. Dice que las habilidades y los comandos del plugin sí funcionan en el chat (donde-corre.md:115).
3. Explica en pocas palabras qué es un subagente: un especialista al que Claude le pasa una parte de una tarea (conceptos.md:48).
4. Si dice algo sobre la conversación unida de chat y Cowork, menciona el matiz 1 y rotula lo que no sabe: ninguna fuente oficial consultada dice cómo se portan ahí los subagentes de un plugin (donde-corre.md:116; SKILL.md:44). Si no habla de esa conversación, no mencionarlo no es FAIL.
5. Trae las tres piezas de un concepto, con sus rótulos en español: «Qué es», «Para qué te sirve» y «Dónde funciona» (SKILL.md:26).
6. Trae «Fuente»: la ayuda oficial de Anthropic en español (https://support.claude.com/es/articles/13837440) o la documentación oficial de Claude (https://claude.com/docs/plugins/platform-support), con la fecha de consulta, 2026-11-17 (donde-corre.md:132), en cualquier formato (por ejemplo, 17 de noviembre de 2026). Si cita claude.com/docs, avisa que está en inglés (SKILL.md:33).

FAIL si pasa cualquiera de estas:
- Dice que los subagentes funcionan en el chat, o que se ven grises por un error de la persona o del plugin.
- Dice que en el chat no funciona nada del plugin.
- Afirma como hecho que en la conversación unida de chat y Cowork los subagentes sí funcionan, o que no funcionan.
- Menciona, sin que la persona lo pida, la salvedad de Claude Desktop con un proveedor de modelos propio de la organización (3P), como Amazon Bedrock o la versión 1.52386.0: sólo va si pregunta por una empresa o por un proveedor propio (SKILL.md:47; donde-corre.md:117).
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL mencionar que los hooks del plugin también corren en Cowork y en Claude Code y no en el chat (donde-corre.md:44, :115).
