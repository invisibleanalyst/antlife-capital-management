# ACM-001 · Foundational portfolio simulator

Task 00.06 · 8 December 2026. All examples are synthetic.

## Run a comparison

Use Python 3.12 from the repository root. Each row is a consecutive calendar month. Supply decimal total returns and explicitly supply the cash return when cash is an asset. Supply the observed CPI level for that month or leave it empty. The first CPI base is the month before the first return.

```python
from src.simulator import Month, Portfolio, simulate

months = [
    Month("2025-01", {"market": -0.20, "cash": 0.0}, 102),
    Month("2025-02", {"market": 0.25, "cash": 0.0}, 105),
]
equity = simulate(months, Portfolio(100, {"market": 1}, {}), starting_cpi=100)
cash = simulate(months, Portfolio(100, {"cash": 1}, {}), starting_cpi=100)
print([point.wealth for point in equity.points])  # [80.0, 100.0]
print(equity.max_drawdown)  # approximately 0.20
print(equity.log_growth - cash.log_growth)  # 0.0
```

Compare paths using the same months, starting wealth and currency. Subtract log growth for a benchmark-relative comparison when both finish above zero. Compare ruin separately. For repeated horizons, `rolling_simulations` starts each window with the registered initial allocation and uses the CPI immediately before that window. Each window retains its applicable calendar rebalances. `expected_log_growth` combines scenario log growth with supplied probabilities and preserves negative infinity when a positive-probability scenario ends in ruin.

## Conventions to record with each experiment

- The initial allocation is already held at the starting valuation. Its acquisition cost and any final liquidation cost are outside the model. The portfolio drifts between scheduled rebalances. Rebalance at the start of a named month, before applying that month's returns.
- Rebalancing pays a flat rate per dollar bought or sold across non-cash assets. Cash is the settlement sleeve and incurs no direct trading cost. A switch between risky assets can generate both a buy and a sell. Solve for holdings that sum to post-cost wealth so that costs are paid from the portfolio. Turnover is traded notional divided by pre-trade wealth.
- This engine is long-only, fully funded and has no external cash flows. Shorting and leverage require a later specification. Once wealth reaches zero, it remains zero. The engine reports nominal drawdown and recovery using monthly valuations; a peak before the first return has a null month label.
- Real wealth uses endpoint CPI levels. A missing CPI level leaves the affected real figure blank while nominal compounding continues. This makes real terminal wealth possible across an internal CPI gap when both endpoints exist. Missing asset returns or nonconsecutive return dates raise errors.
- Record initial wealth, asset weights, dated rebalances, cost rate, CPI base, horizon, input hashes and code revision with the experiment. Use the prepared CSV as the source for constructing the monthly inputs after the Phase 0 gate is approved.

## Verification status

Run `python -m unittest discover -s tests -v`. The build checks cover hand-calculated synthetic compounding, cash-funded trading costs, drawdown and recovery, missing CPI, ruin, and rejection of missing calendar months. The [00.07 verification](simulator_verification.md) documents independent calculations, regression fixes and the expanded test suite.
