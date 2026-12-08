# ACM-001 · Phase 01 closeout

8 December 2026 · Task 01.07 · Technical gate met for the Phase 01 research scope. Duane approved closing and advancing on 8 December 2026.

The programme asks Phase 01 to quantify how wealth grows, how capital is lost and what alternative investment decisions would have delivered. The governing objective remains to maximise E[ln(W(T) / W(0))] subject to registered loss, liquidity, leverage and other risk constraints.

| Task | Evidence and consequence |
|---|---|
| 01.00 Data readiness | Verified the registered input fingerprints. The historical comparisons use 1,203 months, July 1926 to September 2026, of U.S. benchmarks. |
| 01.01 Compounding and opportunity cost | Stocks finished ahead of Treasury bills in 938 of 1,084 ten-year windows. Median nominal balances per $100 were $288.63 and $129.41 respectively. Reported arithmetic and geometric rates and matched holding periods. [ACM-001-001](ACM-001-001.md) |
| 01.02 Purchasing power and recovery | Stocks and bills finished below starting purchasing power in 12.4% and 47.0% of 1,083 ten-year windows. The deepest measured equity drawdown was 83.65%, with 185 months from peak to nominal recovery. Reported real wealth distributions and the missing CPI exclusion. [ACM-001-002](ACM-001-002.md) |
| 01.03 Initial gate review | Identified what the first two experiments established and specified the follow-on work. [Synthesis](synthesis_and_gate_review.md) |
| 01.04 Volatility and compounding | At the same 5% simple average, $100 finished at $110.25 in the steady two-period path and $80 in the widest-swing path. [ACM-001-003](ACM-001-003.md) |
| 01.05 Permanent loss, ruin and sizing | Explicit zero-recovery defaults distinguish loss of a stake from portfolio ruin. The illustrative wealth floor changed the best tested stake from 20% to 5%, and weaker odds lowered the unconstrained Kelly stake. [ACM-001-004](ACM-001-004.md) |
| 01.06 Diversification, timing, costs and inflation | The annual 60% stock / 40% bill mix with an illustrative trade fee had smaller maximum drawdowns in all 1,084 paired windows and lower average log growth than stocks alone. Compared holding versus resetting, monthly versus annual fees, deployment of prefunded cash, correlation across date splits and outcomes by realised inflation. [ACM-001-005](ACM-001-005.md) |
| 01.07 Gate review | Confirmed all five experiments are marked complete and reviewed the records against the research mandate. Approval remains pending. |

## Adversarial Findings

The individual reports contain the supporting and challenging source searches. The stock/bill results describe overlapping U.S. historical windows and gross research benchmarks with only specified example fees. Inflation groups use prices observed over the holding period and cannot be used as advance signals. Month-end drawdowns can omit deeper intramonth losses. The 60/40 mix reduced nominal drawdown but lost purchasing power more frequently than stocks alone in the higher-inflation group. The ruin and position-sizing exercises rely on synthetic defaults, probabilities and independence. They establish model behaviour and do not estimate real market ruin probabilities. The timing test used cash available at inception and idle cash yielding zero. An income-funded contribution plan would be a different question. Kenyan purchasing power, live implementation costs, additional asset classes and security-level permanent loss require different data and work.

## Decision recorded

The completed studies provide a reproducible baseline for wealth growth, capital loss and the opportunity cost of alternative choices within the documented scope. No investable edge or portfolio allocation has been validated. The Jupyter subprocess check and French commercial-use and redistribution permissions remain open. The existing Python workflow supports eligible internal analysis.

Duane approved closing Phase 01 and opening Phase 02, The Origins of Investment Returns, for internal research. Phase 02 starts by prioritising documented return phenomena, checking source and replication feasibility, and registering the first replication before examining its results. Preserve existing results and their scope. Approval is recorded in DECISIONS.md.
