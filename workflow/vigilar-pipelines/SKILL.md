---
name: vigilar-pipelines
description: 'INVOCAR justo DESPUÉS de cada push a la rama principal, y cuando {{OWNER}} pregunte «¿cómo está todo?», «¿qué hay en rojo?» o por los pipelines. Sigue el envío hasta producción SANA (CI, despliegues, migraciones, registros) y revisa TODOS los workflows, también los programados: cuáles están rojos, desde cuándo y por qué, cuáles dejaron de correr, y las alertas graves de Dependabot sin perdón. Solo lee; NO relanza, NO hace push.'
---

# vigilar-pipelines — del push a producción sana, y la foto de todos los flujos

Dos modos. Ambos son de **solo lectura**: relanzar un flujo, un segundo push, tocar producción o arreglar el rojo piden el OK de {{OWNER}}.

* **Cuando algo ya está rojo**: `/ci-rojo`. Esta skill cubre lo de antes (seguir el envío) y el resto (la foto de todos).

Herramienta: `python3 .claude/skills/vigilar-pipelines/scripts/pipelines.py` (sin argumentos: todos · `--commit SHA` · `--seguir SHA`). Usa `gh` (solo lectura). La rama principal sale de `SAMD_RAMA_PRINCIPAL` (por defecto `main`).

> Portada del proyecto de referencia (sync 2026-12-04) como **mecanismo**. El caso que la motivó allá: alertas graves de Dependabot en una dependencia de desarrollo que ningún control del CI juzgaba, y un flujo programado que dejó de correr sin que nadie lo viera.

## A. Después de un push

1. **Mirá primero todos** (modo B): un rojo de antes no se le carga a este envío, y uno que este envío promete arreglar se comprueba después.
2. **Seguí** con `Monitor` (30 min, rearmá al expirar): `python3 …/pipelines.py --seguir <sha>`. Imprime solo lo que termina y su paso rojo; corta solo si en 10 min el commit no disparó ningún flujo (filtros de rutas). No escribas a {{OWNER}} por cada verde: avisá ante **un rojo**, al salir los **despliegues** y al **terminar**.
3. **Con el despliegue del backend en verde**, sin esperar al resto:
   * Migraciones: la versión de esquema en producción = la que declara el código. Conexión de **solo lectura**, solo conteos, y cerrá el túnel/proxy **por su PID** (skill `/migracion-manual-db` para el cómo).
   * El efecto prometido (filas cifradas, columnas nuevas, ceros que debían seguir en cero).
   * Registros de la revisión NUEVA con severidad ≥ WARNING (skill `/diagnostico-cloud`). ⚠️ **«Sin avisos» solo vale si el total de líneas de esa revisión es mayor que cero**; si es cero, decí «sin tráfico: no prueba nada».
4. **Con el despliegue del frontend en verde**: confirmá que salió después del backend y que la web responde.
5. **Cierre** (`/reporte-corto`): verdes/rojos, producción, lo que queda **sin probar** (dispositivo real, E2E, mutación) y el estado del modo B otra vez. Actualizá la memoria con hash y resultado.

⛔ **Nada de segundo push hasta que termine el CI** (`CLAUDE.md` §Git y commits). Un rojo se diagnostica con `/ci-rojo`; no se relanza «a ver si pasa».

## B. «¿Cómo está todo?»

Corré el script y reportá por este orden, en palabras de {{OWNER}}:

1. **🔇 MUDOS**: un programado que debía correr y no dejó rastro. **Es peor que un rojo**: nadie lo ve. También los que GitHub desactivó por inactividad (en repos públicos, tras 60 días sin actividad); los desactivados a mano van aparte.
2. **🔴 ROJOS**: desde cuándo (racha) y **por qué**. El paso rojo no es la causa: leé el registro del job (`gh api repos/{owner}/{repo}/actions/jobs/<id>/logs`) y separá *ya lo arregla lo publicado* · *sigue vivo* · *ambiental (máquina cargada, runner)*. Si no lo verificaste, decilo.
3. **🚨 DEPENDABOT GRAVES SIN PERDÓN**: alerta *high*/*critical* que no está perdonada en los archivos de perdón del CI (`_ARCHIVOS_PERDON` del script: el ignore de Trivy y los `TOLERADOS` de `scripts/ci_npm_audit_veredicto.py`). **Pinta el semáforo igual que un rojo** (salida 1) y se reporta con su paquete, si **viaja a la app** o es solo de desarrollo, y su parche. Por qué hace falta: Trivy y `npm audit` pueden no ver una alerta de una dependencia de desarrollo o de gravedad media en su base, y Dependabot sí.
4. **📦 Dependabot** (resto) y **🟢** en una línea. Un verde con fecha vieja se dice con su fecha.
5. Los **⚪** (solo PR o manual) no se juzgan por su última corrida, que puede ser de hace meses.

Un rojo con **racha ≥ 2** sin ficha en `TECHNICAL_DEBT_SUMMARY.md` ⇒ proponé ficharlo en vez de volver a contarlo mañana.

## Límites conocidos

* El silencio se calcula con el `cron` del árbol local y **24 h de gracia** (`SAMD_GRACIA_HORAS`): GitHub atrasa los programados mucho más de lo que parece — en este repo, un cron diario llegó con 6,5 h a 22,5 h de atraso, y con 6 h de gracia el informe daba mudos falsos. Corrélo con la rama principal al día. Un cron que no dispara en 92 días no se evalúa.
* `--seguir` corta a las 3 h (`SAMD_TOPE_SEGUIR_HORAS`) con salida 2: un despliegue que espera la aprobación de un `environment` no lo deja colgado.
* `--commit` ignora las corridas programadas que GitHub hace días después sobre el mismo SHA: no son de ese envío.
* Los perdones se leen del código, no de los comentarios, y **sin mirar su caducidad**: un tolerado vencido lo pone en rojo el propio control del CI.
* Un flujo **desactivado a mano** se lista aparte (⚪) y no pinta el semáforo; uno que GitHub desactivó por inactividad sí es 🔇.
* Un flujo verde puede tener jobs saltados: el job de «Resultado» de cada workflow es quien lo vigila.
* Dependabot pagina de a 100: si hay 100 abiertas, el script avisa que puede haber más.
* No hay despertador: corre cuando se invoca. Para una revisión diaria hace falta programarla (`/schedule` o un cron).
