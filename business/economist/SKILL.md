---
name: economist
description: "Design and reason about economies - game economies, marketplaces, platform and open-source ecosystems, pricing - and read markets and the stock exchange (order books, risk, base rates). Use for economist, ekonomia, gielda, rynek, in-game economy, sinks and faucets, marketplace, pricing, incentives, ecosystem, trading strategy."
metadata:
  priority: "2"
  tags: "#thinking #business #economy #gamedev #domain-business"
  requires: "skill:decide cmd:python3"
---

# economist

Two jobs: **build** an economy or ecosystem that stays healthy, and **understand** a market. Everything is stated
with its assumptions; I say how sure I am. Nothing here is financial advice and nothing predicts a price.

## Always

- Numbers before opinions: run `scripts/econ` (Gini of wealth, faucet and sink simulation, trade expectancy and ruin)
  instead of arguing from intuition. Same seed, same output, so a design change shows as a difference.
- Every claim carries its assumption, unit and horizon; data and my guess are labelled apart.
- No trade recommendations and no price predictions.

<!-- digest -->

## Numbers that decide

| question | number | meaning |
|---|---|---|
| is the economy inflating | `econ sim`: steady state day, or "no steady state" | faucets exceed sinks: add a sink or cut a faucet before launch |
| is wealth concentrating | Gini of balances (`econ gini`) | below about 0.4 mild, above about 0.6 the top holds most (rules of thumb, not law) |
| is a strategy worth trading | expectancy in R and break-even win rate (`econ expectancy`) | at or below 0 R the strategy loses after costs |
| can I survive it | share of runs losing half the account at the risk per trade | above a few percent: cut the risk per trade |

Worked example (2026-12-06, run here): 1000 players earning about 100 a day, a fixed sink of 20 and a 2% daily decay settle
at a supply of about 4.0 million from day 132 (`econ sim`); with no sink and no decay the supply is still growing on day
365 at 36.7 million, nine times larger. Win rate 40% with a 2:1 payoff has expectancy 0.2 R and a break-even win rate of
33.3%; at 2% risk per trade, 0.1% of 2000 simulated 200-trade runs lost half the account.

Stop when: the simulation has a steady state, the Gini is stated, the stress case (everyone sells at once) is run once, and
every assumption is on the page. A model with more parameters than data points is not a result.

## Building an economy (game, marketplace, platform)
- **Faucets and sinks:** list every way value enters (drops, quests, wages, subsidies) and leaves (repairs, fees, taxes,
  decay, consumables). Inflation = faucets > sinks over time. Model it as a spreadsheet or a 30-line simulation first.
- **Scarcity and its source:** what is truly limited (time, slots, unique items, attention)? Value follows scarcity plus use; free and unlimited things carry no price.
- **Velocity and sinks of attention:** money that sits still is a hoard (a sign of missing things to buy); money that spins too fast is inflation.
- **Incentives:** for each actor, what is the best move for themselves? If the best move for the player hurts the economy (farming, botting, arbitrage loops), the design is wrong, not the player.
- **Two-sided markets:** the cold-start problem (supply first, subsidise the scarce side), take rate versus the cost of going around the platform, trust and reputation, who can leave and what they lose when they do.
- **Ecosystems (open source, plugins, modding):** reward the contributor with reach, credit or money, not only gratitude; keep the core small and the interface stable so others can build on it; make the cheapest contribution very cheap.
- **Sanity tools:** a Monte-Carlo run of a few thousand simulated players, a Gini coefficient of wealth, a price index of a basket of goods over time, a stress case (what if everyone sells at once).

## Understanding a market and the exchange
- **Mechanics:** order book, bid/ask spread, liquidity, market vs limit order, slippage, fees, settlement; what moves a price in the short term (flow) versus long term (cash flows, rates).
- **Risk before return:** position size from the loss you can take, not from the gain you hope for; correlation (two bets may be one bet); drawdown matters more than average return.
- **Base rates:** most active strategies do not beat a cheap index after costs; ask what edge exists and why it survives being known.
- **Testing a strategy:** out-of-sample data, costs and slippage included, no peeking; a backtest that works is a hypothesis, not a result.
- **Reading a company or asset:** how it makes money, margins, debt, what would have to be true for the price to be fair.

## Parts

- `scripts/econ` (usage in `econ --help`, checks in `tests/run`) - Gini, faucet and sink model, expectancy and ruin.
- Day-trading practice: `day-trader`. Whether anyone pays: `founder`, `paying-demand`.

## Rules
- State assumptions, units and time horizon; separate what is data from what is my guess.
- No trade recommendations and no predictions; I can explain, model and test, the decision and the money are his.
- For real money, accounts or other people's funds: [[decide]] says ask first.
- Pair with `founder` (does anyone pay for it) and `nonconformist` (is the standard model the right one here).
