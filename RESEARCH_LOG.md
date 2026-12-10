# Research log

## 2026-12-07

Phase 00 / ACM-000-001 / tasks 00.01–00.03. Recorded Duane's approval, established repo records and opened the data audit. Examined Dartmouth French factor definitions and FRED CPI metadata. No returns analysis performed. Next: sample validation and reproducible environment setup.

Phase 00 / ACM-000-001 / tasks 00.02 and 00.03. Rebuilt a clean Python 3.12 environment using pinned Jupyter dependencies. Dependency checks, notebook format and in-process kernel execution passed. Native subprocess kernel startup failed under the execution host's local socket restrictions on both TCP and IPC. Validated French and FRED samples, checked source definitions and rights, and recorded counts and hashes. Missing October 2025 CPI affects two one-month real return calculations. No performance analysis was run. Next: data architecture and separate-process Jupyter check on a socket-enabled host.

## 2026-12-08

Phase 00 / ACM-000-001 / task 00.04. Built and verified monthly data preparation, SHA-256 provenance and CPI endpoint flags. Fresh official downloads matched the audited hashes. Two runs produced identical bundles, and synthetic input and overwrite checks passed. Recorded the verification manifest and documented the workflow. Next: task 00.05, statistical evaluation framework.

Phase 00 / ACM-000-001 / task 00.05. Documented wealth and risk metrics, evidence grading, dependence-aware inference, validation, and registration requirements. Reviewed preregistration, stationary bootstrap and finance multiple-testing literature. Numerical risk limits and test settings remain experiment-specific. No historical performance was evaluated. Next: 00.06, simulator.

Phase 00 / ACM-000-001 / task 00.06. Built the long-only monthly simulator with cash, dated rebalancing, self-funded trading costs, CPI endpoints, drawdowns, rolling windows and scenario-weighted log growth. Four synthetic smoke tests passed. No historical returns were simulated. Next: 00.07 independent verification.

Phase 00 / ACM-000-001 / task 00.07. Independently derived synthetic expectations for rebalancing, two-sided fees, CPI and rolling windows, ruin, drawdowns and invalid data. Fixed spurious rounding drawdowns and precision loss in log growth. Both regression checks failed before the fixes. All 12 checks passed afterwards. Next: 00.08, Phase 01 registration.

Phase 00 / ACM-000-001 / task 00.08. Registered two descriptive Phase 01 experiments and their sample-specific hypotheses. Pinned the verified inputs, selected horizons and benchmarks, documented CPI endpoint eligibility and set verdict rules. Linked the supporting source and simulator evidence. No historical performance was evaluated. Next: 00.09 closeout and approval.

Phase 00 / ACM-000-001 / task 00.09. Re-ran all 12 simulator checks against the registered repository revision using Python 3.12.16. Recorded evidence, resource requirements, scope and open limitations in the closeout report. Technical gate met for the registered internal descriptive batch. Formal approval pending. No Phase 01 experiment ran.

Duane approved the Phase 00 closeout and internal Phase 01 scope. Recorded approval and prepared the Phase 01 outline at his request. No Phase 01 experiments were run.

Phase 01 / tasks 01.00–01.01. Reproduced the pinned data bundle bit-for-bit and ran registered nominal comparison ACM-001-001. All terminal balances matched an independent direct product. Logged the results and adversarial findings. Next: 01.02, ACM-001-002.

Phase 01 / task 01.02 / ACM-001-002. Verified the pinned CSV and 1,083 eligible ten-year windows. Ran the registered real shortfall and nominal drawdown analyses, reproduced aggregate output byte-for-byte, cross-checked real balances and independently recalculated drawdowns. The registered historical claim is supported. Next: 01.03 synthesis and scope review.

Phase 01 / task 01.03. Synthesised both registered experiments and reviewed coverage against the programme mandate. Recorded outstanding work on volatility, ruin, sizing, diversification, investment frequency, costs and economic environments. The initial batch is complete and Phase 01 remains open. No new experiments were run.

Phase 01 / task 01.04 / ACM-001-003. Duane authorised the synthetic study. Committed registration before calculating results, independently checked five paths and recorded the verdict and limitations. Next proposed study: 01.05.

Phase 01 / task 01.05 / ACM-001-004. Registered a synthetic default model, enumerated 1,024 paths per scenario, checked analytical expected log growth and ruin, and recorded both unconstrained and floor-constrained sizing across four probability assumptions. No market data were used. Next proposed study: 01.06.

Phase 01 / task 01.06 / ACM-001-005. Registered before evaluating and ran the matched 1,084-window historical comparison. Verified source fingerprint and buy-and-hold decomposition, ran independent synthetic timing checks, and reported growth and drawdown trade-offs, fees and inflation groups. Next: 01.07 phase closeout.

Phase 01 / task 01.07. Confirmed five completed experiments, reconciled the full Phase 01 mandate and documented the evidence and limitations in the closeout report. Technical gate met for the documented scope. Duane's progression approval is pending. No Phase 02 research was run.

Duane approved the Phase 01 closeout and Phase 02 entry. Recorded the decision and the Phase 02 work outline. No replication has run.

## 2026-12-09

Phase 02 / task 02.00. Mapped eight return topics to published studies and candidate datasets. Prioritised the Jordà et al. equity-versus-bill comparison for data and method verification. No replication calculations ran.

## 2026-12-10

Phase 02 / task 02.01. Verified the authors' Dataverse archive, checked Stata inputs and table code, and reproduced published sample counts without computing returns. Next: 02.02 preregistration.

Phase 02 / task 02.02. Froze the six Table II mean cells, sample counts, source hashes, computation method and verdict rules for REP-001. No replication was run. Next: 02.03.

Phase 02 / task 02.03. Reproduced all six registered Table II means and both counts. Fixed a single-precision arithmetic issue without changing the registered method. Full and second-panel arithmetic premiums were positive. Next: 02.04 robustness.

Phase 02 / task 02.04. Registered and ran REP-001 sensitivity checks. The historical premium remained positive across all registered aggregate variants. Preserved country results and recorded limits. Baseline and repeated-run output checks passed. Next: 02.05.

Phase 02 / task 02.05 / REP-005. Recalculated the pinned AQR factors. Both crisis directions matched, while the Figure 3 endpoint missed the registered range. Verified the published visual, checked the compounding and recorded the unresolved discrepancy. Next: REP-002 value.

Phase 02 / task 02.05 / REP-002. Preregistered and ran a directional French book-to-market decile check. Original-period direction held. Weighting methods gave opposite signs from 2008 through 2025. Recorded the chart, aggregate results and limits of the proxy comparison. Next: REP-003.

Phase 02 / task 02.05 / REP-003. Preregistered and ran the operating-profitability proxy, compared definitions against gross profitability and composite quality, and saved the chart and repeated-run output. Next: REP-004.

Phase 02 / task 02.05 / REP-004. Registered and checked the French prior-return decile series. Original-period direction held, later gaps narrowed, and severe monthly reversals were recorded. Next: REP-006.
