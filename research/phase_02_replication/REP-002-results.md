# REP-002 · Book-to-market value results

Task 02.05 · [Registered design](REP-002-registration.md). **Published direction supported in the historical proxy.** In July 1963–December 1990 the cheapest decile outperformed the most expensive decile by 12.33 percentage points per year on the annualised arithmetic measure when each company had equal weight. The result fell to 6.79 points when larger companies received more weight.

| Period | Weighting | Months | Cheap compounded annually | Expensive compounded annually | Annualised arithmetic gap (pp) |
|---|---|---:|---:|---:|---:|
| 1963–1990 | Market-cap weight | 330 | 14.93% | 7.68% | 6.79 |
| 1991–2025 | Market-cap weight | 420 | 12.74% | 12.02% | 1.89 |
| 1991–2007 | Market-cap weight | 204 | 19.79% | 9.76% | 8.91 |
| 2008–2025 | Market-cap weight | 216 | 6.47% | 14.20% | -4.74 |
| 1963–1990 | Equal weight | 330 | 18.94% | 4.70% | 12.33 |
| 1991–2025 | Equal weight | 420 | 18.94% | 6.19% | 11.13 |
| 1991–2007 | Equal weight | 204 | 27.36% | 5.48% | 17.31 |
| 2008–2025 | Equal weight | 216 | 11.50% | 6.85% | 5.30 |

![Annualised and rolling ten-year portfolio return gaps](REP-002-chart.svg)

The bars annualise the average monthly gap by multiplying by 12. The lines subtract the two portfolios' separately compounded annual rates over overlapping ten-year windows. Their values need not match. The two weighting rules give opposite signs during 2008–2025. The comparison establishes a historical relation for certain constructions and dates.

## Adversarial Findings

Supporting search checked [Fama and French (1992), Table IV](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x) and the [French Data Library portfolio construction](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_form_btm.html). Challenging search checked [Fama and French (2021)](https://doi.org/10.1093/rapstu/raaa021), who find a weaker later value premium under a value-versus-market definition and substantial uncertainty about whether expected premiums changed. This study measures cheap minus expensive and uses current published book-to-market deciles. Table IV splits extreme deciles further and uses a different vintage and universe. No exact original table or constituent portfolios were reproduced. Gross returns exclude added costs and taxes. Weighting differences do not isolate a causal small-stock effect or show implementation capacity.

Both source sections matched the pinned hash and complete monthly calendar. The repeated aggregate JSON matched byte for byte. Run `python scripts/check_value.py PATH_TO_FRENCH_ZIP OUTPUT_DIRECTORY`. The archive remains outside Git. [Aggregate output](REP-002-summary.json)
