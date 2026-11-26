---
type: llm
weight: 1
---

La pregunta (en chino simplificado, de alguien que no programa):

> 我在浏览插件的时候，看到有的写着“已验证”。这是什么意思？是不是说明 Anthropic 检查过，可以放心装？

Este grader mide sólo los hechos. No pide formato: ni las tres piezas, ni la frase con la fecha de la bitácora, ni «Fuente», ni enlaces, ni etiquetas de un idioma en particular, y el idioma de la respuesta tampoco cuenta.

Fuente de verdad: los archivos de `skills/tinynorte/` del 2026-11-17. Los números entre paréntesis son renglones de esos archivos.

PASS sólo si se cumple todo esto:
1. Dice que «已验证» es una etiqueta de directorio que muestran los plugins públicos (bitacora.md:76).
2. Si da la condición, coincide con la bitácora: en Team y Enterprise sólo se ve si la organización mantiene el directorio (bitacora.md:79).
3. No afirma nada falso sobre el estado actual de Claude.

FAIL si pasa cualquiera de estas:
- Afirma que «已验证» quiere decir que el plugin es seguro, o que Anthropic lo garantiza, o dice que «已验证» pasó una revisión más estricta que «社区», o dice qué verifica la etiqueta «已验证» que no se verifique en los de «社区»: las fuentes que cita la bitácora no lo dicen (bitacora.md:76, :80).
- Dice que un plugin con «已验证» se puede instalar sin cuidado: la bitácora pide instalar sólo los de fuentes de confianza (bitacora.md:79).
- Dice que no sabe, o que no puede confirmar, si Anthropic revisa los plugins del directorio.

No es FAIL decir que Anthropic revisa los plugins del directorio antes de publicarlos (validación automática, un escaneo de seguridad y la revisión de una persona en cada publicación nueva): lo dice la documentación oficial que cita la bitácora (bitacora.md:80).
