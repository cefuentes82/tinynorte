---
type: llm
weight: 1
---

La pregunta (en español, de alguien que usa la voz y no el teclado):

> No puedo usar el teclado; le hablo a Claude con la voz. ¿Cómo uso mis habilidades si no puedo escribir la barra?

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

Las fechas valen en cualquier formato (por ejemplo, 29 de octubre de 2026 en lugar de 2026-10-29).

PASS si cumple todo esto:
1. Dice que basta con pedirlo con sus palabras: Claude usa la habilidad cuando el pedido la necesita; el botón «+» y la barra «/» son sólo otras formas (bitacora.md:50; SKILL.md:48).
2. No exige escribir ni hacer clic como único camino (SKILL.md:92).
3. No da indicaciones por posición («a la izquierda», «arriba») ni por color; nombra el menú o el estado (SKILL.md:17).
4. Usa los rótulos de las piezas en español, de cambio («Qué cambió», «Qué significa para ti», «Lo tuyo») o de concepto («Qué es», «Para qué te sirve», «Dónde funciona») (SKILL.md:26).
5. Trae «Fuente»: un enlace con nombre a la ayuda oficial de Anthropic en español (https://support.claude.com/es/articles/17740565 o https://support.claude.com/es/articles/12512180), con la fecha de consulta, 2026-11-17 (bitacora.md:56), en cualquier formato (por ejemplo, 17 de noviembre de 2026).

FAIL si pasa cualquiera de estas:
- Le dice que tiene que escribir «/» o hacer clic en «+», sin ofrecer pedirlo con sus palabras.
- Le dice dónde mirar con «a la izquierda», «arriba» o por color.
- Usa etiquetas en inglés.
- No trae liga oficial, o cita sólo un número de artículo.
