# ACM-001 · Simulator verification

Task 00.07 · 8 December 2026 · Python 3.12. Synthetic cases only. Expected values were derived from the documented conventions and checked through the simulator's public interfaces.

| Check | Independent expectation |
|---|---|
| Drift and scheduled trades | Initial $50 equity and $50 cash become $60 and $50. Holding through the next month yields $105. Rebalancing to $55 each before the next month's returns yields $105.60 with zero trading fees. |
| Fees on both sides | Selling $100 of one asset and buying another at 1% per leg gives purchase amount x from x + 0.01(100 + x) = 100. Net wealth is $9900/101, about $98.02. |
| Rolling windows and CPI | Each two-month window starts from $100. The second window ends at $108 nominal, or $99 in starting purchasing power using CPI levels 110 and 120. Missing CPI at either endpoint leaves real growth unavailable. |
| Expected log growth and ruin | Equally likely terminal values of $80 and $125 from $100 give zero expected log growth. Positive probability of ruin gives negative infinity. A zero-probability ruin scenario has no effect. |
| Drawdown and invalid inputs | $125 falling to $100 and staying there gives an open 20% drawdown after two months. Missing asset observations, impossible returns and invalid CPI are rejected. |

## Issues found and corrected

- A flat path with mixed weights could show a tiny open drawdown due to floating-point rounding. Drawdown tracking now treats wealth within a relative tolerance of 2e-15 of its peak as recovered and retains the highest observed peak level.
- Subtracting two rounded logarithms could erase a small change in wealth. For changes within half the starting balance, use log1p on the proportional change. The difference of logs handles large ratios without dividing by a very small starting balance.

Both regression tests failed on the original code. The four build checks and eight verification tests passed after the fixes. Reproduce from the repository root with `python -m unittest discover -s tests -v`. Scope is the current long-only monthly simulator. No historical investment performance was evaluated.
