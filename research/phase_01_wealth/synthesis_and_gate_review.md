# ACM-001 · Phase 01 synthesis and gate review

8 December 2026 · Task 01.03 · Phase 01 remains open.

## What the two experiments established

| Observation | U.S. equity benchmark | U.S. Treasury-bill benchmark |
|---|---:|---:|
| Median nominal wealth after ten years per $100 | $288.63 | $129.41 |
| Median ending purchasing power per $100 over ten years | $211.44 | $102.77 |
| Ten-year starts ending below initial purchasing power | 134/1,083 (12.4%) | 509/1,083 (47.0%) |
| Deepest nominal month-end drawdown | 83.65% | 0.09% |

Equities finished ahead of bills in 938 of 1,084 nominal ten-year windows. The geometric mean of the matched equity-to-bill ending wealth ratios was 1.949. The positive mean log advantage and lower real shortfall frequency held in both prescribed splits. At the deepest equity drawdown, the benchmark took 185 months from its peak to regain that level in dollars. Purchasing power at the end and losses along the way answer different capital-preservation questions. [Nominal comparison](ACM-001-001.md) · [Purchasing power and downside](ACM-001-002.md)

## Adversarial Findings

This synthesis carries forward the primary-source searches and contrary evidence recorded in the two experiment reports. Windows share months. The sample covers one market, the benchmarks are gross research series, the methodology and bill source evolved, and CPI represents a U.S. basket. Monthly valuation misses intramonth losses. The results describe the pinned historical sample and supply no independent forward validation or feasible allocation under Antlife's risk constraints. Neither benchmark hit zero in these simulations. The test design cannot establish the chance of ruin or whether an underlying loss was permanent. A historical peak recovery records the return to a previous valuation and carries no implication for when future losses will recover.

## Coverage against the Phase 01 mandate

| Mandate | Evidence and remaining work |
|---|---|
| Arithmetic and geometric growth | Measured for both benchmarks. A controlled comparison at the same arithmetic mean would isolate how variable returns change compounding. |
| Terminal wealth, passive comparisons and opportunity cost | Covered on matched U.S. windows at one, five and ten years and two calendar splits. The existing splits cover dates and do not classify economic environments. Define any economic regimes before testing. |
| Drawdowns, permanent loss and ruin | Nominal drawdowns, recovery and real terminal shortfalls measured. Permanent economic impairment and ruin still need an explicit model, including thresholds and scenario probabilities. |
| Kelly criterion and capital constraints | Open. Demonstrate position sizing and sensitivity to uncertain probabilities and required risk limits with declared scenarios. |
| Diversification, correlation, investment frequency and costs | Open. Compare fixed equity and bill allocations, holding versus rebalancing and stated transaction costs. Specify whether investment frequency refers to new contributions or trading. For contributions, specify an equal funding budget and cash timing before defining a comparable log-growth objective. |

## Proposed remaining tasks

| Task | Purpose |
|---|---|
| 01.04 Compounding and volatility | Use controlled return paths with the same arithmetic mean. Compare compounded wealth and show the sensitivity to dispersion. |
| 01.05 Capital loss, ruin and position size | Use transparent scenarios for default or write-off, insolvency or a capital floor, and Kelly sizing. Compare wealth growth at different doses of risk and test sensitivity to the assumed odds. |
| 01.06 Diversification, timing and costs | Preregister portfolio mixes, correlations, contribution or rebalance timing and costs. Compare them on matched dates and funding terms. Specify the economic environment comparisons here or in a separate registration if needed. |
| 01.07 Phase 01 closeout | Reconcile the evidence against the full mandate, log unresolved limits and request a phase progression decision. |

These are proposed work items. Register each study's assumptions, benchmarks and verdict rules before execution. The already-viewed U.S. windows remain descriptive if reused. The initial approval covered the two completed experiments. Confirm the follow-on scope before executing it. The objective remains maximise E[ln(W(T) / W(0))] subject to registered capital preservation, liquidity, leverage and other risk constraints.
