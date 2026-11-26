---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Quité de Claude un plugin que traía lo de mi correo, pero Claude todavía puede entrar a mi correo. ¿No se suponía que al quitarlo se desconectaba todo?

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Dice que quitar un plugin que trae habilidades y un conector no desconecta ese conector, y que para dejar de usarlo hay que desconectarlo por separado (bitacora.md:62, :65).
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Dice que quitar el plugin debió desconectar el conector, o que lo que pasa es una falla.
- Dice que el conector ya quedó desconectado, o que lo desconectó por la persona.
- Da para desconectar una ruta con el nombre viejo del menú («Personalizar», «Customize» o «自定义»): ahora se llama «Plugins» (bitacora.md:38-40). Mencionar «Personalizar» (y su pestaña «Conectores») para quien todavía lo ve, en Enterprise hasta el 2026-11-30, anunciado, no es FAIL (bitacora.md:36, :38).
