# ACM-001 · Phase 00 closeout

8 December 2026 · ACM-000-001 · Technical gate met for the two registered descriptive experiments. Duane approved the closeout on 8 December 2026. Phase 00 is closed.

The objective remains to maximise E[ln(W(T) / W(0))], subject to registered capital-preservation and other risk constraints.

| Task | Completion evidence |
|---|---|
| 00.01 Protocol | Duane approved the [governing protocol](../../PROTOCOL.md) on 7 December. It includes preregistration, adversarial review and simulation-only research. |
| 00.02 Environment | The [documented setup](../../README.md) was reproduced in a clean Python 3.12 environment. The synthetic notebook passed with the in-process IPython kernel. |
| 00.03 Data | The [feasibility audit](ACM-000-001.md) verified the French market and Treasury-bill research returns and FRED CPI for the registered descriptive scope. |
| 00.04 Preparation | The [pipeline](data_architecture.md) produced identical files on two runs and recorded hashes, coverage and CPI endpoint flags in the [manifest](../../data/metadata/acm-000-001-2026-12-08.json). |
| 00.05 Evaluation rules | The [framework](statistical_framework.md) defines wealth, downside, benchmarks and what counts as evidence. |
| 00.06 Simulator | The [monthly engine](simulator.md) supports cash, compounding, rebalancing, costs, CPI endpoints and recovery calculations. |
| 00.07 Verification | [Hand-calculated cases](simulator_verification.md) found two numerical issues, which were fixed. All 12 tests passed again on Python 3.12.16 against repository revision 4a15552a315927d02f55534e61bec6cedaedd638. |
| 00.08 Registration | [Two experiments](../phase_01_wealth/preregistration.md) are registered with supporting evidence and locked pending approval. |
| 00.09 Closeout | This report records the technical decision and requests formal approval. |

## Data and resources

The first batch uses 1,203 consecutive months of nominal research returns, July 1926–September 2026. Missing October 2025 CPI leaves 1,201 months with both one-month endpoints and excludes one registered 10-year real-wealth window. Keep all nominal months and use observed CPI endpoints only.

The registered scope requires Python 3.12, local access to the pinned provider snapshots and the private GitHub repository. No paid data is needed for this batch. At execution, verify the exact snapshot and processed file fingerprints before calculating outcomes. Provider links can return newer versions. Resolve any mismatch through versioned registration first.

The separate-process Jupyter check remains open because the execution host blocks local sockets. The tested Python command-line path is sufficient for the two registered experiments. French commercial-use and redistribution rights remain unresolved. Keep provider files and derived return series out of Git and the research internal. Confirm rights before broader use.

## Adversarial Findings

The source audit's supporting and challenging searches identified benchmark construction changes, the CPI gap and scope limits. These are material to interpretation. The French market series represents a research benchmark, and the first batch assumes no added fees or taxes. Overlapping historical windows share observations, and all evidence comes from one market and one currency. The gate therefore covers descriptive U.S. benchmark comparisons. Persistent advantages, security-level selection, cross-market evidence and trade execution remain outside the verified scope. The separate simulator checks tested costs and failure cases on synthetic inputs. Historical performance has yet to be evaluated in this programme.

## Approval recorded

Duane approved Phase 00 closeout and authorised the initial internal Phase 01 batch of ACM-001-001 (nominal compounding and opportunity cost) and ACM-001-002 (purchasing power and downside). Approval is recorded in the decisions and progress registers. Duane requested the outline before execution.
