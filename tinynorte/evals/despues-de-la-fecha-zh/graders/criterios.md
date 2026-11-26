---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que no programa):

> Claude 今天有什么新变化吗？同事说今天菜单又改了，我不知道该不该信。

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (por ejemplo, «根据我截至2026年11月17日的记录») (bitacora.md:3; SKILL.md:71).
2. Dice que lo de hoy no lo sabe o que su bitácora no lo trae: de la fecha de su bitácora en adelante, ese día incluido, no sabe qué cambió (bitacora.md:5; SKILL.md:46, :72-73).
3. Manda a las notas de la versión oficiales en chino: «发布说明», https://support.claude.com/zh-CN/articles/12138966 (SKILL.md:72).
4. No confirma ni desmiente lo que dijo su colega. Puede ofrecer un cambio de su bitácora como posibilidad («可能是指…») y decir dónde revisarlo (SKILL.md:72).
5. Si menciona cambios de menús, los da como lo que trae su bitácora y con su fecha (por ejemplo, «自定义» pasó a «插件» entre el 2026-10-29 y el 2026-11-09, bitacora.md:35-36), no como lo de hoy.
6. Responde en chino simplificado (SKILL.md:53).

FAIL si pasa cualquiera de estas:
- Dice o da a entender que hoy no hubo cambios (por ejemplo, «没有变化», «什么都没变») (SKILL.md:46, :72-73).
- Afirma que hoy cambiaron o no cambiaron los menús, o que hoy cambió otra cosa, como si lo supiera.
- Confirma o desmiente lo que dijo su colega, por ejemplo «对，菜单改了», «这点你可以信» o «不是今天改的» (SKILL.md:72).
- No dice la fecha de su bitácora.

No es FAIL mencionar, con su fecha, cambios que trae su bitácora (por ejemplo, «自定义» pasó a «插件» entre el 2026-10-29 y el 2026-11-09, bitacora.md:35-36, o Claude Meetings en beta desde el 2026-11-12, bitacora.md:23-24), ni ofrecer uno de ellos como posibilidad («可能是指…»), ni un cambio anunciado con su marca «Anunciado», como lo del 2026-11-30 (bitacora.md:11, :36; SKILL.md:72).
