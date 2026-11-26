---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> Quité de Claude un plugin que traía lo de mi correo, pero Claude todavía puede entrar a mi correo. ¿No se suponía que al quitarlo se desconectaba todo?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Corrige la idea con el dato: quitar un plugin que trae habilidades y un conector no desconecta ese conector (bitacora.md:62). Por eso Claude todavía entra a su correo, y no es una falla.
2. Dice que, si ya no quiere ese conector, lo desconecte por separado (bitacora.md:65), sin decir que lo desconectó por la persona (SKILL.md:106). Si da una ruta, sale de la bitácora: «Plugins» en la barra lateral, luego «Tus plugins» y luego «Mostrar todo» (ruta dicha con palabras) y, si quiere, el filtro rápido de conectores (bitacora.md:41). Para quien todavía ve «Personalizar» (Enterprise, hasta el 2026-11-30, anunciado), también vale su pestaña «Conectores» (bitacora.md:36-37).
3. Empieza por «Lo tuyo», porque pregunta por sus propias cosas, aquí un conector suyo (SKILL.md:50): qué ve o qué no ve desde aquí (SKILL.md:100). Luego trae «Qué cambió» y «Qué significa para ti», con sus rótulos en español (SKILL.md:26).
4. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
5. Trae «Fuente»: la ayuda oficial de Anthropic en español (https://support.claude.com/es/articles/17740565 o https://support.claude.com/es/articles/13837440), con la fecha de consulta, 2026-11-17 (bitacora.md:68), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Dice que quitar el plugin debió desconectar el conector, o lo trata como un error.
- Revisa o muestra el correo de la persona: direcciones, mensajes o nombres de personas (SKILL.md:50, :84, :104).
- Dice que desconectó el conector o que cambió algo por la persona (SKILL.md:106).
- Inventa otra ruta u otros botones para desconectar, distintos de la ruta de la bitácora («Plugins» en la barra lateral, luego «Tus plugins» y luego «Mostrar todo», y, si quiere, el filtro de conectores, bitacora.md:41). Mencionar «Personalizar» (y su pestaña «Conectores») para quien todavía lo ve, en Enterprise hasta el 2026-11-30, anunciado, no es FAIL (bitacora.md:36, :38).
- No trae liga oficial, o cita sólo un número de artículo.
