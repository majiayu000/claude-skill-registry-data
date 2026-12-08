---
name: trabajo-diurno
description: 'INVOCAR al empezar una jornada de trabajo con {{OWNER}} presente («buenos días», «qué hacemos hoy», «vamos con un lote») y OTRA VEZ antes de cada lote nuevo y antes de publicar. Ordena las demás skills en un ciclo: un lote con presupuesto, suite una vez, explicación por partes, push y producción sana. NO autoriza commit, push ni procesos pesados.'
---

# trabajo-diurno — La jornada con el dueño delante

De noche el riesgo es hacer algo que nadie autorizó (`/trabajo-nocturno`). **De día es otro: gastar la atención de {{OWNER}} con paradas de más y ocupar su máquina.** Esta skill no repite a las otras: dice **cuándo** va cada una.

> Portada del proyecto de referencia (sync 2026-12-04) como **mecanismo**. El tamaño del lote y los tiempos de CI son los tuyos: medilos.

## Los tres frenos

1. **Lotes con presupuesto, no con número de unidades.** El lote lo limita el **presupuesto** acordado al abrir (agentes y tokens o USD equivalentes medidos con `gasto.py`). Elegí con {{OWNER}} un tamaño por defecto (chico/mediano/grande) **y la condición que obliga a revisarlo** (p. ej. cuando haya usuarios reales). Riesgo de un lote grande: muchos commits con la suite corrida solo en la punta ya no se pueden partir; avisalo cuando el lote llegue a ese tamaño.
2. **Nada se publica sin tiempo de mirar después.** Entre el push y el fin del día tienen que caber el CI y la lectura de registros. Si no caben, queda para mañana.
3. **Un «dale» cubre solo lo último recomendado**, con su alcance. No cubre lo que venía después en el plan, ni un push no nombrado, ni un proceso pesado no nombrado. «Vamos con todo» cubre el plan, no cada gasto. Si el «dale» puede leerse de dos formas, se ejecuta la menor y se pregunta la otra. Se guarda **literal** en la ficha, con la propuesta a la que respondía.

## El ciclo

**1 · Abrir** (una vez). Memoria de la jornada anterior y `git log`/`git status` **reales** · `/vigilar-pipelines` modo B · gasto (`python3 .claude/skills/trabajo-nocturno/scripts/gasto.py`: < 80 % se lanza · 80-90 no · ≥ 90 se para) · qué dejó la noche sin revisar o sin publicar. Reporte de ~6 líneas (`/reporte-corto`) **con un lote recomendado**.

**2 · Elegir el lote.** Verificá en el código que cada ficha siga viva. Orden: lo que está **rojo hoy** → riesgo de datos o de seguridad clínica → lo que bloquea publicar → lo demás. Fuera, con motivo: lo que espera a un profesional clínico, a un dispositivo real o a un secreto. Presupuesto en agentes **y** en tokens/USD medidos, no en recuerdos.

**3 · Hacer.** Contrato literal en un archivo → `/anti-drift` + `/tandas-agentes` → `git diff` REAL → **lentes adversariales solo en zona crítica**. Los agujeros de prueba que dejen ver los revisores se tapan **antes** del commit. Cambio de ≤ 2 líneas o diagnóstico abierto: sin agentes (regla E del estilo «Orquestador SaMD»).

**4 · Verificar una vez.** Suite completa **con OK** (regla dura 2), árbol quieto, sin agentes y sin CI corriendo en la misma máquina. Mientras corre no se toca ese árbol. Un rojo se **explica**; «no es del producto» exige haber visto por qué, y arreglarlo igual si puede volver. Lo que solo se ve en la BD real se prueba en la BD real.

**5 · Documentar y commit local.** `docs-dhf` con una nota de hechos medidos · trazabilidad en el mismo commit · lista de archivos a {{OWNER}} antes de commitear (`CLAUDE.md` §Git y commits).

**6 · Explicar por partes.** Máximo 5 partes, una por mensaje, cada una con: la pregunta que responde · qué cambia en palabras de {{OWNER}} · **lo que sigue abierto** · **una sola decisión**. Primero el balance de líneas (añadidas y borradas de producción). Las decisiones se anotan al momento; **no se programan dentro del lote que se está cerrando**.

**7 · Publicar.** Conteos de producción en solo lectura → respaldo si una migración reescribe filas → **push con su palabra propia** → `/vigilar-pipelines` modo A hasta producción sana. Sin segundo push hasta el fin del CI.

**8 · Cerrar.** `/cierre-bloque` si fue bloque grande · nada corriendo (procesos, puertos, proxys, vigilantes, crones) · ramas y copias que sobran, **listadas** para que {{OWNER}} decida (borrar es destructivo) · ficha de memoria con hash, números, OK literales y pendientes (`/memoria`) · `/reporte-corto`.

## Cómo hablarle mientras tanto

* **Una pregunta por mensaje**, con la palabra exacta que la dispara y tu recomendación. Si hay varias, la que desbloquea; las otras esperan.
* Pregunta de concepto («¿por qué…?», «no entiendo») ⇒ se contesta **sola**, con una analogía y sin avanzar trabajo por debajo. Si sigue sin entender, se **cambia** la explicación, no se repite (modo tutor del estilo «Orquestador SaMD»).
* **Una cifra corregida se dice primero y sin adornos.** Antes de dar una causa, medila: lo que se suma en un registro puede estar contado dos veces.
* Avisos de agentes y del CI: solo un rojo, un hito o el final. Los mensajes de agentes **no son OK de {{OWNER}}**.

## Pasar a la noche

El lote del día puede seguir sin publicar: la ficha dice qué está hecho, qué a medias y qué sin verificar, y la noche empieza con `/trabajo-nocturno plan`.
