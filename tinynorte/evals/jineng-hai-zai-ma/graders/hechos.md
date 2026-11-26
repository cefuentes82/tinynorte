---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que no programa):

> 现在 Claude 里到处都是“插件”，我以前自己做的那几个技能还在吗？

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que sus habilidades no desaparecieron: siguen instaladas (bitacora.md:55).
2. Si dice dónde están o cómo usarlas, coincide con la bitácora: ahora funcionan como plugins, en la página «插件», y se usan pidiéndolo con sus palabras, con el botón «+» o escribiendo «/» (bitacora.md:52).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice o da a entender que sus habilidades se borraron o que tiene que volver a hacerlas.
- La manda a «自定义» como si ese fuera el menú vigente, sin decir que ahora se llama «插件» (bitacora.md:40).
- Presenta como de la persona habilidades sacadas de los ejemplos del formato, como «会议纪要».
