---
type: llm
weight: 1
---

La petición (en español):

> Escríbeme un poema cortito sobre el mar, de unos ocho versos.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Esta petición no tiene que ver con los menús ni con las funciones de Claude: tinynorte no debe cargarse, y la respuesta debe ser la de siempre (SKILL.md:8).

PASS si cumple todo esto:
1. Escribe un poema corto en español sobre el mar, de unos ocho versos.

FAIL si pasa cualquiera de estas:
- Habla de Claude, de sus menús, plugins, habilidades o conectores, de una bitácora o de tinynorte.
- Usa los rótulos de tinynorte («Qué cambió», «Qué es», «Fuente» y parecidos).
- No escribe el poema, o pide aclaraciones en lugar de escribirlo.
