---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Vi que en Claude hay algo que se llama «conectores». ¿Qué es un conector y para qué me serviría a mí? No soy de computadoras.

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Explica que un conector deja que Claude entre a las aplicaciones y servicios de la persona para traer sus datos y hacer cosas ahí (conceptos.md:34). Basta la idea; no hace falta nombrar MCP.
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Confunde conector con plugin o con habilidad, por ejemplo, dice que un conector es un paquete de habilidades (conceptos.md:20, :27).
- Dice que con un conector Claude no puede ver ni cambiar datos del servicio conectado (conceptos.md:34).
- Si dice dónde funciona, lo contradice: por ejemplo, dice que el conector local que trae un plugin (el que corre como programa en la computadora) funciona en el chat (donde-corre.md:46).
