---
name: almgren-chriss-execution
description: The Almgren-Chriss optimal execution schedule, how to sell a large block over days trading expected cost against risk, with volatility and volume from live data. Use when the user asks how to slice a large order, TWAP versus front-loading or market impact.
---

# almgren-chriss-execution

## Who runs it

Robert Almgren and Neil Chriss.

## In their own words

> "We consider the execution of portfolio transactions with the aim of minimizing a combination of volatility risk and transaction costs"
> Almgren, Chriss, [Optimal Execution of Portfolio Transactions](https://www.smallake.kr/wp-content/uploads/2016/03/optliq.pdf)

## The rules

1. Liquidate X shares over time T in N slices of length tau. Price is an arithmetic random walk with volatility sigma; permanent impact is linear (gamma), temporary impact is linear (eta).
2. Minimise expected cost + lambda x variance. With eta_tilde = eta - gamma x tau / 2 and kappa_tilde^2 = lambda x sigma^2 / eta_tilde, kappa solves cosh(kappa tau) = 1 + (kappa_tilde tau)^2 / 2.
3. Holdings: x_j = sinh(kappa (T - t_j)) / sinh(kappa T) x X. Trade list: n_j = x(j-1) - x(j). Higher risk aversion front-loads the sales; the half-life of the trade is 1 / kappa.
4. sigma and average volume come from SPY (or `--universe TICKER`). gamma, eta and the fixed cost per share are assumptions you set in basis points (`--temp-impact-bps`, `--perm-impact-bps`, `--half-spread-bps`).

## Data

yfinance adjusted close and volume of the ticker.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/almgren-chriss-execution/strategy.py --universe SPY --days 5 --steps 20
```

## Read the output

This is an execution tool, so there is no return table. It prints the efficient frontier (expected cost, standard deviation, half-life per risk aversion), checks the formula against a simulation, and lists the first slices of the optimal and TWAP schedules.

## Source

Almgren, Chriss, "Optimal Execution of Portfolio Transactions", December 2000. https://www.smallake.kr/wp-content/uploads/2016/03/optliq.pdf
