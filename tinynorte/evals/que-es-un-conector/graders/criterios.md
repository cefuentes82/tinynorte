---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Vi que en Claude hay algo que se llama «conectores». ¿Qué es un conector y para qué me serviría a mí? No soy de computadoras.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. «Qué es»: un conector deja que Claude entre a las aplicaciones y servicios de la persona para traer sus datos y hacer cosas ahí por ella (conceptos.md:34). Si nombra MCP, lo explica en pocas palabras.
2. «Para qué te sirve»: un uso práctico, y el cuidado: conectar sólo servicios de confianza, porque Claude podrá ver y hasta cambiar datos ahí, según los permisos de su cuenta (conceptos.md:34).
3. «Dónde funciona», sin contradecir donde-corre.md:45-46: los conectores por internet funcionan en el chat (cuando se agregan o se conectan), en Cowork y en Claude Code; el conector local que trae un plugin (el que corre como programa en la computadora) no funciona en el chat (SKILL.md:44).
4. Trae las tres piezas de un concepto, con sus rótulos en español: «Qué es», «Para qué te sirve» y «Dónde funciona» (SKILL.md:26).
5. Trae «Fuente»: la ayuda oficial de Anthropic en español, https://support.claude.com/es/articles/11176164, con la fecha de consulta, 2026-11-17 (conceptos.md:37), en cualquier formato (por ejemplo, 17 de noviembre de 2026). Si también cita páginas de claude.com/docs, avisa que están en inglés (SKILL.md:33).
6. Usa palabras sencillas y explica en pocas palabras cualquier término técnico, como MCP o servidor (SKILL.md:13).

FAIL si pasa cualquiera de estas:
- Confunde conector con plugin o con habilidad (por ejemplo, dice que un conector es un paquete de habilidades).
- No avisa que Claude podrá ver o cambiar datos en el servicio conectado.
- Dice que todos los conectores funcionan igual en todas partes.
- Dice que ningún conector local funciona en el chat: la tabla habla del conector local que trae un plugin (SKILL.md:44).
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL dar ejemplos de servicios (conceptos.md:34).
