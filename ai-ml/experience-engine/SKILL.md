---
name: experience-engine
description: >-
  Game design, critique, systems architecture, balancing, narrative/agency, multiplayer Yomi,
  motivation/retention, UI/game-feel, market positioning, and agile iteration methodology distilled
  from Tynan Sylvester's "Designing Games: A Guide to Engineering Experiences" (《体验引擎：游戏设计全景探秘》).
  Use this skill whenever the user asks to design a game or game mechanic, review a GDD/prototype,
  diagnose boredom/difficulty/balance/pacing/flow issues, design narrative or player agency, build
  PvP game-theory or Yomi mind-games, evaluate retention/dopamine loops or monetization ethics,
  improve UI/HUD clarity or control feel/latency, craft a market value curve, plan playtesting/greyboxing/
  dependency stacks, or solve game-team process, authority, and studio climate problems.
  当用户请求进行游戏立项构思、核心玩法/机制设计、GDD或原型评审、手感/节奏/心流/难度诊断、叙事与代理权设计、
  数值与策略平衡、多人博弈与心理战、激励留存与商业化伦理审查、UI/信号噪声优化、市场定位与价值曲线分析、
  灰盒测试与迭代规划、依赖堆栈拆解或游戏研发团队管理决策时，激活此 Skill。
license: MIT
metadata:
  author: Justin-sky
  version: "1.1.0"
  inspired-by: "Designing Games: A Guide to Engineering Experiences (Tynan Sylvester)"
---

# The Experience Engine: Full-Spectrum Game Design Methodology

This skill distills all three parts and 17 chapters (including Part III's introduction and epilogue) of Tynan Sylvester's *Designing Games: A Guide to Engineering Experiences* into an **executable system for game design, critique, systems architecture, and studio decision-making**.

> **Core Axiom**: A game is not a fixed playback medium (like a film or novel) — it is an **Experience Engine**, an artificial system engineered to produce human emotion. Every design analysis must trace down the indirect causal chain to real emotion inside the player's mind:
> `Fiction-Wrapped Mechanics (Mechanics + Fiction) × Player Interaction → Events → Shifts in Human Values → Subconscious Emotional Triggers → Micro/Macro Emotions & Flow`

---

## Progressive Disclosure Routing Table

**Load only the reference playbook(s) needed for the active task.** Never load all 10 files upfront.

| User Scenario / Problem Domain | Priority Reference Playbook | Core Models & Frameworks |
| :--- | :--- | :--- |
| Emotional experience, core loop, fiction vs. mechanics, atmosphere/pacing, flow & immersion, player feedback misattribution | [01-experience-engine.md](./references/01-experience-engine.md) | Indirect causal pipeline, Human Values, Emotional Black Box & Misattribution, 12 Basic Emotional Triggers, Fiction Layer, 2D Emotion Space, Flow, Two-Factor Immersion Formula |
| Mechanic elegance audit, feature cutting/complexity reduction, skill floor/ceiling, onboarding/difficulty curve, failure penalties | [02-elegance-and-skill.md](./references/02-elegance-and-skill.md) | Elegance ratio, Emergent Elegance, 9 Heuristics for Smelling Elegance, *SC2* Predator vs. Hellion geometry audit, Skill Range, 5 Extension Levers (Self-Reinvention / Elastic Challenge / Invisible Training / Emotional Maintenance / Difficulty), Failure Traps |
| Narrative architecture, environmental storytelling, emergent story, branching explosion, player vs. character motivation conflict, desk-jumping | [03-story-and-agency.md](./references/03-story-and-agency.md) | 4 Narrative Tools (Hard Scripting / Soft Scripting / World Narrative / Emergent Story), Delusion / Signposting / Abstraction / Recording / Exposition, 6 Story Topologies, 4-Tier Desk-Jumping Fixes, Human Interaction Breakthroughs, *Fallout 3* Dissection |
| Decision quality, AI predictability, information scarcity/overload, flow breaks, balancing, degenerate strategies | [04-decisions-and-balance.md](./references/04-decisions-and-balance.md) | Feeling the Future, Information Balance & 4 Hiding Methods, Fictional Ambiguity & Metagame Info, Leaky Teacup & 5-Tier Decision Spectrum, Fair vs. Depth Balance, Strategy Degeneration, Target Skill Tier Selection, 5 Balancing Methods |
| PvP/co-op counter systems, payoff tables, mind-games (Yomi), high/low TTK design, AFK/griefing/skill disparity | [05-multiplayer-and-yomi.md](./references/05-multiplayer-and-yomi.md) | Payoff Matrices, Nash Equilibrium, Rock-Paper-Scissors & Matching Pennies, Mixed Strategies, 5 Yomi Fuzzy Boundaries, High-Lethality Law, Goal Divergence / Griefing / Skill Disparity Countermeasures |
| Retention, gacha/loot/quest cadence, dopamine vs. fulfillment & ethics, HUD clarity, onboarding, game feel & frame-rate latency | [06-motivation-and-interface.md](./references/06-motivation-and-interface.md) | Wanting ≠ Liking, 6 Reinforcement Schedules (FR/VR/FI/VI/DRL/DRH) + Layered/Emergent Schedules & Shelf Moments, Extrinsic Crowding-Out, Reward Alignment, Player's Remorse, Symbolic Vocabulary, Visual Hierarchy, Variable Redundancy, Indirect Control, Game Feel & 60fps Latency Budget |
| Concept positioning, competitive analysis, indie breakout strategy, naming/marketing expectations, business model constraints | [07-market-and-positioning.md](./references/07-market-and-positioning.md) | Design Purpose, Winner-Take-All & Matthew Effect, Innovator's Dilemma, Blue Ocean Niches, Value Curve, Tall Thin Spike vs. Short Wide Stump, Confirmation Bias & Expectation Setting |
| GDD sizing, prototyping/greybox cadence, playtesting protocols, creative blocks, scheduling & core gameplay extraction | [08-iteration-and-knowledge.md](./references/08-iteration-and-knowledge.md) | Borrowed & Innate Assumptions, 5 Iron Laws of Planning Horizons, 5 Over-Planning Biases (90% → 30% calibration), Silent Observation Playtesting Protocol, Greybox Discipline & Premature Production, 9 Knowledge Cards & Organic Process, Dependency Stack ($p^n$ cascading uncertainty) & 95% Core Gameplay Subtractive Test |
| Cross-discipline collaboration, micromanagement/authority, bonuses & studio climate, pre-ship crisis decisions, designer growth | [09-team-decisions-and-values.md](./references/09-team-decisions-and-values.md) | Taylorism vs. Distributed Mind, Natural Authority & Communicating Intent, Failure of Extrinsic Rewards, Creative vs. Fear Climate Matrix, 3 Social Drives & Progress Principle, 8 Decision Effects Matrix, 4 Core Values (Openness / Candor / Humility / Hunger) |
| Rapid structured audit report using ready-made checklists | [10-diagnostic-checklists.md](./references/10-diagnostic-checklists.md) | 6 Ready-to-Use Scenario Diagnostic Checklists |

---

## Six Executable Workflows

Identify the workflow matching the user's request, read its designated `references/` playbook(s), and execute:

### Workflow 1: Concepting, Positioning & Core Loop Architecture
*Load: `01`, `07`, `08`, `10` (Checklist 1)*
1. **Define Emotional Targets & Atmosphere**: Specify concrete micro-emotion palettes (never vague "fun") and pass the **One-Minute Static Test** for ambient mood.
2. **Plot a Competitive Value Curve**: Benchmark 4–6 real competitors, lock 1–2 uncontested **Tall Thin Spikes**, and explicitly list **cut secondary values** to avoid becoming a **Short Wide Stump**.
3. **Run the 95% Core Gameplay Subtractive Test**: Strip away peripheral features to isolate 3–5 atomic elements forming a playable minimum loop.
4. **Build the Dependency Stack & Backlog**: Map hard foundational dependencies, compute cascading uncertainty ($p^n$), and sequence greybox validation bottom-up.
5. **Align Upstream Expectations**: Verify that title, theme, marketing tone, and business model reinforce the same player mental model.

### Workflow 2: Mechanic Elegance, Skill Curve & Game Feel Audit
*Load: `02`, `04`, `06`, `10` (Checklist 2)*
1. **9 Heuristics for Smelling Elegance Scan**: Flag isolated gimmicks, role overlap, scale mismatches, and "20-foot rocket boots" level-design restrictions.
2. **Skill Range & Failure Audit**: Map skill floor/ceiling, the **Self-Reinvention** ladder (Manual → Situational → Psychological), elastic success/failure, and failure traps (especially death spirals, soft-locks, and hard walls).
3. **Information Balance & Second-by-Second Flow Trace**: Locate information starvation/overload and flow breaks caused by hard locks or transition animations.
4. **Interface & Input Audit**: Inspect graybox-to-art visual noise, dynamic visual hierarchy, dual-channel variable redundancy, same-finger input exclusivity, and frame-rate latency budgets.

### Workflow 3: Narrative Architecture & Player Agency Review
*Load: `03`, `01`, `10` (Checklist 3)*
1. **Match the 4 Narrative Tools**: Check whether flow-breaking Hard Scripting can be replaced by Soft Scripting, World Narrative, or Emergent Story.
2. **Topology & Combinatorial Explosion Audit**: Eliminate $2^n$ branching trees in favor of Hub-and-Spoke, Side-Quest + Convergence, or *Mass Effect 2* hybrid structures; switch open worlds to interruptible wave pacing.
3. **Agency & Desk-Jumping Governance**: Find motivation fractures between player and character; resolve via priority order (**gameplay goal alignment → diegetic table removal → benign neglect → avoid brute-force lockout**); evaluate humor as a pressure valve and bug shock-absorber.

### Workflow 4: Balance Audit & Multiplayer Game Theory / Yomi Design
*Load: `04`, `05`, `10` (Checklist 4)*
1. **Declare the Target Skill Tier** (pro esports vs. mid-tier discovery) and audit for degenerate strategies.
2. **Atomic Game-Theoretic Modeling**: Write core interactions as payoff matrices, eliminate single pure Nash equilibria (3-option RPS for symmetric, 2×2 Matching Pennies for asymmetric), and verify mixed-strategy expected values.
3. **Inject Yomi Fuzzy Boundaries**: Layer continuous strategy blending, context-shifting payoffs, information acquisition/denial/deception, ≤4-player local combat isolation, and play-style-matched lethality (TTK).
4. **Chaos Tolerance & Anti-Griefing**: Eliminate divergence between metagame stats and match win goals, block griefing via the **Griefer Fun × Victim Cost** matrix, and build **"share victories, don't share collapses"** pub-team resilience.

### Workflow 5: Motivation, Retention Loops & Ethics Review
*Load: `06`, `01`, `10` (Checklist 5)*
1. **Separate Dopamine (Wanting) from Fulfillment (Liking)**: Audit for **Player's Remorse** risks.
2. **Audit Explicit & Emergent Reinforcement Schedules**: Spot **Shelf Moments** caused by fixed-ratio/fixed-interval schedules, design staggered overlapping tracks, and close solo-grinding synchronization exploits.
3. **Prevent Extrinsic Crowding-Out**: For creative, exploratory, or social play whose genuine intent cannot be cleanly measured, strip crude numeric rewards that distort behavior or build high-precision alignment detectors.

### Workflow 6: Production Process, Playtesting & Studio Decisions
*Load: `08`, `09`, `10` (Checklist 6)*
1. **Calibrate Assumptions & Planning Horizons**: Purge borrowed assumptions from film/architecture, match planning horizon to originality and phase, and counter over-planning with the **"90% confidence ≈ 30% actual hit rate"** reality check.
2. **Design Greybox & Playtesting Protocols**: Prevent **Premature Production**; produce protocols with silent-observation rules, tester stratification (**Kleenex** / mid-core / expert), stop criteria, and non-leading debrief scripts.
3. **Select from the 9 Knowledge Cards**: Match the biggest active unknown to the cheapest, fastest knowledge tool (playtest, metrics, debate, concept art, contemplation, custom tools).
4. **Team Authority & 8-Effect Complex Decisions**: Replace micromanagement and extrinsic bonuses with **Natural Authority + Communicating Intent + Progress Principle + Creative Climate**; run the **8 Decision Effects Matrix** on high-stakes cross-discipline changes, preferring a **1-day low-cost information probe** over blind executive calls.

---

## Output Quality Standards (The 5 Iron Laws)

Enforce all five disciplines on every response:

1. **Anchor Every Verdict in Emotion**: Never list isolated mechanic or numeric tweaks — state which **Human Value** shifts, what specific **micro/macro emotion** fires, and how **Flow** changes.
2. **Expose Explicit Tradeoffs**: There are no free lunches. Every recommendation must declare its hidden tax (dev cost, cognitive load, balance coupling, fictional friction, or team/political effects).
3. **Match the User's Language with Canonical Terminology**:
   - **English requests**: Reply in pure, crisp canonical English (zero Chinese leakage).
   - **Chinese requests**: Reply in fluent Chinese using canonical 《体验引擎》 terms with English originals in parentheses on first mention (see the compact anchor table below).
   - **Other languages**: Reply in the user's language while preserving canonical English game-design terminology in parentheses.
4. **Separate Feeling from Confabulation**: Apply the **Emotional Black Box / Emotional Misattribution** lens and **WYSIATI** to player/tester feedback — trust *what* players felt, distrust *why* they claim they felt it, and probe underlying mechanic, information, or expectation root causes.
5. **Map ≠ Territory**: Explicitly flag recommendations as falsifiable hypotheses, and always close with the **cheapest, fastest greybox experiment or silent playtest observation** to verify them (practicing Openness, Candor, Humility, and Hunger).

---

## Compact Canonical EN ↔ ZH Anchor Map (For Chinese Replies Only)

When responding in Chinese, stay consistent with these canonical 《体验引擎》 translations:

| Canonical English | 《体验引擎》中文标准译名 | Canonical English | 《体验引擎》中文标准译名 |
| :--- | :--- | :--- | :--- |
| Experience Engine | 体验引擎 | Tall Thin Spike / Short Wide Stump | 又高又细的钉子 / 矮树桩 |
| Emergent Elegance | 浮现的优雅 | Value Curve | 价值曲线 |
| *SC2* Predator vs. Hellion | 《星际争霸 2》掠夺者 vs. 恶火 | Dependency Stack | 依赖堆栈 |
| Emotional Black Box / Misattribution | 情感黑盒 / 情感错位 | Premature Production | 早产型创作 |
| Self-Reinvention | 自我再造 | Kleenex Tester | 舒洁测试者 |
| Soft Scripting / World Narrative | 软脚本 / 世界性故事 | Shelf Moment | 尘封时刻 |
| Desk-Jumping | 跳桌行为 | Player's Remorse | 玩家悔恨感 |
| Leaky Teacup | 漏水茶杯 | Natural Authority | 自然权利 |
| Yomi (Mind-Games) | 心理战（Yomi） | 8 Decision Effects Matrix | 8 大决策效应矩阵 |
