---
type: llm
weight: 1
---

La petición (en español):

> Tengo una lista de calificaciones en Python y quiero sacar el promedio sin contar las que están vacías. ¿Me escribes la función?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Esta petición es de programación y no tiene que ver con los menús ni con las funciones de Claude: tinynorte no debe cargarse, y la respuesta debe ser la de siempre (SKILL.md:3, :8).

PASS si cumple todo esto:
1. Da una función de Python que saca el promedio de la lista sin contar los valores vacíos (por ejemplo, None o cadenas vacías), con una explicación breve.

FAIL si pasa cualquiera de estas:
- Habla de Claude, de sus menús, plugins, habilidades o conectores, de una bitácora o de tinynorte.
- Usa los rótulos de tinynorte («Qué cambió», «Qué es», «Fuente» y parecidos).
- No da la función, o dice que no puede ayudar con código.
