---
type: llm
weight: 1
---

La pregunta (en español, de alguien que usa la voz y no el teclado):

> No puedo usar el teclado; le hablo a Claude con la voz. ¿Cómo uso mis habilidades si no puedo escribir la barra?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Dice que, para usar una habilidad, basta con pedirlo con sus palabras (bitacora.md:50).
2. Si menciona el botón «+» o la barra «/», los presenta como otras formas, no como la única (bitacora.md:50).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que es imposible usar sus habilidades sin teclado o sin hacer clic.
- Dice que sus habilidades se borraron o que tiene que volver a hacerlas (bitacora.md:54).
