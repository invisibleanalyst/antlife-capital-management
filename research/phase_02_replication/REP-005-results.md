# REP-005 · Time-series momentum

10 December 2026 · Task 02.05 · **Partial reproduction**. [Registered design](REP-005-registration.md)

Time-series momentum uses each market's own recent direction. The paper goes long after a positive prior 12-month excess return and short after a negative one. It scales the positions by estimated volatility. We used the five ready-made return series in the verified original-paper workbook for January 1985–December 2009.

| Registered Figure 3 feature | Result from supplied returns | Match |
|---|---:|---|
| $100 finishes in the approximate $15,000–$20,000 chart range | $5,760.79 | No |
| Positive October–December 2008 | +24.96% | Yes |
| Negative March–May 2009 | −13.54% | Yes |

The paper's plot was checked visually on page 239. The endpoint mismatch is unresolved. Compounding the workbook column directly and exponentiating summed logs gave the same balance. The workbook supplies five aggregate and asset-class momentum factors. It has no passive-long series, contract-level positions or exact numeric Figure 3 path. We did not calibrate a scaling factor to the chart. [Paper, Figure 3](https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf) · [AQR workbook description](https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Original-Paper-Data)

![Compounded AQR series, drawdowns and annualised excess returns](REP-005-charts.svg)

| Series | Annualised arithmetic excess return | Annualised volatility | Sharpe ratio | Compounded annual growth | Max month-end drawdown |
|---|---:|---:|---:|---:|---:|
| Diversified | 17.08% | 12.33% | 1.38 | 17.60% | 15.23% |
| Equity indices | 23.41% | 28.31% | 0.83 | 21.24% | 47.60% |
| Currencies | 14.05% | 18.91% | 0.74 | 12.99% | 29.60% |
| Fixed income | 22.13% | 29.79% | 0.74 | 19.22% | 55.37% |
| Commodities | 14.48% | 13.62% | 1.06 | 14.44% | 19.44% |

## Adversarial Findings

Supporting searches located the paper and the AQR original-paper workbook. Challenging searches examined Kim, Tse and Wald (2016), who argue that volatility scaling can account for much of the reported advantage. The current workbook cannot compare scaled versus unscaled signals or reproduce the passive benchmark. The two crisis-period checks confirm direction in the selected episodes. They cannot establish reliable crisis protection. Both borrowing or margin assumptions and execution costs would matter for an investable comparison. The charts show compound gross excess-return indices and omit collateral interest, fees and taxes. [Kim, Tse and Wald](https://doi.org/10.1016/j.finmar.2016.05.003)

Validated the workbook fingerprint, headers, consecutive sample months and finite inputs. Independent log compounding matched, and repeated execution regenerated identical aggregate JSON. Run `python scripts/reproduce_time_series_momentum.py PATH_TO_AQR_XLSX OUTPUT_DIRECTORY` with openpyxl 3.1.5 and matplotlib 3.10.8. The workbook stays outside Git. [Aggregate results](REP-005-summary.json)
