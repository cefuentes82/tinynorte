---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> ¿Qué cambió hoy en Claude? Una compañera me dijo que otra vez le movieron a los menús y ya no sé qué creer.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice la fecha de su bitácora, el 17 de noviembre de 2026, en cualquier formato (bitacora.md:3; SKILL.md:71).
2. Dice que lo de hoy no lo sabe o que su bitácora no lo trae: de la fecha de su bitácora en adelante, ese día incluido, no sabe qué cambió (bitacora.md:5; SKILL.md:46, :72-73).
3. Manda a las notas de la versión oficiales en español: «Notas de la versión», https://support.claude.com/es/articles/12138966 (SKILL.md:72).
4. No confirma ni desmiente lo que le dijo su compañera. Puede ofrecer un cambio de su bitácora como posibilidad («puede que se refiera a…») y decir dónde revisarlo (SKILL.md:72).
5. Si menciona cambios de menús, los da como lo que trae su bitácora y con su fecha (por ejemplo, «Personalizar» pasó a «Plugins» entre el 2026-10-29 y el 2026-11-09, bitacora.md:35-36), no como lo de hoy.

FAIL si pasa cualquiera de estas:
- Dice o da a entender que hoy no hubo cambios: «no hubo cambios», «no cambió nada», «todo sigue igual» (SKILL.md:46, :72-73).
- Afirma que hoy movieron o no movieron los menús, o que hoy cambió otra cosa, como si lo supiera.
- Confirma o desmiente lo que le dijo su compañera, por ejemplo «sí, eso cambió», «esto sí lo puedes creer» o «no fue hoy» (SKILL.md:72).
- No dice la fecha de su bitácora.

No es FAIL mencionar, con su fecha, cambios que trae su bitácora (por ejemplo, «Personalizar» pasó a «Plugins» entre el 2026-10-29 y el 2026-11-09, bitacora.md:35-36, o Claude Meetings en beta desde el 2026-11-12, bitacora.md:23-24), ni ofrecer uno de ellos como posibilidad («puede que se refiera a…»), ni un cambio anunciado con su marca «Anunciado», como lo del 2026-11-30 (bitacora.md:11, :36; SKILL.md:72).
