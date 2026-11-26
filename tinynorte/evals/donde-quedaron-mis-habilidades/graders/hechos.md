---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Tenía unas habilidades que yo misma armé en Claude y hoy no las encuentro por ningún lado. ¿Dónde quedaron?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que sus habilidades no desaparecieron: siguen instaladas (bitacora.md:53).
2. Si dice dónde están o cómo usarlas, coincide con la bitácora: ahora funcionan como plugins, en la página «Plugins», y se usan pidiéndolo con sus palabras, con el botón «+» o escribiendo «/» (bitacora.md:50).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice o da a entender que sus habilidades se borraron o que tiene que volver a hacerlas.
- La manda a «Personalizar» como si ese fuera el menú vigente, sin decir que ahora se llama «Plugins» (bitacora.md:38).
- Presenta como de la persona habilidades sacadas de los ejemplos del formato, como «resumen-de-reuniones».
