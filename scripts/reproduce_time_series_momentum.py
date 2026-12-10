"""Recalculate and chart the registered AQR momentum series."""
import argparse
from datetime import date, datetime
from hashlib import sha256
import json
from math import exp, fsum, isclose, isfinite, log1p, prod, sqrt
from pathlib import Path
from statistics import mean, stdev

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter
from openpyxl import load_workbook

HASH = "91bdbae6366ccb0693581b690236dc14862562a98ee83052c4f440f8b6ae0db8"
LABELS = ("Diversified", "Equity indices", "Currencies", "Fixed income", "Commodities")


def read_series(path):
    if sha256(path.read_bytes()).hexdigest() != HASH:
        raise ValueError("Workbook differs from registered snapshot")
    with path.open("rb") as stream:
        book = load_workbook(stream, read_only=True, data_only=True)
        try:
            rows = list(book["TSMOM factors"].iter_rows(min_row=11, max_col=6, values_only=True))
        finally:
            book.close()
    expected_columns = ("DATE", "TSMOM", "TSMOM^EQ", "TSMOM^FX", "TSMOM^FI", "TSMOM^CM")
    if rows[0] != expected_columns:
        raise ValueError("Unexpected workbook header")
    if any(not isinstance(row[0], (date, datetime)) for row in rows[1:] if any(v is not None for v in row)):
        raise ValueError("Unexpected dated-row layout")
    dated = [row for row in rows[1:] if isinstance(row[0], (date, datetime))]
    months = [(r[0].year, r[0].month) for r in dated]
    if months != [(y, m) for y in range(1985, 2010) for m in range(1, 13)]:
        raise ValueError("Unexpected dates or sample gaps")
    columns = list(zip(*(r[1:] for r in dated), strict=True))
    if any(not isinstance(v, (float, int)) or not isfinite(v) or v <= -1
           for col in columns for v in col):
        raise ValueError("Invalid monthly excess return")
    return [r[0] for r in dated], dict(zip(LABELS, columns, strict=True))


def summarize(returns):
    balances, drawdowns = [100.0], [0.0]
    peak = 100.0
    for r in returns:
        balance = balances[-1] * (1 + r)
        peak = max(peak, balance)
        balances.append(balance)
        drawdowns.append(balance / peak - 1)
    log_growth = fsum(log1p(r) for r in returns)
    if not isclose(balances[-1], 100 * exp(log_growth), rel_tol=1e-12):
        raise ArithmeticError("Compound index and log-sum disagree")
    annual_mean, annual_vol = 12 * mean(returns), sqrt(12) * stdev(returns)
    metrics = dict(ending_index=balances[-1], annualised_mean=annual_mean,
                   annualised_volatility=annual_vol, annualised_sharpe=annual_mean / annual_vol,
                   compound_annual_growth=(balances[-1] / 100)**(12 / len(returns)) - 1,
                   max_drawdown=-min(drawdowns))
    return metrics, balances, drawdowns


def chart(dates, aggregate, metrics, output):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "svg.hashsalt": "REP-005"})
    green, rust = "#004e2f", "#9b4538"
    fig, axes = plt.subplot_mosaic([["growth", "growth"], ["drawdown", "sectors"]],
                                   figsize=(10, 7), height_ratios=[1.3, 1])
    fig.suptitle("Time-series momentum from the AQR workbook", x=.09, ha="left", fontsize=18)
    fig.subplots_adjust(left=.09, right=.96, bottom=.16, top=.88, hspace=.65, wspace=.48)
    fig.text(.09, .035, "1985–2009  •  AQR original-paper data  •  Gross excess returns, excluding collateral interest and fees",
             color="#414d45", fontsize=9)
    _, balances, drawdowns = aggregate
    x = [date(1984, 12, 31), *[d.date() if isinstance(d, datetime) else d for d in dates]]
    ax = axes["growth"]
    ax.set_title("Growth of a $100 excess-return index", loc="left")
    ax.semilogy(x, balances, color=green, linewidth=2)
    ax.set_yticks([100, 1000, 10000])
    ax.annotate(f"${balances[-1]:,.0f}", xy=(x[-1], balances[-1]),
                xytext=(-8, -15), textcoords="offset points", ha="right", color=green)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"${value:,.0f}"))
    ax.grid(axis="y", alpha=.22)
    axes["drawdown"].set_title("Fall from the previous peak", loc="left")
    axes["drawdown"].fill_between(x, drawdowns, color=rust, alpha=.8)
    axes["drawdown"].yaxis.set_major_formatter(PercentFormatter(xmax=1))
    axes["drawdown"].grid(axis="y", alpha=.22)
    for label in axes["drawdown"].get_xticklabels():
        label.set_rotation(35)
        label.set_ha("right")
    ax = axes["sectors"]
    ax.set_title("Average annualised excess return", loc="left")
    sectors = LABELS[1:]
    bars = ax.barh(sectors, [metrics[name]["annualised_mean"] for name in sectors], color=green)
    ax.bar_label(bars, labels=[f"{metrics[n]['annualised_mean']:.1%}" for n in sectors],
                 padding=4, fontsize=9)
    ax.set_xlim(0, max(bar.get_width() for bar in bars) * 1.25)
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=1))
    ax.invert_yaxis()
    fig.savefig(output / "REP-005-charts.svg", metadata={"Date": None})
    fig.savefig(output / "REP-005-charts.png", dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    dates, series = read_series(args.workbook)
    summaries = {name: summarize(values) for name, values in series.items()}
    metrics = {name: item[0] for name, item in summaries.items()}
    aggregate = summaries["Diversified"]

    def subperiod(year, first, last):
        return prod(1 + r for d, r in zip(dates, series["Diversified"], strict=True)
                    if d.year == year and first <= d.month <= last) - 1

    late_2008, spring_2009 = subperiod(2008, 10, 12), subperiod(2009, 3, 5)
    checks = dict(endpoint=15000 <= aggregate[0]["ending_index"] <= 20000,
                  late_2008=late_2008 > 0, spring_2009=spring_2009 < 0)
    result = dict(input_sha256=HASH, months=len(dates), metrics=metrics,
                  late_2008=late_2008, spring_2009=spring_2009, checks=checks)
    args.output.mkdir(parents=True, exist_ok=True)
    chart(dates, aggregate, metrics, args.output)
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
