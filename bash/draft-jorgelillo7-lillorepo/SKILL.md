---
name: draft
description: Annual pre-season helper for the Lloros League draft. Merges the closed-market CSV (frozen prices) with the projection production reads (JP SofaScore blended with Oráculo), and availability into a ranked CSV, then advises on the 15-man squad with alternatives for the top picks. Use at the start of each Biwenger season when building the draft squad.
model-invocable: false
allowed-tools:
  - Read
  - Bash
  - WebSearch
  - AskUserQuestion
---

# Draft — Lloros League pre-season squad builder

Runs once a year, at the season draft.

## El ciclo completo, de un vistazo

Lo que más se olvida en doce meses no es el análisis: es **qué paso va antes de
cuál, cuál escribe de verdad y cuál corre dónde**.

```mermaid
flowchart TD
    subgraph PREP["🔍 Antes · local · solo lectura"]
        CSV["Exportas el CSV<br/>mercado cerrado"] --> RANK["draft_ranking.py<br/>→ datos/draft-ranked.csv"]
        RANK --> REAL["fetch_real_points.py<br/>→ puntos Personalizado<br/>⚠️ shortlist 30-45, nunca el mercado"]
        REAL --> TIERS["tiers.py<br/>→ analisis/niveles.md · la herramienta principal"]
        TIERS --> ARCH["archetypes.py<br/>→ comprobación de presupuesto"]
        HIST[("{año-1}/datos/historial.csv")] -.->|--history| TIERS
        EXCL[("{año-1}/exclusiones.txt")] -.->|--exclude-file| ARCH
    end

    subgraph OPEN["🚦 Apertura · local · ESCRIBE"]
        OP["scripts/draft/open.py --write<br/>sube CSV al bucket · marca abierto<br/>arranca el reloj · saluda al grupo"]
    end

    subgraph LIVE["⚽ Durante · Cloud Run + local"]
        BOT["/pick en Telegram<br/>→ api → Biwenger + Firestore"]
        subgraph LOOP["🔁 Por cada hueco: te quitan a alguien → recalibra"]
            direction LR
            L1["board.py<br/>qué queda, qué cabe<br/>y cuánto de cada nivel"] --> L2["risers.py<br/>a quién compra el mercado"]
            L2 --> L3["fetch_real_points.py<br/>10-15 peticiones<br/><b>SOLO ese hueco</b>"]
            L3 --> L4["plan A · B · C"]
        end
        BOT <--> LOOP
    end

    subgraph CLOSE["🏁 Cierre · ESCRIBE"]
        AUTO["último pick → close_draft()<br/>automático, pero solo si la api<br/>desplegada ya lo trae"]
        MAN["scripts/draft/close.py --write<br/>cierra · escribe la carpeta<br/>de temporada · despide"]
        POST["scripts/draft/postdraft.py --write<br/>compara los siete drafts<br/>y los publica en el grupo"]
        MAN --> POST
    end

    subgraph AFTER["📦 Después · sync.sh push"]
        OUT[("{año}/historial.md · mi-draft.md · datos/historial.csv")]
        VETO[("{año}/exclusiones.txt<br/>a mano, según se descarta")]
    end

    PREP --> OPEN --> LIVE --> CLOSE
    AUTO -.->|"no genera ficheros"| MAN
    MAN --> OUT
    LOOP -.->|"cada descarte, con su motivo"| VETO
    OUT -.->|"el año que viene"| HIST
    VETO -.->|"el año que viene"| EXCL

    style PREP fill:#e8f4ea,stroke:#5a8f6b
    style OPEN fill:#fdf0e0,stroke:#c98a3a
    style LIVE fill:#e6eefb,stroke:#4a6fa5
    style CLOSE fill:#fbe6e6,stroke:#a54a4a
    style AFTER fill:#f0ebf7,stroke:#7a5aa5
```

**Las cinco cosas que se olvidan:**

1. **El pliego no se hace una vez, se recalibra.** `plan.md` caduca con
   cada pick ajeno. Por cada hueco que te tumban se repite el bucle entero —
   `board.py`, `risers.py` y **medir con datos reales los candidatos de ese
   hueco**. Ese último paso es el que se salta y el que más veces cambia la
   respuesta.
2. **Anota cada descarte según lo haces.** El `--exclude-file` del año siguiente
   sale de ahí, y un motivo no se reconstruye doce meses después.
3. **Cerrar requiere despliegue o `close.py`.** La api se cierra sola al caer el
   último pick, pero `close_draft()` no es alcanzable de ninguna otra forma: si
   el pick final cae con una revisión antigua desplegada, el draft se queda
   abierto para siempre y `/deshacer` sigue vendiendo jugadores de verdad.
4. **El histórico no lo genera el cierre de la api.** Cloud Run no escribe en tu
   repo. Lo hace `close.py`, en local.
5. **`DRAFT_APPLY_TO_BIWENGER` is off between drafts, on purpose.** With it off
   the draft is a rehearsal: turns, Firestore and messages, but no player moves
   in Biwenger. Before opening, decide with the owner whether this draft writes
   to Biwenger; turn it on only after the rehearsal and its reset, and off again
   once the draft closes. Commands in `OPERATIONS.md` → "Annual draft", step 3.

## Cómo ayuda, en orden de lo que más pesa

Lo aprendido del 26-27, puntuado con la temporada real, y no la intuición del
año anterior:

1. **Los minutos mandan.** Los bonus exigen más de 65 minutos y ganar: la
   primera pregunta de cada jugador es si será titular, no cuánto proyecta.
   Noticias jugador a jugador (Fase C, paso 3) y `Tit` en `niveles.md`.
2. **Puntos por jornada, no totales.** Lo medido sobre las jornadas que cubre
   la muestra; un `~` es una proyección calibrada que se mide antes de creerla.
3. **Niveles, no listas.** `tiers.py` agrupa cada línea en niveles del tamaño
   de la liga. En tu turno: ¿en qué nivel quedan menos que te valgan antes de
   tu siguiente pick? Eso decide el orden, no "quién es el mejor".
4. **Los rivales tienen costumbres.** `tiers.py --rivals-season` resume el
   draft anterior de cada uno; la ventana entre tus turnos dice qué líneas se
   vacían. Contadores, nunca probabilidades por jugador. Lo que un rival
   *dice* que cogería se apunta durante la temporada en
   `<temporada>/rivales.md`: léelo antes del ensayo y contrástalo con lo que
   hizo.
5. **El banquillo juega y el valor es caja.** En el 26-27 ganó la profundidad
   barata (Manu: lo que menos gastó en R1-3, lo que más en R13-15, y el único
   que ganó valor). Las estrellas caras solo pueden bajar.
6. **El capitán**: un titular seguro por debajo de 3M (© en `niveles.md`).
7. **En vivo**, tras cada pick ajeno: `board.py` (qué queda de cada nivel) y
   medir solo a los candidatos de ese hueco.
8. **La proyección no sabe quién es suplente.** En el ensayo del 22/10 tres
   porteros del plan (Aitor Fernández, Fortuño) habían sido titulares una vez
   o ninguna en 38, con 5,3 puntos por jornada proyectados. **Mide a todo
   portero que puedas fichar**; la lista corta los pone primero.
9. **Valor, no puntos.** `Valor` = puntos por jornada × confianza (medido 1,0
   · proyectado 0,85 · sin Primera 🆕 0,7) − 0,3 por millón, y nada por encima
   de 8M. Sin tope, el ensayo gastó 32,7M de 50 en dos estrellas y quedó
   tercero; con él, primero por el once.

### El bucle de pretemporada: ensayar, medir, repetir

```bash
S=//packages/biwenger_tools/.claude/skills/draft/scripts
bazel run $S:tiers -- --season 27-28 ... --shortlist-out mide.csv      # a quién medir
bazel run $S:fetch_real_points -- --shortlist mide.csv --season 2026-2027 --draft-season 27-28
bazel run $S:mock_draft -- --season 27-28 --real-points ... --history ... \
    --rivals-season 26-27 --shortlist-out mide.csv                    # ensayo → tus sin medir
```

`mock_draft` juega el draft contra los rivales (lo que gastó cada uno por ronda
la última vez) con estas reglas: valor, la línea que se vacía antes de tu
siguiente turno primero, 1,2M guardados por cada hueco hasta el final para un
banquillo que juegue, y el portero suplente el último y al precio suelo. Te
devuelve **quién de tu quince sigue sin medir**: mídelo y repite hasta que el
quince no cambie. En el ensayo del 22/10 tres vueltas (~50 peticiones) bastaron.
Los rivales son un modelo tosco del año pasado; la tabla final es una
proyección, no una previsión.

`archetypes.py` queda como **comprobación**: que un quince legal (once +
banquillo completo) cabe en el presupuesto con lo que eliges. No es el que
decide: en el backtest su favorito acabó quinto de seis.

## Una carpeta por temporada, y el mismo árbol cada año

Todo lo que produce un draft vive en `<temporada>/`. La temporada la lleva la
carpeta, **nunca el nombre del fichero** — eso es lo que permite comparar dos
años con un `diff -r` y lo que hace que una ejecución limpia genere el mismo
árbol que generó el año pasado. Arriba, lo que abres tú; debajo, lo que leen
los scripts.

```
skills/draft/
  26-27/
    plan.md                  ★ tu plan de un vistazo · archetypes.py --decision
    mi-draft.md              ★ lo que cogiste de verdad · availability_report.py
    historial.md             el draft de toda la liga, pick a pick · availability_report.py
    rivales.md               lo que dicen los rivales, a mano durante la temporada
    exclusiones.txt          los vetos de noticias, a mano
    analisis/
      niveles.md             tiers.py — la tabla con la que se decide
      arquetipos.md          archetypes.py --out
      ensayo.md              mock_draft.py
    datos/
      draft-ranked.csv       Fase A · draft_ranking.py
      draft-real-points.csv  Fase B · fetch_real_points.py
      historial.csv          el modelo del año siguiente (--history)
      .cache/                payloads descargados, reproducibles
  25-26/
    historial.md             relato a mano; de ese año no hay datos en Firestore
```

### Dónde vive cada temporada

**Las carpetas de temporada no van a git: el repo es público** y guardan tu
plan, lo que cogiste y tus notas sobre los demás. Viven en tu máquina, con una
copia privada en Cloud Storage (`gs://biwenger-draft-private`, acceso público
bloqueado, con versiones):

```bash
bash packages/biwenger_tools/.claude/skills/draft/sync.sh push   # tras cada fase y al cerrar el draft
bash packages/biwenger_tools/.claude/skills/draft/sync.sh pull   # en una máquina nueva, antes de empezar
```

Ninguno de los dos borra nada; `datos/.cache/` se queda en local porque se
vuelve a descargar.

Ningún script pide rutas: `scripts/paths.py` las resuelve todas a partir de
`--season`. Si dos ejecuciones difieren en dónde escriben, es un bug de ahí y de
ningún otro sitio.

### El ensayo en limpio

`DRAFT_OUT_ROOT` manda la ejecución entera a otra parte **usando los mismos
nombres por defecto**, que es la única forma de que la comprobación signifique
algo — una ruta escrita a mano no prueba que el default sea correcto.

```bash
export DRAFT_OUT_ROOT=/tmp/ensayo
#   …lanza las fases A, B y el generador tal cual…
diff -r packages/biwenger_tools/.claude/skills/draft/26-27 /tmp/ensayo/26-27
```

Silencio significa que la skill es reproducible. Cualquier diferencia que no sea
un dato de mercado que haya cambiado es un fallo de formato, y hay que
arreglarlo antes de cerrar la temporada.

## Cómo se ejecuta

Todos los scripts van con **`bazel run`**, desde la raíz del repo:

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:draft_ranking -- --csv ...
```

Así corren con el intérprete y los paquetes del lock, los mismos que
producción. Con el Python del Mac no: su `requests 2.28` / `urllib3 1.26` se
llevó un 403 de Oráculo que con las versiones del lock no aparece, y la
proyección caía a JP solo sin que el ranking lo pareciera. Las rutas relativas
se leen desde donde lanzas el comando, y los ficheros de temporada se escriben
en la carpeta de la skill del workspace (o en `DRAFT_OUT_ROOT`).

## Inputs the user provides

- **The closed-market CSV** — the user exports it from Biwenger web on the
  chosen "market closed" day (the `primera-division` export, ~500 players:
  `Equipo;Jugador;Posición;Puntos;Precio;…`, UTF-8 BOM, `;` delimited). Prices
  are frozen to that day; the reglamento says market swings don't affect the
  draft. **Not auto-downloaded** — a late run would use wrong prices.
- **The yearly params** (ask with AskUserQuestion, don't assume):
  - **Budget** — 50M base, plus any extra (this rolls over: 2026/27 the user
    won the Copa Castolo → **52M**).
  - **Draft order + the user's pick position** — inverse to last season's
    standings, with anomalies for new entrants. 2026/27: Rubén · Javi · **Lillo
    (3rd)** · Manu · Pablo · Lucen · Fabio (snake, 15 rounds).

## Phase A — the merge (deterministic)

Run the script from the repo root (it self-loads the api `.env` for the JP
token and reuses `packages.biwenger_tools.sdk.jp.fetch_all_players` + the production
`player_matching`):

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:draft_ranking -- \
    --csv /path/to/primera-division.csv --season 27-28   # → 27-28/datos/draft-ranked.csv
```

It fetches live JP SofaScore, joins on names (accent/slug folding + the
`PLAYER_NAME_MAPPINGS` overrides — e.g. De la Fuente→Dela, De Tomás→RDT), and
builds every row through the **same pipeline auto-bid and the trader use**
(`rows.build_row` + `enrich_with_custom_prediction` + `shown_score`), so the
draft buys on the number the season will judge it by. Columns it adds:

| Columna | Qué es |
|---|---|
| `projection` | La mezcla JP + Oráculo; **por ella se ordena**. `sofascore` queda al lado como JP puro |
| `oraculo` | Si a ese jugador se le pudo mezclar. Si Oráculo no se lee, la proyección es JP y el script lo avisa |
| `availability` | `plays` / `out` / `unknown`. `out` (lesionado, sancionado, sin partido) lo descarta el generador salvo `--keep-unavailable` |
| `uncalled` | JP no lo pone en su once. Sale como 🪑 en la hoja; no descarta |
| `id` | El id de Biwenger, para cruzar con `price_snapshots` |

**Oráculo.** Si no se puede leer, el ranking cae a JP solo y lo dice: mira
`blended` en la salida antes de fiarte del orden. Lanzado con `bazel run` se lee
igual que en producción (ver "Cómo se ejecuta").

It flags players with no JP data (`no_jp_data=True`). **Re-runnable**: JP scores update several times a
day, so a re-run days later refreshes the points with the same frozen prices —
no flags needed, `fetch_all_players` self-invalidates on JP's `updated_at`.

If a flagged player is one the user wants, check whether it's a JP short-name
(view the Automanager/SofaScore screen) and add a `PLAYER_NAME_MAPPINGS`
override in `packages/biwenger_tools/api/logic/player_matching.py` (helps
auto-bid too), or leave it as a genuine no-data (newcomer / not tracked).

## Phase B — real points for the shortlist (bounded)

**The ranked CSV is for discarding, not for deciding.** JP projects SofaScore;
this league scores `Personalizado`. The measured ratio between the two ranges
from 0.225 to 0.610, so no constant makes the projection comparable across
players — only the real total does.

Narrow the market to the **30-45 players that actually compete** for the slots
still open (line, price band, availability), then fetch only those:

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:fetch_real_points -- \
    --shortlist draft-shortlist.csv --season 2026-2027 --draft-season 27-28
```

It computes each player's real `Personalizado` from per-match `rawStats` and
reports **games played** alongside it. Both matter: *70 points in 5 games and
70 in 38 describe opposite players*.

**The season is asked for by name.** `--season 2025-2026` sends Biwenger's
`season=2026` (the year it ends), so pre-season reads last season's full
totals even after Biwenger has switched to the new one — verified on Ryan: 36
games, J3–J38, 247 points. The cache keeps one file per player and season, and
the script warns if the answer ever comes back for another season.

Matches are counted unless they name another competition: Biwenger stopped
expanding `match.competition`, and filtering on it read every player as zero
LaLiga minutes.

**The optimiser drifts towards whoever you did not measure.** Once a shortlist
has real totals, the unmeasured are scored on a calibrated projection, and the
winning fifteen fills up with them. Read the **Fuente** column of the result:
every `~` in the fifteen is a name to add to the next small measurement, then
re-run.

Then the tiers — the table the decision is made on (paths default to the
season folder):

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:tiers -- \
    --season 27-28 --real-points $D/27-28/datos/draft-real-points.csv \
    --exclude-file $D/26-27/exclusiones.txt --pick-position 3 \
    --history $D/26-27/datos/historial.csv --rivals-season 26-27
```

And the budget check:

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:archetypes -- \
    --season 27-28 --real-points $D/27-28/datos/draft-real-points.csv \
    --budget 50 --pick-position 3 --managers 7 \
    --exclude-file $D/26-27/exclusiones.txt --history $D/26-27/datos/historial.csv
# D=packages/biwenger_tools/.claude/skills/draft
```

The generator then ranks by the real total where it has one, and by a
**per-line calibrated** projection where it does not, measuring the factor from
the overlap in your own data rather than assuming one.

**Never shortlist more than the cap.** Biwenger allows ~500 requests per 8-hour
window **per account**, shared with the phone app — a sweep of the whole market
locked the entire league out mid-draft. 45 requests is 9%; the script refuses a
longer shortlist, goes sequential, caches to disk and stops at the first 429.

**Why 30-45 and not 15.** Querying only the players you already chose confirms
your own bias. Dmitrović was the *sixth* goalkeeper by projection and the
*first* by real points; Juan Iglesias was not in any draft and ended up captain.

Players with **no La Liga minutes last season** are written as `no_primera`
rows (🆕 in the tables, trusted least) rather than published as zero — the `seasons` block counts every competition,
so someone arriving from Ligue 1 or Segunda would otherwise read as a genuine
zero, which the optimiser would believe.

## Phase C — the adviser (interactive, not a script)

Work with the user over the refined data. Not a solver — each year is its own
case. **Iterate**: when a player falls (taken, or bad news), promote the next
candidate, fetch his real points too, and re-check budget and composition.
Steps:

1. **Start from `niveles.md`**, line by line: which tiers are thin, who in
   them is measured (`✅`) and who is still `~`. Then **build the 15** within
   budget — `archetypes.py` checks that it fits — respecting the composition rule: **some
   legal XI plus a bench of one keeper, one defender, one midfielder and one
   forward**. El once puede ser cualquiera de las catorce formaciones, `4-6-0`
   incluida, pero el banquillo se rellena entero — por eso hay dos porteros y
   un 4-6-0 lleva su delantero en el banquillo. Tras el draft se puede vender o
   recolocar lo que se quiera. Los multiposición cuentan en cada línea que
   pueden jugar — 107 de 553 traen `altPositions`. El bot lo valida en cada
   pick (`draft_composition_ok`).
   Favour points per round, but weigh value-per-€ for the mid/late picks.
2. **Top-5 = the base**: give each of the first 5 picks **3 alternatives** at
   the same price/points tier. The user picks 3rd in a snake of 7, so their
   global picks land at ~3, 12, 17, 26… — several tiers vanish between picks,
   which is *why* the top-5 need plan B/C (resilience, not predicting rivals).
3. **News due-diligence — BLOCKING, not optional.** Skipping it in 26/27 until
   the user asked mid-draft turned up three things no number could see: Marcos
   Alonso left out of the pre-season squad pending a renewal, Canales returning
   at 35 from three years in Liga MX, and Fortuño competing with the keeper who
   was meant to stay unclausable all season.

   **Empieza por el fichero del año pasado, y reevalúa cada línea.** Un motivo
   caduca más rápido que el jugador: el ascendido acumula minutos, el lesionado
   vuelve, el que estaba en guerra con su entrenador se queda sin entrenador.
   Búscalo en internet uno a uno — `archetypes.py` te los imprime al aplicarlos,
   así que los tendrás delante y no hay excusa.

   El fichero anota además **qué pasó con cada uno**, que es lo que dice cuánto
   pesar el veto:
   - **Nadie lo cogió** → el veto era compartido por los siete. Si el motivo se
     ha caído, ahí hay una ineficiencia: un jugador que la liga entera sigue
     recordando como problemático y tú ya has comprobado que no lo es. En el
     26-27 **Valverde** (SF 688) no lo cogió nadie en 105 picks por la guerra con
     Mourinho. Si eso se ha resuelto, es candidato a pick 1, no a descarte.
   - **Lo cogió otro** → duda del veto, no del rival. Marcos Alonso salió en el
     pick 22 pese a estar fuera de la lista de pretemporada.

   Y si vetas a alguien y luego lo fichas igual, **sácalo del fichero**: en el
   26-27 Canales estaba vetado y fue el pick 17, así que arrastrarlo habría
   descartado a un titular propio. Un veto que ignoras no es un veto.

   Record the findings in an `--exclude-file`, never in `--exclude`: a bare
   name records *that* somebody was dropped and never *why*, and next season
   nobody remembers whether it was an injury, a rumour or a dressing-room
   fight. Web-search each shortlisted
   player for red flags the price/points can't see — points reward last season,
   the news is about *this* one starting. Check for:
   - **Injuries / suspensions** (apercibido) and **transfer/exit rumours** (a
     player who leaves LaLiga is auto-sold per reglamento Art. 6).
   - **Coach changes / locker-room conflict** — a new manager can freeze or
     bench players regardless of last season's numbers (2026/27: Mourinho's
     Real Madrid cut-list — Rodrygo, Camavinga, Fran García… — tanked their
     minutes; Valverde's dressing-room fight + sale pressure made his 688 SF a
     trap). Web-search the club's manager + "bajas/descartes".
   - **Backward-looking scores**: a high SofaScore earned in a **different
     league** may not translate to LaLiga (2026/27: Aubameyang's 508 was from
     Marseille). Flag and discount these.
   - **Placeholder scores**: promoted-club players and new signings often carry
     JP's flat default, not a real score — see "JP placeholder scores" below.
     The generator drops them; if you re-add one by hand, treat him as unrated.
4. **Cap the club concentration** — by default the same
   `MAX_PLAYERS_PER_CLUB` (3) auto-bid and the trader apply all season, counted
   here on the whole fifteen. Nothing in the score sees it, but teammates lose
   the same win bonus on the same weekends. `--max-per-team 2` is stricter if
   you want it.
5. **Validate**: final 15 ≤ budget and composition-valid (eleven + a bench of
   every line) — warn on overspend.

## A mitad de draft, el pliego ya no vale — recalcúlalo

`plan.md` se escribe una vez y envejece con cada pick ajeno: a la
altura del pick 73 la mitad de sus nombres ya estaban cogidos y el gasto real no
se parecía al planificado. No decidas de memoria ni releyendo el pliego.

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:board -- \
    --season 26-27 --me Jorge --ranked draft-ranked.csv --budget 52
```

Solo lee (Firestore + el CSV). Saca tu plantilla con el gasto real, los picks que
te quedan, qué huecos de composición faltan, cuánto queda libre de cada banda y
los candidatos libres que **te caben** — el tope por línea ya descuenta lo que
tienes que reservar para los otros huecos obligatorios.

Ese último punto es el que se falla a ojo: con cuatro fichas pendientes y 3M, el
delantero de 2,5M que parece asequible deja el resto de la plantilla sin cerrar.

### El bucle, cada vez que te quitan a alguien

Cuatro pasos. Se repiten enteros por cada hueco, no una vez por draft:

1. **`board.py`** — qué te queda, cuánto puedes gastar y quién sigue libre.
2. **`risers.py`** — quién ha subido en el mercado real desde el congelado.
3. **`fetch_real_points.py --names "..."` sobre los candidatos de *ese* hueco.**
   10-15 peticiones, no las 45 del tope. Es lo que decide.
4. Recalcular el resto con el presupuesto que quede, y dar plan B y C.

**El paso 3 es el que se salta y el que más veces cambió la respuesta.** En el
26-27, en el pick 82, medir diez delanteros costó diez peticiones y tumbó las dos
opciones que parecían mejores: Villalibre no había jugado nunca en Primera e
Isaac Romero proyectaba 123 y tenía 77. El elegido acabó siendo Danjuma, que era
el cuarto por proyección. Seis peticiones más hicieron lo mismo con la defensa.

Dieciséis peticiones de 500. El miedo al 429 es a los barridos del mercado
entero, no a esto: **una lista corta y dirigida al hueco que vas a fichar es
siempre asequible**, incluso con el draft en marcha.

### Cuál de tus huecos va primero

No es el que más puntúa: es **el que tiene menos recambios bajo tu tope**. Con
`board.py` esto se cuenta, ya no se intuye — mira cuántos candidatos aceptables
quedan por línea dentro de lo que puedes pagar.

En el 26-27, con 3M y cuatro fichas: bajo 0,72M quedaba **un** medio útil (Neto)
y **cuatro** defensas. Aunque el defensa tocaba antes por orden, se adelantó el
medio: si cae Neto no hay sustituto, si cae un defensa hay tres detrás.

## The league scores "Personalizado", not SofaScore

**This is the biggest correction to the whole ranking, and it is easy to miss.**
JP's projection *is* SofaScore, and the league is not:

Read off the league's own configuration screen and implemented in
`scripts/fetch_real_points.py`:

```
Personalizado = SofaScore base
              + 1  played > 65 min      · + 1 win  · − 1 loss  (both > 65 min)
              + 2  clean sheet (GK)     · + 1 clean sheet (DF)
              − 1  yellow card          · − 1 penalty goal
              − 2  penalty missed
              + 2  GK assist            · + 1 DF assist
```

A keeper's **goal** adds nothing here: it is worth 6 and the SofaScore base
already pays 6. The annex's "+1 adicional" reads like an addition and is a
restatement — confirmed by the league owner, whose own screenshot of that row
carries the figure wrong. Neither control exercised it, since keepers do not
score.

**Verified to the point against two controls of different lines:** Vinícius Jr
`296 → 330` (forward) and Joan García `190 → 274` (goalkeeper). Biwenger's
per-match `star` flag is *not* the config's MVP bonus — adding it overshoots
both (345 and 277), so it is ignored.

Beware the shortcut that fits one control and fails the other: `SofaScore +
2×wins + 2×clean sheets` reproduces Joan García's 274 exactly and misses
Vinícius by 15. One control is never enough here.

Most of the bonus is **team property, not player property**. What follows:

- A Barcelona starter banks **+84 a season** for turning up; a promoted-club
  starter, ~+30. Fifty points of gap before anyone touches the ball.
- **Minutes are the gate.** Every play/win bonus needs *more than 65 minutes*,
  so a substitute collects almost none of them. Iago Aspas scored 143 points in
  32 appearances but started 10 and cleared 65 minutes eight times — his total
  looks like a bargain and does not transfer to a starting slot. Rank by
  `starts`, not by appearances.
- **Goalkeepers at defensively strong clubs are systematically underpriced.** A
  clean sheet barely moves a SofaScore rating but pays +2 here, so JP's number
  understates exactly the keepers this league rewards. In 26/27 this is what
  made Oblak (3,88M, Atlético) the pick over Joan García (10,12M) — same clean
  sheets, 6M cheaper.
- The captain doubles the bonus too, so a cheap full-back at a clean-sheet club
  beats a cheap forward of equal projection.

### Getting the real numbers

`GET /players/la-liga/{slug}?fields=*,reports(*)` (documented in
`docs/external/biwenger-api.yaml`) returns per-match `rawStats` with `win`,
`cleanSheet`, `minutesPlayed` and the base score — everything the formula needs.
`seasons(*)` gives season totals per scoring-system id (1 Marca, 2 SofaScore,
3 Picas, 5 media, 6 AS). **The league's own `scoreID: 100` is never one of those
keys** — no endpoint serves custom totals, the app computes them client-side.

> **Fetch the shortlist, never the database.** This endpoint is per-player, so
> the cost is one request per name — and the answer only ever needs the ~20
> players actually in contention for the remaining picks. Filter first (position
> gaps, price band, still available), then fetch.
>
> Pulling all ~550 in parallel got the whole league 429'd for hours **mid-draft**,
> including the user's own phone and, potentially, the bot's transfers. Hard
> rules: shortlist only, **sequential with a delay**, checkpoint to disk, and
> stop on the first 429 instead of retrying.
>
> **Con el draft en marcha se sigue midiendo, pero dirigido.** Lo que quemó la
> ventana fue el barrido paralelo del mercado entero, no el volumen. Diez o
> quince nombres, secuenciales y acotados al hueco que vas a fichar ahora mismo,
> son un 3% de la ventana y se hacen sin pensarlo: en el 26-27 dieciséis
> peticiones a mitad de draft cambiaron dos de los cuatro picks que quedaban. Lo
> que no se hace en vivo es refrescar la lista larga «por si acaso».

## Output

Simple + structured (not prose-heavy): the ranked CSV, then a compact squad
table (player · pos · price · pts · value/€ · no-data badge) with totals +
remaining budget, and a tight alternatives block for the top-5.

## Archetype generator

`scripts/archetypes.py --ranked <draft-ranked.csv>` builds and compares
squad-construction archetypes under the budget + composition rules, ranked by
**the whole fifteen plus the captain** ("Efectivo durable"); the XI-only figure
is reported alongside as the eleven's ceiling.

**Why the fifteen and not the XI.** Backtested on 26-27 — the August ranked CSV
re-run, each archetype scored on the season's real points after nine rounds:

| Arquetipo | Puesto por XI en agosto | Once + © real | Valor |
|---|:-:|--:|--:|
| Superestrella | 3º | **414** | −3,4M |
| 2 galácticos + despojos | 5º | 397 | −9,0M |
| Value-max | 4º | 360 | −2,7M |
| Columna vertebral | 6º | 347 | −9,0M |
| Once de gala (banco mínimo) | **1º** | 301 | −13,4M |
| Ultra equilibrio (3-4M) | 7º | 292 | −13,9M |

The build the XI metric liked best finished fifth of six: injuries and rotation
put the bench on the pitch. Ranked by the fifteen, the August order sat far
closer to how the season went. "Ultra equilibrio" was last in every reading and
lost the most value, so it is gone.

Two archetypes came out of the same backtest:

- **Portería fuerte** — forces the best-scoring keeper under 8M. A clean sheet
  pays +2 here and barely moves SofaScore, so the projection underprices him.
- **Revalorización** — lifts each player's score by half his price rise over
  the last `--momentum-days` (7) of `price_snapshots`. Manu, the only manager
  whose draft *gained* value in 26-27 (+1,67M), was also the best XI. A rise is
  the league buying him; it is evidence, not points, hence the half weight.

| Flag | Qué hace |
|---|---|
| `--budget 52` | En **millones**. Pasar euros es un error y falla en seco |
| `--exclude-file f.txt` | **El veto de noticias, con su motivo.** Un nombre por línea, tras `#` el porqué. Se versiona: el año que viene querrás saber *por qué* descartaste a alguien |
| `--history h.csv` | Modelo de disponibilidad de `availability_report.py`. Añade la columna **Vaciado** |
| `--exclude "n,n"` | Veto de la due-diligence de noticias (lesionados, sancionados, puntos de otra liga) |
| `--force "n,n"` | Arquetipo **a medida** alrededor de quien tú digas. Genera versión normal y banco mínimo |
| `--bets "n,n"` | Titulares baratos que una fuente de scouting anticipa. Su SofaScore es bajo porque no jugaron: se revalúan a `--bet-sf` (400) y salen marcados 🎲 |
| `--pick-position 3 --managers 7` | Añade el **plan de picks**: en qué turno global coger a cada uno |
| `--decision fichero.md` | Escribe además el **pliego de decisión**: los 15 en orden, alternativas para los 5 primeros y reglas de ejecución. Con `--force` sigue tu elección, no el ranking |
| `--keep-placeholder` | No descartar a los que JP puntúa por defecto |
| `--starts-penalty` | **Descuenta los totales de cameo.** `sf` es un total de temporada, y 143 puntos en 32 apariciones con 10 titularidades no se trasladan a un rol titular — pero en el ranking por defecto le ganan a un titular regular. Descuenta linealmente por debajo de 19 titularidades de 38; por encima no toca nada, y a quien no tiene datos medidos tampoco (un ascendido). **Apagado por defecto**: el draft es anual e irreversible, así que se usa para comparar los dos quinces antes de comprometerse con uno |
| `--max-per-team N` | Tope de jugadores por club, sobre los quince. Por defecto el de producción (`MAX_PLAYERS_PER_CLUB`, 3); `0` lo quita. Los bonus de victoria y portería a cero son de equipo |
| `--keep-unavailable` | No descartar a quien JP da lesionado, sancionado o sin partido |

Los otros dos scripts de la skill, que no son del generador:

| Script | Para qué |
|---|---|
| `board.py` | **A mitad de draft.** Qué tienes, qué te cabe y quién sigue libre, contra Firestore |
| `risers.py` | **Quién sube en el mercado real.** Dos exportaciones separadas unos días |

Escribe `analisis/arquetipos.md` y, con `--decision`, el pliego aparte en `plan.md`.

**Arranca siempre con el `--exclude-file` del año anterior.** `26-27/exclusiones.txt`
guarda los 19 descartes de aquel draft con su motivo. No es una lista negra: un
ascendido sin minutos en el 26-27 puede ser titular en el 27-28. Se lee el
motivo, se reevalúa el que haya cambiado y se arrastra el resto — que es la
diferencia entre empezar con el trabajo hecho y volver a tropezar con
Aubameyang.

## El mercado real, cuando el congelado ya no dice la verdad

`scripts/risers.py` compara dos exportaciones del mercado separadas unos días.
Pagas el precio congelado, pero el mercado real sigue moviéndose — y en
pretemporada se mueve **solo por demanda**, porque no se ha jugado nada. Un
precio que se dispara es la liga entera comprando a alguien que espera que sea
titular, que es justo lo que un total del año pasado no puede decirte.

```bash
# Sin exportar nada: los precios diarios que guarda el digest (60 días)
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:risers -- --days 7 --ranked draft-ranked.csv --max 2.55

# O, como antes, dos exportaciones separadas unos días
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:risers -- \
    --before ~/Downloads/primera-division.csv \
    --after "~/Downloads/primera-division (1).csv" \
    --ranked draft-ranked.csv --max 2.55
```

`--days` lee `price_snapshots` en Firestore (los escribe el digest diario, también
en pretemporada) y cruza por id con el CSV rankeado.

**Una subida es una pregunta, no una respuesta.** En el 26-27 los dos defensas
baratos que más subían, +101% y +90%, eran los dos que no habían jugado ni un
minuto en Primera: el Málaga acababa de ascender y la liga compraba un nombre que
no había visto jugar. Su SofaScore era real, pero de Segunda. Toda subida se
confirma con `fetch_real_points.py` antes de gastar.

### La llamada completa, tal cual se usó en el draft 26/27

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:archetypes -- \
    --season 26-27 --budget 52 --pick-position 3 --managers 7 \
    --exclude "Aubameyang,Soler,Kike Salas" \
    --bets "Fer Niño,Carlos Maciá,Riedel,Pablo Campos,Odysseas,Marc Bernal,Unai López,Adrián Niño,Julio Díaz" \
    --force "Dani Olmo" \
    --decision 26-27/plan.md
```

De dónde sale cada cosa, porque los nombres cambian cada año y lo que hay que
repetir es el **criterio**:

- **`--budget 52`** — 50M base + 2M de la Copa Castolo. Sale de
  `BUDGET_OVERRIDES` en `api/logic/draft.py`.
- **`--pick-position 3 --managers 7`** — tu puesto en el orden snake de la
  temporada (`core.constants.DRAFT_ORDER_NAMES`).
- **`--exclude`** — el veto de la due-diligence de noticias. Aquel año:
  Aubameyang (sus puntos eran de la Ligue 1 y fichaba por un recién ascendido),
  Carlos Soler (lesión de rodilla desde diciembre anterior, jugando en el
  filial) y Kike Salas (investigado por amañar tarjetas). Los tres tenían buena
  puntuación y los tres eran trampas.
- **`--bets`** — los tapados que Jornada Perfecta daba titulares en sus
  previas de pretemporada. Su SofaScore es bajo porque no jugaron, no porque
  sean malos.
- **`--force`** — la estrella elegida a mano. El generador proponía a
  Valverde, pero arrastraba la pelea con Mourinho y la presión de salida;
  Dani Olmo rendía casi igual (−6 puntos) por 0,34M menos y sin ese riesgo.

**The captain rule is decisive**, and it is now enforced in the ranking rather
than left to the reader. Biwenger rejects any captain priced ≥ 3M
(`_CAPTAIN_MAX_PRICE`), and the captain doubles points — so the most valuable
roster slot is the **best startable player under 3M**. What the generator bakes
in:

- Archetypes are ranked by **durable effective points** = squad SF + the SF of
  a captain who *starts* and *survives price drift* (< 3M, ≤ 2.5M buffer, and
  value-per-M ≤ 200). Raw effective points — any captain eligible today — are
  printed alongside as the optimistic bound. A build whose only sub-3M options
  are rockets or players pegged at the cap scores **zero** captain bonus,
  because within weeks that is exactly what it has.
- **The captain must be in the XI.** The generator picks the best formation
  among the shapes Biwenger accepts and looks for the captain only among those
  eleven, the same constraint production applies (`lineup.py`, `starters`). A
  5th-choice midfielder cannot be captain no matter how cheap he is.
- Every archetype gets a **captain-repair pass**: if it cannot field a durable
  captain, the generator swaps in the cheapest one that fits. The premium is
  ~10 SF out of ~7300, so there is no reason to run a build without an anchor —
  which is also why value-max and captain-anchor usually converge on the same 15.
- A build with **no player under 3M** has no captain at all and throws away
  ~one player's SF every week.

**JP placeholder scores.** JP hands out one flat score (400 in 2026/27) to
players it has no data for — promoted clubs and fresh signings. It is a
top-decile number attached to 1.5M players, so it poisons every cheap-heavy
archetype. The generator auto-detects the spike and **drops those players**,
listing them in the report; `--keep-placeholder` overrides, `--placeholder-sf N`
pins the value by hand.

The generator searches every legal fifteen by line — each formation plus its
bench of one per line, fourteen shapes. A shape the pool cannot fill to fifteen
is never the winner.

**Two keepers, and the second one is the cheapest on the board.** The draft
requires two; nobody fields the reserve, and a manager's only keeper cannot be
claused while a second one exposes both — so the generator buys him at the
floor price, never spends an upgrade on him, and he is **sold as soon as the
draft closes**. That is the same rule auto-bid and the trader enforce all
season.

The upgrade pass maximises the fifteen's total, not the XI's — deliberately,
for the reason the backtest above gives: the bench plays. "Once de gala (banco
mínimo)" is still there for whoever wants every euro in the eleven.

## Cuánto se vació su banda — y por qué eso no predice a un jugador

The optimiser builds the ideal fifteen as if every player were purchasable.
They are not — at position 3 of 7, nine leave the board between your first pick
and your second — so a plan without this correction is fantasy.

Close the previous draft with the machine-readable model and feed it back:

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:availability_report -- --season 26-27

# al año siguiente
... archetypes.py --history 26-27/datos/historial.csv ...
```

The **Vaciado** column then reports, for each planned pick, `gone/supply`: how
many of that line and price band had gone at that height last time, out of how
many exist. In bold, the band emptied completely.

**No lo conviertas en una probabilidad sobre el jugador.** Se intentó y salió
mal en el 26/27: el modelo marcaba 🔥 a Gerard Moreno en el pick 17 y el jugador
llegó libre al pick 74 sin que nadie lo cogiera. Tres razones, todas
estructurales:

- **Un draft consume un quinto del mercado.** 105 picks sobre 513 jugadores. Casi
  ninguna banda se agota, así que dividir por los que *acaban drafteados* en vez
  de por los que *existen* da «no queda ninguno» justo en las bandas que nadie
  quiere.
- **La banda alta no tiene techo.** `≥ 6M` mete a Gerard Moreno (6,61M) con
  Mbappé (24,69M): con 52M para quince fichas, los cuatro de arriba no los puede
  pagar nadie y siguen libres toda la noche.
- **Nadie compra una banda por orden de calidad.** De los cuatro delanteros
  `≥ 6M` que se fueron, el primero fue Oyarzabal (SF 306) y Gerard Moreno (578)
  se quedó. Ordenar por SofaScore no reproduce lo que hacen los rivales.

Lo que sí sirve la columna: ver de un vistazo que a tu pick 40 la banda `3–6M` de
defensas ya iba por la mitad. El «cuándo» por línea, no el «a quién».

## Tu posición en el snake cambia el plan

Con 7 presidentes y 15 rondas los huecos entre tus turnos dependen de dónde
piques, y eso cambia qué decisión tomas, no sólo cuándo:

| Posición | Huecos | Qué implica |
|---|---|---|
| 1-2 (arriba) | 11-3 alternos | Eliges primero pero esperas casi una ronda entera. Sales con el mejor del mercado y vuelves cuando ya han caído once |
| 3-5 (medio) | 9-5 / 7-7 | El caso peor: nunca eliges primero y nunca eliges dos seguidos. Hay que acertar el tier, porque entre turno y turno desaparece uno entero |
| 6-7 (abajo) | 1-13 alternos | Eliges **de dos en dos** (final de ronda + principio de la siguiente) y luego esperas trece. Puedes cerrar parejas complementarias — un portero y su suplente, dos centrales — pero pierdes tiers completos |

No es "más agresivo arriba y más conservador abajo". Es que **arriba compras
certeza y abajo compras combinaciones**: el último elige dos a la vez, así que
puede permitirse un plan que dependa de dos jugadores concretos; el de en medio
no, y necesita alternativas reales en cada tier.

Regla práctica en el medio: prioriza al que **no tenga sustituto equivalente**.
Si en tu tier hay tres jugadores parecidos, espera; si hay uno solo, cógelo ya.

## El histórico es la mejor fuente de "cuándo"

`{temporada}/historial.md` guarda cada draft pick a pick. Cotejar el 15 objetivo
contra el anterior es lo único que dice si el plan es realista: en el 25/26
Gerard Moreno se fue en el pick 7 y Marcos Alonso — que hoy costaría 3,32M — en
el pick 10. Un plan que los espere en el pick 40 es papel mojado.

**El cierre del draft es un paso a mano y hay que hacerlo el mismo día.** La api
cierra sola la puerta a `/pick` y `/deshacer` en el último pick, pero corre en
Cloud Run y no puede escribir en este repo: el histórico lo generas tú.

```bash
bazel run //packages/biwenger_tools/.claude/skills/draft/scripts:availability_report -- --season 26-27
```

Escribe `26-27/historial.md` (el draft de la liga), `26-27/mi-draft.md` (lo que
cogiste) y `26-27/datos/historial.csv` (el modelo que leen `tiers`,
`mock_draft` y `archetypes.py --history`). Son el único artefacto de esta skill
que sobrevive a la semana en que se usó: **haz `sync.sh push` en cuanto se
escriban**.

**Firestore solo tiene el 26/27 en adelante.** `draft/25-26/picks` está vacío, así
que el `.csv` de aquel año no se puede reconstruir y `--history` no tuvo
referencia en el 26/27. El primer año con modelo real es el 27/28; hasta
entonces, el `.md` del 25/26 es la única fuente del «cuándo».

## Reglamento anchors (stable rules)

15 players: some legal XI plus a bench of one per line; snake draft (round order reverses each
round); prices frozen to the export day; market closed during the draft;
**captain must cost < 3M** (Biwenger hard cap). Full text: the Lloros League
reglamento, Capítulo I.
