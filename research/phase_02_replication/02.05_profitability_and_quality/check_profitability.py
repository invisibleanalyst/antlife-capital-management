"""Run and chart the registered REP-003 directional profitability comparison."""
import argparse
import csv
from hashlib import sha256
from io import BytesIO
import json
from math import isfinite, prod
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

SHA = "5fe6dc4e9d4d6b1bcc5e58843063daea70306bedda3c9ec73dc070dd777c3a72"
PERIODS = {"1963–2010": (196307, 201012), "2011–2025": (201101, 202512),
           "1963–2025": (196307, 202512)}
WEIGHTS = {"Average Equal Weighted Returns -- Monthly": "Equal weight",
           "Average Value Weight Returns -- Monthly": "Market-cap weight"}


def read(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != SHA:
        raise ValueError("Portfolio archive fingerprint mismatch")
    with ZipFile(BytesIO(raw)) as z:
        (member,) = z.namelist()
        lines = iter(z.read(member).decode("utf-8-sig").splitlines())
    series = {}
    for line in lines:
        if line.strip() not in WEIGHTS:
            continue
        name = WEIGHTS[line.strip()]
        if name in series:
            raise ValueError("Repeated monthly section")
        heading = next(csv.reader([next(lines)]))
        low, high = heading.index("Lo 10"), heading.index("Hi 10")
        rows = []
        for row in csv.reader(lines):
            if not row:
                break
            month = int(row[0])
            if 196307 <= month <= 202512:
                values = [float(row[i]) for i in (low, high)]
                if any(not isfinite(v) or v <= -100 or v in (-99.99, -999) for v in values):
                    raise ValueError(f"Missing or invalid return: {month}")
                rows.append((month, *(v / 100 for v in values)))
        series[name] = rows
    expected = [y * 100 + m for y in range(1963, 2026) for m in range(1, 13)
                if 196307 <= y * 100 + m <= 202512]
    if set(series) != set(WEIGHTS.values()) or any([r[0] for r in rows] != expected for rows in series.values()):
        raise ValueError("Unexpected month coverage")
    return series


def compounded(returns):
    return prod(1 + r for r in returns) ** (12 / len(returns)) - 1


def summarize(rows):
    low, high = [r[1] for r in rows], [r[2] for r in rows]
    return {"months": len(rows), "annual_arithmetic_gap": 12 * mean(h - l for l, h in zip(low, high)),
            "high_profit_cagr": compounded(high), "low_profit_cagr": compounded(low)}


def chart(series, metrics, output):
    colors = {"Equal weight": "#004e2f", "Market-cap weight": "#377388"}
    fig, (bars, roll) = plt.subplots(2, figsize=(10, 7), gridspec_kw={"height_ratios": [1, 1.1]})
    fig.subplots_adjust(left=.1, right=.97, top=.88, bottom=.12, hspace=.62)
    fig.suptitle("Did more profitable U.S. stocks earn more?", fontweight="bold", fontsize=19, x=.1, ha="left")
    for j, name in enumerate(colors):
        color = colors[name]
        bars.bar([i + (j - .5) * .34 for i in range(len(PERIODS))],
                 [m["annual_arithmetic_gap"] for m in metrics[name].values()],
                 .34, label=name, color=color)
        rows = series[name]
        rolling = [summarize(rows[i-119:i+1]) for i in range(119, len(rows))]
        dates = [r[0] // 100 + (r[0] % 100 - 1) / 12 for r in rows[119:]]
        roll.plot(dates, [m["high_profit_cagr"] - m["low_profit_cagr"] for m in rolling],
                  color=color, linewidth=1.6)
    bars.set_xticks(range(len(PERIODS)), PERIODS)
    bars.set_title("Average annualised return gap by period", loc="left")
    bars.legend(frameon=False, fontsize=9)
    roll.set_title("Return gap over rolling ten-year holding periods", loc="left")
    roll.set_xlabel("Year the ten-year period ended")
    for ax in (bars, roll):
        ax.axhline(0, color="#373737", linewidth=.8)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{100*x:g}"))
        ax.set_ylabel("High minus low profitability (pp)")
        ax.grid(axis="y", alpha=.2)
        ax.spines[["top", "right"]].set_visible(False)
    fig.text(.1, .02, "Source: Kenneth French Data Library • U.S. operating-profitability deciles • Gross returns",
             fontsize=9)
    fig.savefig(output / "REP-003-chart.png", dpi=150)
    fig.savefig(output / "REP-003-chart.svg", metadata={"Date": None})
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    series = read(args.archive)
    metrics = {name: {period: summarize([r for r in rows if start <= r[0] <= end])
                      for period, (start, end) in PERIODS.items()} for name, rows in series.items()}
    args.output.mkdir(parents=True, exist_ok=True)
    chart(series, metrics, args.output)
    print(json.dumps(metrics, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
