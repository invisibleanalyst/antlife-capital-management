# REP-003 · Profitability and quality

Task 02.05 · **Published profitability direction supported under the registered proxy.** The top operating-profitability decile beat the bottom decile by 2.46 percentage points per year in the primary market-cap-weighted comparison. The equally weighted gap was 0.30 points over the same period. [Preregistration](registration.md)

| Period | Weighting | Months | High-profit compound annual return | Low-profit compound annual return | Annualised arithmetic gap (pp) |
|---|---|---:|---:|---:|---:|
| 1963–2010 | Market-cap weight | 570 | 10.57% | 6.49% | 2.46 |
| 2011–2025 | Market-cap weight | 180 | 16.54% | 8.59% | 5.63 |
| 1963–2025 | Market-cap weight | 750 | 11.98% | 6.99% | 3.22 |
| 1963–2010 | Equal weight | 570 | 13.82% | 11.97% | 0.30 |
| 2011–2025 | Equal weight | 180 | 8.92% | 2.38% | 4.82 |
| 1963–2025 | Equal weight | 750 | 12.63% | 9.59% | 1.39 |

The bars annualise the average monthly gap by multiplying by 12. The lines compare the two portfolios' separate compound annual returns over overlapping ten-year windows. All results are gross U.S. portfolio returns.

![Profitability spreads across periods and rolling ten-year windows](REP-003-chart.svg)

## Adversarial Findings

Supporting searches checked [Novy-Marx](https://www.nber.org/papers/w15940) and the [French profitability portfolio documentation](https://mba.tuck.dartmouth.edu/pages/faculty/Ken.french/Data_Library/det_port_form_op.html). Novy-Marx uses gross profits relative to assets and excludes financials in his original cross-sectional tests. The French series uses an operating-profitability measure relative to book equity and includes financials. The provider also flags extreme profitability ratios in the outer deciles. These are univariate published returns, so this check does not control for size, value, industry or market exposure. The near-zero original-period equal-weight gap and rolling reversals qualify the result.

The [Quality Minus Junk study](https://doi.org/10.1007/s11142-018-9470-2) covers broader characteristics including profitability, growth and safety and reports historical risk-adjusted returns. We critically compared the definitions. This run tests profitability alone and does not reproduce a composite quality factor or estimate risk-adjusted returns, trading costs or forward outcomes.

The two executions returned identical aggregate JSON. Run `python research/phase_02_replication/02.05_profitability_and_quality/check_profitability.py PATH_TO_FRENCH_OP_ZIP OUTPUT_DIRECTORY` from the repository root. The source archive stays outside Git. [Aggregate output](summary.json)
