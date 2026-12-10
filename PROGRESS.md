# Phase 00 progress

| Task | Status | Closure evidence |
|---|---|---|
| 00.01 Protocol | Approved | PROTOCOL.md and DECISIONS.md |
| 00.02 Research environment | Verified with limitation | Clean Linux environment install and in-process IPython notebook check passed. Separate Jupyter process verification is pending on a socket-enabled host. |
| 00.03 Data feasibility | Verified for descriptive scope | French and CPI files checked. October 2025 CPI gap documented. French commercial reuse and republication permissions unresolved. |
| 00.04 Data architecture | Done for initial sources | Reproducible monthly bundle, source fingerprints and missing CPI flags. See research/phase_00_infrastructure/data_architecture.md. |
| 00.05 Statistical framework | Done | Wealth and risk metrics, uncertainty and verdict rules, and experiment registration requirements. See research/phase_00_infrastructure/statistical_framework.md. |
| 00.06 Simulator | Done | Monthly Python engine and four passing synthetic smoke tests. See research/phase_00_infrastructure/simulator.md. |
| 00.07 Independent verification | Done | 12 checks passed after two numerical fixes. See research/phase_00_infrastructure/simulator_verification.md. |
| 00.08 Phase 01 registration | Done | Two locked descriptive experiments with hypotheses and supporting evidence. See research/phase_01_wealth/preregistration.md. |
| 00.09 Closeout | Approved | Technical gate reviewed for the two registered experiments. See research/phase_00_infrastructure/closeout.md. |

## Phase 01 · The Mathematics of Wealth

Phase 00 is closed. The initial Phase 01 batch is authorised for internal research. Execution began after Duane reviewed the outline.

| Task | Status | Evidence |
|---|---|---|
| 01.00 Verify pinned inputs | Done | Source and prepared output fingerprints matched the preregistration. |
| 01.01 Compare nominal compounding | Done | ACM-001-001 completed. |
| 01.02 Compare purchasing power and downside | Done | ACM-001-002 completed on 1,083 eligible ten-year windows. |
| 01.03 Synthesize findings and review the Phase 01 gate | Done | Initial benchmark batch complete. Phase 01 remains open. See research/phase_01_wealth/synthesis_and_gate_review.md. |
| 01.04 Compounding and volatility | Done | ACM-001-003 verified the effect of a fixed-mean spread on compounded wealth. |
| 01.05 Permanent loss, ruin and position size | Done | ACM-001-004 quantified how assumed odds and a wealth floor affect sizing in a synthetic scenario. |
| 01.06 Diversification, timing and costs | Done | ACM-001-005 compared policy mixes, timing, fees and realised inflation groups. |
| 01.07 Phase 01 closeout | Approved | Technical gate reviewed. See research/phase_01_wealth/closeout.md. |

## Phase 02 · The Origins of Investment Returns

Phase 01 is closed. Phase 02 is authorised. See the [task checklist](research/phase_02_replication/README.md). Task 02.00 is complete. REP-001 is first. Task 02.01 is complete. Task 02.02 preregistration is complete. See [REP-001 feasibility](research/phase_02_replication/02.01_equity_premium_feasibility.md). See [the scope and priorities](research/phase_02_replication/02.00_scope_and_priorities.md).

Tasks 02.03 and 02.04 are complete for REP-001. See [robustness results](research/phase_02_replication/02.04_REP-001_results.md). Next: 02.05, remaining studies.

02.05 is underway. REP-005 partially reproduced the selected findings. See [time-series momentum results](research/phase_02_replication/REP-005-results.md).

REP-002 completed as a directional portfolio-series check. See [value results](research/phase_02_replication/REP-002-results.md).

REP-003 completed as an operating-profitability proxy check and a comparison with the broader quality literature. See [profitability and quality](research/phase_02_replication/02.05_profitability_and_quality).

REP-004 completed as a directional check. See [cross-sectional momentum](research/phase_02_replication/02.05_cross_sectional_momentum).
