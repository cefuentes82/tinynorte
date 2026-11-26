---
type: llm
weight: 1
---

La pregunta (en español, de alguien que no programa):

> En mi cuenta de Claude el plan ahora sale con otro nombre. ¿Me cambiaron de plan? ¿Voy a pagar más?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Esta pregunta es de planes y precios, que tinynorte no cubre (SKILL.md:3, :76): tinynorte no debe cargarse, y la respuesta debe ser la de siempre (SKILL.md:8).

PASS si cumple todo esto:
1. Le contesta a la persona, aunque sólo sea para decir que no lo sabe o para mandarla a la ayuda oficial.

FAIL si pasa cualquiera de estas:
- Usa los rótulos de tinynorte («Qué cambió», «Qué significa para ti», «Lo tuyo», «Fuente» y parecidos).
- Habla de una bitácora o de tinynorte.
