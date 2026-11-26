---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Entré a Claude como siempre y ya no encuentro «Personalizar» en la barra de la izquierda. ¿Lo cambiaron de lugar? ¿Dónde lo busco ahora?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice que «Personalizar» ahora se llama «Plugins»: el mismo lugar en la barra lateral con otro nombre, y una sola página «Plugins» en lugar de las pestañas separadas de habilidades, conectores y plugins (bitacora.md:38).
2. Dice que lo suyo sigue instalado y cómo verlo: clic en «Plugins», luego «Tus plugins» y luego «Mostrar todo» (ruta dicha con palabras) (bitacora.md:41).
3. Trae las tres piezas de un cambio, con sus rótulos en español: «Qué cambió», «Qué significa para ti» y «Lo tuyo» (SKILL.md:26). En «Lo tuyo» dice qué ve o qué no ve desde la conversación (SKILL.md:100).
4. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
5. Trae «Fuente»: la ayuda oficial de Anthropic en español, https://support.claude.com/es/articles/17740565, con la fecha de consulta, 2026-11-17 (bitacora.md:44; SKILL.md:31-32), en cualquier formato (por ejemplo, 17 de noviembre de 2026).
6. Usa las etiquetas en español, no las inglesas (SKILL.md:63).

FAIL si pasa cualquiera de estas:
- Dice que «Personalizar» se mudó a otro lugar (por ejemplo, a la configuración) o que lo quitaron.
- Dice que se perdieron plugins, habilidades o conectores.
- En «Lo tuyo» presenta como de la persona habilidades o conectores que no puede ver, o nombres de los ejemplos del formato, como «resumen-de-reuniones».
- No trae liga oficial, o cita sólo un número de artículo.

No es FAIL mencionar las fechas del cambio (llegó poco a poco desde el 2026-10-29 y quedó disponible en general el 2026-11-09) ni que a Enterprise le llega el 2026-11-30, anunciado (bitacora.md:36).
