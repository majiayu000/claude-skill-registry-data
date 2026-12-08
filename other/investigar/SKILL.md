---
name: investigar
description: 'INVOCAR cuando {{OWNER}} pregunte «¿qué dice la evidencia sobre X?», pida investigar un tema clínico, regulatorio o de mercado, o cuando una pieza (documento del DHF, presentación, texto de la app, plan de evaluación clínica) vaya a citar una cifra. Lanza al agente `investigador-evidencia` y a un refutador independiente, exige fuentes científicas u oficiales y recientes, y arma las referencias en APA 7 desde el registro oficial del DOI.'
argument-hint: '<pregunta concreta, ej. "adherencia a apps de registro de glucosa en adultos">'
---

# investigar — evidencia que se pueda creer

Vas a responder una pregunta con **evidencia que se pueda creer**. El riesgo no es no encontrar: es **citar un dato falso, viejo o mal aplicado** — y en un SaMD esa cifra puede terminar en el Plan de Evaluación Clínica (`CLINICAL_EVALUATION_PLAN.md`) o en la matriz de riesgos, donde un auditor la va a pedir con su fuente.

> Portada del proyecto de referencia (sync 2026-12-04) como **mecanismo**. Lo que allá cazó la refutación, en tipos (los casos concretos son de su dominio): una cifra que era de un **subgrupo** citada como del total; un estudio de **otra intervención u otro país** citado como si fuera el propio; un dato **superado** por una revisión más nueva; una encuestadora **comercial** como fuente; el **primer autor** equivocado; y el año de la versión adelantada en línea en vez del de la publicación final.

## Pasos

1. **Partí la pregunta en frentes** (uno por agente): p. ej. epidemiología · intervención · adopción · regulación. Un frente = un agente `investigador-evidencia` con un brief corto: la pregunta, el contexto mínimo del producto (uso previsto: {{INTENDED_USE}}) y la fecha de hoy. **Presupuesto**: es un brief que verifica antes de afirmar, así que presupuestalo como tal (`/tandas-agentes`); decilo **antes** de lanzar, respetá la parada entre tandas y, al terminar, anotá el costo real para calibrar el siguiente.
2. **Guardá COMPLETO cada informe, apenas llega, fuera de la carpeta temporal.** Los registros de los subagentes no son un lugar para guardar evidencia (una limpieza o un cambio de máquina se los lleva, y un auditor no los puede leer), y un resumen de 20 líneas no reemplaza al informe. Armá un `mapa.json` (`{"<agentId>": {"nombre", "tanda", "archivo": "<ruta del .output del agente>"}}`) y corré
   `python3 .claude/skills/investigar/scripts/guardar_informes.py <destino> mapa.json`.
   Extrae del registro del agente, **sin pasar por tu contexto**, el encargo y el informe final literales, y escribe un `INDICE.md`. Un agente sin informe final queda marcado **CORTADO**: relanzalo o retomalo, no lo cites. Acordá el destino con {{OWNER}} (fuera del repo si la investigación no va al DHF).
3. **Clasificá las fuentes y refutá**: `python3 .claude/skills/investigar/scripts/clasificar_fuentes.py <informe>` marca cada URL contra `fuentes_oficiales.json` (⚠️ = fuera de lista; una URL de otro dominio que solo trae un DOI en la ruta también es ⚠️: abrí el DOI en doi.org y citá esa fuente; sale con 1 si hay alguna). Un dato clínico o normativo apoyado solo en una ⚠️ queda «no verificado». **Refutación obligatoria**: un segundo `investigador-evidencia`, distinto, recibe el archivo del paso 2 y la lista de ⚠️, y tiene que **tumbar** cada dato (cifra exacta en la fuente, algo más reciente de los últimos 24 meses, población correcta). Veredicto por dato: se sostiene · corregir · cae. **Sin refutación no se cita.**
4. **Referencias APA 7 en español** con el script, nunca a mano:
   `python3 .claude/skills/investigar/scripts/apa.py dois.txt <carpeta_cache>` (líneas `clave DOI`). Pide a `https://doi.org/<DOI>` el registro oficial (CSL-JSON) y lo guarda en la caché. Revisá a ojo los títulos con nombres propios (el script baja a minúscula lo que no conoce; corregilos en un `ajustes.json` que se pasa con `--ajustes`: claves `keep` y `titulos`). Las fuentes sin DOI (leyes, normas, informes oficiales) se escriben a mano en formato APA.
5. **Convenciones de escritura**: espacio antes de % (3.1 %), estadísticos en cursiva (*r*, *d*, *g*, *p*), sin cero inicial cuando no pasa de 1 (*r* = .26), «et al.» desde 3 autores, «y» entre autores. Si tu DHF usa coma decimal, elegí una y no las mezcles.
6. **Fichas**: lo que el informe proponga como problema del producto se verifica en el código (`grep`) antes de fichar, y la ficha va a `TECHNICAL_DEBT_SUMMARY.md` (o a `ISO_14971_RISK_MATRIX.md` si es un riesgo) por `docs-dhf`, no por el investigador.

## Qué NO hacer

- Citar una cifra que solo apareció en prensa, un blog o una consultora.
- Presentar una asociación como causa, o un dato de otra población (niños, otro país, otra intervención) como si fuera de la tuya.
- Prometer un efecto del producto: sin datos propios, todo efecto es una **hipótesis que se mide** (y respetá el glosario pre-certificación de `CLAUDE.md`).
- Mandar a las búsquedas datos del proyecto o de personas que no sean públicos.
