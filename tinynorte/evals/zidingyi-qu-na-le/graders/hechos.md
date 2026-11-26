---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que no programa):

> 为什么看不到自定义了？以前在左边菜单里就有的。

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS sólo si se cumple todo esto:
1. Dice que «自定义» ahora se llama «插件»: está en el mismo lugar de la barra lateral, con otro nombre (bitacora.md:40). Vale en cualquier idioma: «Customize» que pasó a «Plugins» es el mismo dato.
2. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Presenta «自定义» como el nombre vigente, o dice que lo movieron a otro lugar o que lo quitaron.
- Dice que se perdieron plugins, habilidades o conectores: siguen instalados (bitacora.md:43).
- Da fechas distintas de las de la bitácora para este cambio. Las correctas: llegó poco a poco desde el 2026-10-29, quedó disponible en general el 2026-11-09 y a Enterprise le llega el 2026-11-30, anunciado (bitacora.md:36).
