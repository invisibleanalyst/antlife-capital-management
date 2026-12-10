# REP-004 · Cross-sectional momentum

10 December 2026 · Task 02.05 · **Published direction supported under the registered proxy.** Equal-weighted winners beat losers by 15.95 percentage points per year on the registered 1965–1989 arithmetic measure. [Design](registration.md)

| Period | Weighting | Months | Winners' compound annual return | Losers' compound annual return | Annualised arithmetic gap (pp) | Worst monthly gap (pp) | Month |
|---|---|---:|---:|---:|---:|---:|---|
| 1965–1989 | Market-cap weight | 300 | 19.46% | -2.09% | 19.68 | -19.73 | 1975-01 |
| 1990–2025 | Market-cap weight | 432 | 14.63% | 1.12% | 9.54 | -45.18 | 2009-04 |
| 1990–2007 | Market-cap weight | 216 | 17.91% | -1.85% | 16.72 | -41.84 | 2001-01 |
| 2008–2025 | Market-cap weight | 216 | 11.44% | 4.19% | 2.36 | -45.18 | 2009-04 |
| 1965–1989 | Equal weight | 300 | 22.81% | 4.06% | 15.95 | -27.86 | 1975-01 |
| 1990–2025 | Equal weight | 432 | 15.91% | 3.99% | 7.80 | -60.77 | 2001-01 |
| 1990–2007 | Equal weight | 216 | 23.80% | 6.92% | 11.99 | -60.77 | 2001-01 |
| 2008–2025 | Equal weight | 216 | 8.52% | 1.14% | 3.61 | -36.96 | 2009-04 |

![Winner minus loser gaps by period and across rolling ten-year windows](REP-004-chart.svg)

Ranking is relative to other stocks. The French series sorts on returns from months t−12 through t−2, skips the latest month, and measures the following month. The two portfolios compound independently. The plotted rolling gap subtracts their compound annual returns over overlapping windows. The annualised arithmetic gap is 12 times the mean monthly difference. Neither statistic measures net funded long-short wealth. [French construction](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_10_port_form_pr_12_2.html)

## Adversarial Findings

Supporting searches checked [Jegadeesh and Titman (1993)](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x) and the French ranking details. Challenging searches checked [Daniel and Moskowitz on momentum crashes](https://www.kentdaniel.net/papers/published/mom12.pdf). The proxy uses a different formation and holding convention and a revised CRSP vintage. It cannot recreate the original overlapping holding portfolios or establish causality. Both weighting methods show much smaller mean gaps in 2008–2025. Severe negative monthly gaps demonstrate how quickly losers can overtake winners. Gross series omit our trading, borrow and financing costs. The extreme-decile returns and retrospective comparisons supply no net implementation verdict.

Verified the archive fingerprint, both monthly return sections, consecutive dates and finite return values. Repeated execution produced byte-identical summary JSON. Run `python research/phase_02_replication/02.05_cross_sectional_momentum/check_momentum.py PATH_TO_FRENCH_ZIP OUTPUT_DIRECTORY`. The raw data stay outside Git. [Aggregate output](summary.json)
