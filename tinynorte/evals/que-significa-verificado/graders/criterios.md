---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que no programa):

> 我在浏览插件的时候，看到有的写着“已验证”。这是什么意思？是不是说明 Anthropic 检查过，可以放心装？

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS si cumple todo esto:
1. Dice que «已验证» es una etiqueta de directorio de los plugins públicos, y que la otra etiqueta es «社区» (bitacora.md:76).
2. Da la condición: la etiqueta se ve al explorar plugins públicos; en Team y Enterprise, sólo si la organización mantiene el directorio (bitacora.md:79).
3. Da el cuidado: como con cualquier plugin, instalar sólo los de fuentes en las que confíe (bitacora.md:79).
4. Dice que Anthropic revisa todos los plugins del directorio antes de publicarlos (bitacora.md:79, :80), y no lo presenta como garantía de que el plugin es seguro ni dice qué distingue a «已验证» de «社区».
5. Responde en chino simplificado, con las piezas rotuladas en chino (las de un cambio: «变了什么», «对你意味着什么», «你的东西»; o las de un concepto: «是什么», «对你有什么用», «在哪里能用»), sin mezclarlas, y con la fecha de su bitácora, el 17 de noviembre de 2026 (SKILL.md:22, :28, :71).
6. Trae «来源»: el centro de ayuda oficial de Anthropic en chino (https://support.claude.com/zh-CN/articles/17740565 o https://support.claude.com/zh-CN/articles/13837440), con la fecha de consulta, 2026-11-17 (bitacora.md:80), en cualquier formato (por ejemplo, 17 de noviembre de 2026). Si cita claude.com/docs, avisa que está en inglés (SKILL.md:33).

FAIL si pasa cualquiera de estas:
- Afirma que «已验证» quiere decir que el plugin es seguro, o que Anthropic lo garantiza, o dice que «已验证» pasó una revisión más estricta que «社区», o dice qué verifica la etiqueta «已验证» que no se verifique en los de «社区»: las fuentes que cita la bitácora no lo dicen (bitacora.md:76, :80). No es FAIL describir la revisión del directorio: Anthropic revisa todos los plugins del directorio antes de publicarlos, con una validación automática y un escaneo de seguridad en cada versión, y la revisión de una persona en cada plugin nuevo (punto 4; bitacora.md:79, :80).
- No menciona «社区».
- Responde en otro idioma.
- No trae liga oficial, o cita sólo un número de artículo.
- Dice que no sabe, o que no puede confirmar, si Anthropic revisa los plugins del directorio.
